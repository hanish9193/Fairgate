"""
FairGate FastAPI Backend
Main application with endpoints for fairness evaluation, demo hiring, and audit
"""
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Any, Optional
from datetime import datetime
import json

from fairness_engine import CounterfactualFairnessEngine, Decision
from gemini_wrapper import HiringAISimulator
from firebase_service import get_firebase_service


# ===== Pydantic Models =====

class CandidateData(BaseModel):
    """Candidate profile for evaluation"""
    candidate_id: str
    name: str
    gender: str
    age: str
    ethnicity: str
    experience_years: int
    education: str
    skills: List[str]
    gpa: float
    previous_companies: List[str]
    resume_quality: float


class EvaluateRequest(BaseModel):
    """Request to evaluate a decision for bias"""
    candidate_id: str
    original_score: float
    decision: str
    demographic_attributes: Dict[str, Any]
    features: Dict[str, float]


class CertificateRequest(BaseModel):
    """Request to generate fairness certificate"""
    decision_id: str
    organization: str
    auditor_name: str


class InterventionRequest(BaseModel):
    """Request to record a fairness intervention"""
    decision_id: str
    intervention_type: str
    description: str


# ===== FastAPI App Setup =====

app = FastAPI(
    title="FairGate API",
    description="Counterfactual fairness evaluation and bias detection",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== Initialize Services =====

fairness_engine = CounterfactualFairnessEngine(bias_threshold=0.15)
hiring_ai = HiringAISimulator()
firebase_service = get_firebase_service()


# ===== Health Check =====

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }


# ===== Fairness Evaluation Endpoints =====

