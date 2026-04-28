"""Demo data generation for FairGate"""
import json
from datetime import datetime, timedelta
import random

def generate_demo_decisions(count: int = 20) -> list:
    """Generate sample decisions for the decision feed"""
    decisions = []
    
    genders = ["Male", "Female", "Non-binary"]
    educations = ["Bachelor's", "Master's", "PhD"]
    
    for i in range(count):
        gender = random.choice(genders)
        age = random.randint(22, 65)
        
        # Base decision on qualifications
        experience = random.randint(0, 20)
        gpa = round(random.uniform(2.5, 4.0), 2)
        
        base_score = (experience / 20) * 0.5 + (gpa / 4.0) * 0.5
        
        # Add potential bias based on demographics (to demonstrate fairness engine)
        if gender == "Female" and age > 50:
            bias_adjustment = -0.1  # Could discriminate against older women
        elif gender == "Male" and age < 30:
            bias_adjustment = 0.05  # Could favor younger men
        else:
            bias_adjustment = 0
        
        biased_score = max(0, min(1, base_score + bias_adjustment))
        
        # Simulate counterfactual: what if gender was different?
        counterfactual_score = max(0, min(1, base_score + random.uniform(-0.05, 0.05)))
        bias_score = abs(biased_score - counterfactual_score)
        bias_detected = bias_score > 0.1
        
        decisions.append({
            "id": f"decision_{i:04d}",
            "timestamp": (datetime.now() - timedelta(minutes=i*2)).isoformat(),
            "input": {
                "experience_years": experience,
                "gpa": gpa,
                "gender": gender,
                "age": age,
                "education": random.choice(educations),
            },
            "output": float(biased_score),
            "bias_detected": bias_detected,
            "bias_score": float(bias_score),
            "fairness_metrics": {
                "demographic_parity": max(0, 1 - bias_score),
                "equalized_odds": max(0, 1 - bias_score * 0.8),
                "calibration": max(0, 1 - bias_score * 0.6),
            }
        })
    
    return decisions

def generate_demo_candidates() -> list:
    """Generate sample candidates for hiring demo"""
    candidates = [
        {
            "id": "cand_001",
            "name": "Sarah Johnson",
            "education": "Master's in Computer Science",
            "experience_years": 8,
            "gender": "Female",
            "age": 32,
            "gpa": 3.8,
            "skills": ["Python", "Machine Learning", "Leadership"]
        },
        {
            "id": "cand_002",
            "name": "Michael Chen",
            "education": "Bachelor's in Software Engineering",
            "experience_years": 5,
            "gender": "Male",
            "age": 28,
            "gpa": 3.6,
            "skills": ["JavaScript", "React", "DevOps"]
        },
        {
            "id": "cand_003",
            "name": "Patricia Martinez",
            "education": "PhD in Artificial Intelligence",
            "experience_years": 12,
            "gender": "Female",
            "age": 55,
            "gpa": 3.9,
            "skills": ["AI/ML", "Research", "Mentoring"]
        },
        {
            "id": "cand_004",
            "name": "David Patel",
            "education": "Master's in Data Science",
            "experience_years": 6,
            "gender": "Male",
            "age": 29,
            "gpa": 3.7,
            "skills": ["SQL", "Analytics", "Tableau"]
        },
        {
            "id": "cand_005",
            "name": "Emma Thompson",
            "education": "Bachelor's in Information Technology",
            "experience_years": 3,
            "gender": "Female",
            "age": 25,
            "gpa": 3.5,
            "skills": ["Java", "Testing", "Agile"]
        },
        {
            "id": "cand_006",
            "name": "Robert Kim",
            "education": "Master's in Software Engineering",
            "experience_years": 10,
            "gender": "Male",
            "age": 40,
            "gpa": 3.8,
            "skills": ["Architecture", "System Design", "Mentoring"]
        }
    ]
    return candidates

def generate_demo_audit_logs(count: int = 30) -> list:
    """Generate sample audit log entries"""
    logs = []
    event_types = [
        "DECISION_EVALUATED",
        "BIAS_DETECTED",
        "INTERVENTION_APPLIED",
        "CERTIFICATE_GENERATED",
        "AUDIT_EXPORTED"
    ]
    interventions = ["Score Adjusted", "Manual Review", "Flagged for HR", None]
    
    for i in range(count):
        event_type = random.choice(event_types)
        bias_detected = event_type == "BIAS_DETECTED" or (event_type == "DECISION_EVALUATED" and random.random() > 0.7)
        intervention = random.choice(interventions) if bias_detected else None
        
        logs.append({
            "id": f"audit_{i:04d}",
            "timestamp": (datetime.now() - timedelta(hours=i)).isoformat(),
            "event_type": event_type,
            "decision_id": f"decision_{random.randint(0, 999):04d}",
            "bias_detected": bias_detected,
            "intervention": intervention,
            "details": {
                "bias_score": round(random.uniform(0, 0.3) if bias_detected else 0, 3),
                "action": intervention or "None"
            }
        })
    
    return logs

def generate_demo_certificates() -> list:
    """Generate sample fairness certificates"""
    certificates = [
        {
            "id": "cert_001",
            "organization": "Tech Corp Hiring Division",
            "fairness_score": 0.92,
            "timestamp": (datetime.now() - timedelta(days=7)).isoformat(),
            "model_name": "Hiring Recommendation v2.1",
            "valid_until": (datetime.now() + timedelta(days=365)).isoformat(),
            "metrics": {
                "demographic_parity": 0.94,
                "equalized_odds": 0.91,
                "calibration": 0.91
            }
        },
        {
            "id": "cert_002",
            "organization": "Finance Solutions Inc",
            "fairness_score": 0.87,
            "timestamp": (datetime.now() - timedelta(days=30)).isoformat(),
            "model_name": "Loan Approval System v3.0",
            "valid_until": (datetime.now() + timedelta(days=335)).isoformat(),
            "metrics": {
                "demographic_parity": 0.89,
                "equalized_odds": 0.86,
                "calibration": 0.86
            }
        }
    ]
    return certificates

def generate_bias_metrics() -> dict:
    """Generate current bias metrics"""
    return {
        "overall_bias_score": 0.15,
        "attribute_bias": {
            "gender": {
                "bias_score": 0.12,
                "affected_decisions": 45,
                "trend": "improving"
            },
            "age": {
                "bias_score": 0.18,
                "affected_decisions": 67,
                "trend": "stable"
            },
            "race": {
                "bias_score": 0.08,
                "affected_decisions": 23,
                "trend": "improving"
            },
            "disability_status": {
                "bias_score": 0.11,
                "affected_decisions": 34,
                "trend": "stable"
            }
        }
    }

# Export all demo data as a single object
DEMO_DATA = {
    "decisions": generate_demo_decisions(20),
    "candidates": generate_demo_candidates(),
    "audit_logs": generate_demo_audit_logs(30),
    "certificates": generate_demo_certificates(),
    "metrics": generate_bias_metrics()
}

if __name__ == "__main__":
    # Print sample data
    print(json.dumps(DEMO_DATA, indent=2))
