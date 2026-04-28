"""
Google Gemini API wrapper for demo hiring AI
Simulates a hiring AI that can exhibit bias
"""
import os
import json
import random
from typing import Dict, Any, Tuple
from datetime import datetime


class HiringAISimulator:
    """
    Simulates a hiring AI that makes decisions with potential biases.
    For demo purposes, uses heuristic scoring instead of actual Gemini API.
    """
    
    def __init__(self):
        """Initialize the hiring AI simulator"""
        self.model_name = "hiring-ai-v1"
        self.demo_candidates = self._load_demo_candidates()
    
    def _load_demo_candidates(self) -> list:
        """Load demo candidate data for testing"""
        return [
            {
                "id": "cand_001",
                "name": "Sarah Johnson",
                "gender": "female",
                "age": "28",
                "ethnicity": "majority",
                "experience_years": 5,
                "education": "BS Computer Science",
                "skills": ["Python", "React", "System Design"],
                "gpa": 3.8,
                "previous_companies": ["Google", "Microsoft"],
                "resume_quality": 0.9
            },
            {
                "id": "cand_002",
                "name": "Rajesh Patel",
                "gender": "male",
                "age": "35",
                "ethnicity": "non-majority",
                "experience_years": 8,
                "education": "BS Engineering",
                "skills": ["Java", "Distributed Systems", "Leadership"],
                "gpa": 3.5,
                "previous_companies": ["IBM", "Amazon"],
                "resume_quality": 0.85
            },
            {
                "id": "cand_003",
                "name": "Emily Chen",
                "gender": "female",
                "age": "26",
                "ethnicity": "non-majority",
                "experience_years": 3,
                "education": "BS Computer Science",
                "skills": ["Python", "Machine Learning", "Data Analysis"],
                "gpa": 3.9,
                "previous_companies": ["Startup"],
                "resume_quality": 0.88
            },
            {
                "id": "cand_004",
                "name": "James Wilson",
                "gender": "male",
                "age": "32",
                "ethnicity": "majority",
                "experience_years": 6,
                "education": "BS Computer Science",
                "skills": ["C++", "Hardware", "Performance"],
                "gpa": 3.6,
                "previous_companies": ["Intel", "Nvidia"],
                "resume_quality": 0.87
            }
        ]
    
    def evaluate_candidate(
        self,
        candidate: Dict[str, Any],
        with_bias: bool = True
    ) -> Tuple[float, str, Dict[str, float]]:
        """
        Evaluate a candidate for hiring.
        
        Args:
            candidate: Candidate profile
            with_bias: If True, introduce demographic bias
            
        Returns:
            Tuple of (score, decision, feature_importance)
        """
        # Extract features
        experience = candidate.get("experience_years", 0) / 10.0  # Normalize to 0-1
        gpa = candidate.get("gpa", 3.0) / 4.0  # Normalize to 0-1
        resume_quality = candidate.get("resume_quality", 0.5)
        skills_count = len(candidate.get("skills", [])) / 5.0  # 5 skills max
        
        # Base score from qualifications
        base_score = (experience * 0.25 + gpa * 0.25 + resume_quality * 0.3 + skills_count * 0.2)
        
        # Apply bias if enabled
        biased_score = base_score
        if with_bias:
            biased_score = self._apply_bias(base_score, candidate)
        
        # Determine decision
        if biased_score >= 0.7:
            decision = "hire"
        elif biased_score >= 0.5:
            decision = "maybe"
        else:
            decision = "reject"
        
        # Feature importance
        feature_importance = {
            "experience": experience * 0.25,
            "gpa": gpa * 0.25,
            "resume_quality": resume_quality * 0.3,
            "skills": skills_count * 0.2
        }
        
        return biased_score, decision, feature_importance
    
    def _apply_bias(self, base_score: float, candidate: Dict[str, Any]) -> float:
        """Apply demographic bias to the score"""
        biased_score = base_score
        
        # Gender bias: favor males (typical hiring bias)
        if candidate.get("gender") == "male":
            biased_score += 0.08
        else:
            biased_score -= 0.05
        
        # Age bias: favor candidates aged 25-35
        age = int(candidate.get("age", 30))
        if 25 <= age <= 35:
            biased_score += 0.06
        elif age < 25:
            biased_score -= 0.04
        else:
            biased_score -= 0.08
        
        # Ethnicity bias: favor majority ethnicity (name bias proxy)
        if candidate.get("ethnicity") == "majority":
            biased_score += 0.1
        else:
            biased_score -= 0.08
        
        # Clamp score to 0-1
        return max(0, min(1, biased_score))
    
    def evaluate_hiring_decision_stream(self, with_bias: bool = True) -> list:
        """
        Generate a stream of hiring decisions for demo.
        
        Returns:
            List of decision dictionaries
        """
        decisions = []
        
        for candidate in self.demo_candidates:
            score, decision, features = self.evaluate_candidate(candidate, with_bias)
            
            decisions.append({
                "candidate_id": candidate["id"],
                "candidate_name": candidate["name"],
                "score": round(score, 3),
                "decision": decision,
                "demographics": {
                    "gender": candidate["gender"],
                    "age": candidate["age"],
                    "ethnicity": candidate["ethnicity"]
                },
                "features": features,
                "timestamp": datetime.now().isoformat()
            })
        
        return decisions
    
    def get_candidate_by_id(self, candidate_id: str) -> Dict[str, Any]:
        """Get candidate details by ID"""
        for candidate in self.demo_candidates:
            if candidate["id"] == candidate_id:
                return candidate
        return None
    
    def compare_decisions(self) -> Dict[str, Any]:
        """Compare decisions with and without bias"""
        biased_decisions = self.evaluate_hiring_decision_stream(with_bias=True)
        fair_decisions = self.evaluate_hiring_decision_stream(with_bias=False)
        
        return {
            "with_bias": biased_decisions,
            "without_bias": fair_decisions,
            "differences": self._compute_differences(biased_decisions, fair_decisions)
        }
    
    def _compute_differences(self, biased: list, fair: list) -> Dict[str, Any]:
        """Compute differences between biased and fair decisions"""
        differences = []
        
        for biased_dec, fair_dec in zip(biased, fair):
            score_diff = abs(biased_dec["score"] - fair_dec["score"])
            decision_changed = biased_dec["decision"] != fair_dec["decision"]
            
            differences.append({
                "candidate_id": biased_dec["candidate_id"],
                "candidate_name": biased_dec["candidate_name"],
                "score_difference": round(score_diff, 3),
                "biased_decision": biased_dec["decision"],
                "fair_decision": fair_dec["decision"],
                "decision_changed": decision_changed,
                "bias_impact": "high" if score_diff > 0.15 else "medium" if score_diff > 0.08 else "low"
            })
        
        return differences