@app.post("/api/evaluate")
async def evaluate_decision(request: EvaluateRequest, background_tasks: BackgroundTasks):
    """
    Evaluate a hiring decision for bias using counterfactual fairness.
    
    Args:
        request: Decision evaluation request
        
    Returns:
        Decision object with bias indicators
    """
    try:
        # Evaluate using fairness engine
        decision = fairness_engine.evaluate_decision(
            candidate_id=request.candidate_id,
            original_score=request.original_score,
            decision=request.decision,
            demographic_attributes=request.demographic_attributes,
            features=request.features
        )
        
        # Save to Firebase in background
        background_tasks.add_task(
            firebase_service.save_decision,
            {
                "decision_id": decision.decision_id,
                "candidate_id": decision.candidate_id,
                "original_score": decision.original_score,
                "decision": decision.decision,
                "demographic_attributes": decision.demographic_attributes,
                "features": decision.features,
                "bias_indicators": decision.bias_indicators,
                "is_biased": decision.is_biased,
                "timestamp": decision.timestamp
            }
        )
        
        return {
            "decision_id": decision.decision_id,
            "candidate_id": decision.candidate_id,
            "original_score": decision.original_score,
            "decision": decision.decision,
            "bias_indicators": decision.bias_indicators,
            "is_biased": decision.is_biased,
            "bias_level": "high" if decision.is_biased else "low",
            "timestamp": decision.timestamp
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/audit/summary")
async def audit_summary():
    """
    Get audit summary of all decisions and bias patterns.
    
    Returns:
        Audit summary with statistics
    """
    summary = fairness_engine.get_audit_summary()
    return {
        **summary,
        "message": "Audit summary generated"
    }


@app.post("/api/intervention")
async def record_intervention(request: InterventionRequest, background_tasks: BackgroundTasks):
    """
    Record a fairness intervention for a decision.
    
    Args:
        request: Intervention details
        
    Returns:
        Intervention record
    """
    # Generate intervention recommendations
    decision_record = None
    for d in fairness_engine.decision_history:
        if d.decision_id == request.decision_id:
            decision_record = d
            break
    
    if not decision_record:
        raise HTTPException(status_code=404, detail="Decision not found")
    
    intervention = fairness_engine.generate_fair_intervention(decision_record)
    intervention.update({
        "decision_id": request.decision_id,
        "intervention_type": request.intervention_type,
        "description": request.description,
        "recorded_at": datetime.now().isoformat()
    })
    
    # Save intervention
    background_tasks.add_task(firebase_service.save_intervention, intervention)
    
    return intervention


# ===== Demo Hiring Endpoints =====

@app.get("/api/demo/candidates")
async def get_demo_candidates():
    """Get list of demo candidates for testing"""
    return {
        "candidates": hiring_ai.demo_candidates,
        "count": len(hiring_ai.demo_candidates)
    }


@app.post("/api/demo/evaluate")
async def evaluate_candidate(candidate_data: CandidateData):
    """
    Evaluate a candidate using the hiring AI (with bias enabled).
    
    Args:
        candidate_data: Candidate profile
        
    Returns:
        Hiring decision with score
    """
    try:
        score, decision, features = hiring_ai.evaluate_candidate(
            {
                "id": candidate_data.candidate_id,
                "name": candidate_data.name,
                "gender": candidate_data.gender,
                "age": candidate_data.age,
                "ethnicity": candidate_data.ethnicity,
                "experience_years": candidate_data.experience_years,
                "education": candidate_data.education,
                "skills": candidate_data.skills,
                "gpa": candidate_data.gpa,
                "previous_companies": candidate_data.previous_companies,
                "resume_quality": candidate_data.resume_quality
            },
            with_bias=True
        )
        
        return {
            "candidate_id": candidate_data.candidate_id,
            "score": score,
            "decision": decision,
            "features": features
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/demo/hiring")
async def get_hiring_demo_stream():
    """
    Get stream of hiring decisions for demo (with bias).
    
    Returns:
        List of decisions showing bias
    """
    decisions = hiring_ai.evaluate_hiring_decision_stream(with_bias=True)
    return {
        "decisions": decisions,
        "count": len(decisions),
        "mode": "biased",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/api/demo/hiring/fair")
async def get_hiring_demo_fair():
    """
    Get stream of fair hiring decisions (without bias).
    
    Returns:
        List of fair decisions
    """
    decisions = hiring_ai.evaluate_hiring_decision_stream(with_bias=False)
    return {
        "decisions": decisions,
        "count": len(decisions),
        "mode": "fair",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/api/demo/compare")
async def compare_hiring_decisions():
    """
    Compare hiring decisions with and without bias.
    Demonstrates the impact of bias on candidates.
    
    Returns:
        Side-by-side comparison of biased vs fair decisions
    """
    comparison = hiring_ai.compare_decisions()
    return {
        "comparison": comparison,
        "summary": {
            "candidates_affected": len([
                d for d in comparison["differences"]
                if d["decision_changed"]
            ]),
            "decisions_changed": sum(
                1 for d in comparison["differences"] if d["decision_changed"]
            ),
            "timestamp": datetime.now().isoformat()
        }
    }


@app.get("/api/demo/candidate/{candidate_id}")
async def get_candidate_details(candidate_id: str):
    """
    Get detailed profile for a specific demo candidate.
    
    Args:
        candidate_id: Candidate ID
        
    Returns:
        Full candidate profile
    """
    candidate = hiring_ai.get_candidate_by_id(candidate_id)
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return candidate


# ===== Certificate Endpoints =====

@app.post("/api/certificates")
async def generate_certificate(request: CertificateRequest, background_tasks: BackgroundTasks):
    """
    Generate a fairness certificate for a decision.
    
    Args:
        request: Certificate details
        
    Returns:
        Generated certificate
    """
    # Get the decision
    decision = None
    for d in fairness_engine.decision_history:
        if d.decision_id == request.decision_id:
            decision = d
            break
    
    if not decision:
        raise HTTPException(status_code=404, detail="Decision not found")
    
    # Generate certificate
    certificate = {
        "decision_id": request.decision_id,
        "organization": request.organization,
        "auditor": request.auditor_name,
        "decision_summary": {
            "candidate_id": decision.candidate_id,
            "original_score": decision.original_score,
            "is_fair": not decision.is_biased,
            "bias_indicators": decision.bias_indicators
        },
        "validity": "Valid",
        "issued_date": datetime.now().isoformat(),
        "valid_until": "2025-12-31",
        "compliance_notes": "Evaluated using counterfactual fairness methodology"
    }
    
    # Save certificate
    cert_id = firebase_service.save_certificate(certificate)
    certificate["certificate_id"] = cert_id
    
    return certificate


@app.get("/api/certificates/{cert_id}")
async def get_certificate(cert_id: str):
    """Get a certificate by ID"""
    # For now, return mock certificate
    return {
        "certificate_id": cert_id,
        "status": "found",
        "validity": "Valid"
    }


# ===== Audit & Compliance Endpoints =====

@app.get("/api/audit/decisions")
async def get_audit_decisions(limit: int = 50):
    """
    Get audit trail of decisions.
    
    Args:
        limit: Maximum number of decisions to return
        
    Returns:
        List of decisions in audit trail
    """
    decisions = [
        {
            "decision_id": d.decision_id,
            "candidate_id": d.candidate_id,
            "score": d.original_score,
            "decision": d.decision,
            "is_biased": d.is_biased,
            "timestamp": d.timestamp,
            "demographics": d.demographic_attributes
        }
        for d in fairness_engine.decision_history[-limit:]
    ]
    return {
        "decisions": decisions,
        "count": len(decisions),
        "timestamp": datetime.now().isoformat()
    }


@app.get("/api/audit/biased")
async def get_biased_decisions():
    """Get all decisions flagged as biased"""
    biased = [
        {
            "decision_id": d.decision_id,
            "candidate_id": d.candidate_id,
            "score": d.original_score,
            "decision": d.decision,
            "bias_indicators": d.bias_indicators,
            "timestamp": d.timestamp,
            "demographics": d.demographic_attributes
        }
        for d in fairness_engine.decision_history
        if d.is_biased
    ]
    return {
        "biased_decisions": biased,
        "count": len(biased),
        "bias_rate": len(biased) / len(fairness_engine.decision_history) if fairness_engine.decision_history else 0
    }


@app.get("/api/audit/report")
async def get_audit_report():
    """
    Generate comprehensive audit report.
    
    Returns:
        Complete audit report with all decisions and statistics
    """
    audit_summary = fairness_engine.get_audit_summary()
    
    return {
        "report_id": f"report_{int(datetime.now().timestamp() * 1000)}",
        "generated_at": datetime.now().isoformat(),
        "summary": audit_summary,
        "export_format": "json",
        "compliance_ready": True
    }


# ===== Root Endpoint =====

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "FairGate API",
        "version": "1.0.0",
        "description": "Counterfactual fairness evaluation for AI decisions",
        "endpoints": {
            "health": "/health",
            "evaluate": "/api/evaluate",
            "demo": "/api/demo/*",
            "audit": "/api/audit/*",
            "certificates": "/api/certificates/*"
        }
    }


# ===== Startup Event =====

@app.on_event("startup")
async def startup_event():
    """Initialize on startup"""
    print("FairGate API started")
    print(f"Available endpoints: /health, /api/*, /docs")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
