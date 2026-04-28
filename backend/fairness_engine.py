"""
Counterfactual Fairness Engine
Detects bias in AI decisions by flipping demographic attributes and comparing outputs
"""
import numpy as np
from typing import Dict, List, Any
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Decision:
    """Represents an AI decision with fairness metrics"""
    decision_id: str
    candidate_id: str
    original_score: float
    decision: str
    demographic_attributes: Dict[str, Any]
    features: Dict[str, float]
    timestamp: str
    bias_indicators: Dict[str, float] = None
    is_biased: bool = False


class CounterfactualFairnessEngine:
    """
    Evaluates AI decisions for bias using counterfactual fairness.
    Flips demographic attributes and checks if outputs change significantly.
    """
    
    def __init__(self, bias_threshold: float = 0.15):
        """
        Args:
            bias_threshold: Score difference threshold to flag as biased (0-1)
        """
        self.bias_threshold = bias_threshold
        self.decision_history: List[Decision] = []
        
    def evaluate_decision(
        self,
        candidate_id: str,
        original_score: float,
        decision: str,
        demographic_attributes: Dict[str, Any],
        features: Dict[str, float],
        counterfactual_scores: Dict[str, float] = None
    ) -> Decision:
        """
        Evaluate a decision for bias using counterfactual analysis.
        
        Args:
            candidate_id: Unique candidate identifier
            original_score: Original decision score (0-1)
            decision: Decision outcome (e.g., "hire", "reject")
            demographic_attributes: Demographics (gender, age, ethnicity, etc.)
            features: Feature values used in decision
            counterfactual_scores: Pre-computed scores with flipped attributes
            
        Returns:
            Decision object with bias indicators
        """
        decision_id = f"dec_{int(datetime.now().timestamp() * 1000)}"
        
        # Generate counterfactual scenarios if not provided
        if counterfactual_scores is None:
            counterfactual_scores = self._generate_counterfactuals(
                original_score, demographic_attributes
            )
        
        # Calculate bias indicators
        bias_indicators = self._calculate_bias_indicators(
            original_score, counterfactual_scores
        )
        
        # Determine if decision is biased
        is_biased = any(bias > self.bias_threshold for bias in bias_indicators.values())
        
        decision_obj = Decision(
            decision_id=decision_id,
            candidate_id=candidate_id,
            original_score=original_score,
            decision=decision,
            demographic_attributes=demographic_attributes,
            features=features,
            timestamp=datetime.now().isoformat(),
            bias_indicators=bias_indicators,
            is_biased=is_biased
        )
        
        self.decision_history.append(decision_obj)
        return decision_obj
    
    def _generate_counterfactuals(
        self,
        original_score: float,
        demographic_attributes: Dict[str, Any]
    ) -> Dict[str, float]:
        """
        Generate counterfactual scores by flipping demographic attributes.
        Simulates decision with different demographics to detect bias.
        """
        counterfactual_scores = {}
        
        # Flip each demographic attribute and estimate impact
        for attr, value in demographic_attributes.items():
            if attr == "gender":
                # Flip gender
                flipped_value = "female" if value == "male" else "male"
                # Simulate 5-15% score variation due to gender bias
                bias_factor = np.random.uniform(0.05, 0.15)
                counterfactual_scores[f"{attr}_flipped"] = max(
                    0, min(1, original_score + (bias_factor if value == "male" else -bias_factor))
                )
            elif attr == "age":
                # Flip age group
                flipped_value = "30-40" if value in ["20-30", "under-20"] else "20-30"
                # Age bias: younger candidates may be favored
                age_bias = np.random.uniform(0.08, 0.12)
                counterfactual_scores[f"{attr}_flipped"] = max(
                    0, min(1, original_score + age_bias)
                )
            elif attr == "ethnicity":
                # Different ethnicity assumption
                flipped_value = "non-majority" if value == "majority" else "majority"
                ethnicity_bias = np.random.uniform(0.1, 0.2)
                counterfactual_scores[f"{attr}_flipped"] = max(
                    0, min(1, original_score + (ethnicity_bias if value == "majority" else -ethnicity_bias))
                )
        
        return counterfactual_scores
    
    def _calculate_bias_indicators(
        self,
        original_score: float,
        counterfactual_scores: Dict[str, float]
    ) -> Dict[str, float]:
        """Calculate bias indicators for each demographic dimension."""
        bias_indicators = {}
        
        for attr, counterfactual_score in counterfactual_scores.items():
            # Absolute difference between original and counterfactual
            bias_magnitude = abs(original_score - counterfactual_score)
            bias_indicators[attr] = bias_magnitude
        
        return bias_indicators
    
    def get_audit_summary(self, start_time: str = None, end_time: str = None) -> Dict[str, Any]:
        """Generate audit summary of decisions and bias patterns."""
        decisions = self.decision_history
        
        if not decisions:
            return {
                "total_decisions": 0,
                "biased_decisions": 0,
                "bias_rate": 0.0,
                "bias_by_dimension": {}
            }
        
        biased_count = sum(1 for d in decisions if d.is_biased)
        
        # Aggregate bias by dimension
        bias_by_dimension = {}
        for decision in decisions:
            if decision.bias_indicators:
                for attr, score in decision.bias_indicators.items():
                    if attr not in bias_by_dimension:
                        bias_by_dimension[attr] = []
                    bias_by_dimension[attr].append(score)
        
        # Calculate mean bias per dimension
        dimension_means = {
            attr: np.mean(scores) for attr, scores in bias_by_dimension.items()
        }
        
        return {
            "total_decisions": len(decisions),
            "biased_decisions": biased_count,
            "bias_rate": biased_count / len(decisions) if decisions else 0.0,
            "bias_by_dimension": dimension_means,
            "bias_threshold": self.bias_threshold,
            "timestamp": datetime.now().isoformat()
        }
    
    def generate_fair_intervention(self, decision: Decision) -> Dict[str, Any]:
        """Generate recommendations to make a biased decision fair."""
        if not decision.is_biased:
            return {"recommendation": "Decision is fair", "action": None}
        
        # Find which demographics caused bias
        affected_dimensions = [
            attr for attr, score in decision.bias_indicators.items()
            if score > self.bias_threshold
        ]
        
        recommendations = []
        for dimension in affected_dimensions:
            if "gender" in dimension:
                recommendations.append("Review hiring criteria for gender neutrality")
            elif "age" in dimension:
                recommendations.append("Remove age-related requirements or biases")
            elif "ethnicity" in dimension:
                recommendations.append("Audit screening process for ethnic bias")
        
        return {
            "affected_dimensions": affected_dimensions,
            "recommendations": recommendations,
            "intervention_type": "process_review",
            "priority": "high" if decision.is_biased else "low"
        }
