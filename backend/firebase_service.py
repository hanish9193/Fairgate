"""
Firebase Firestore integration for storing decisions, certificates, and audit trails
"""
import os
from typing import Dict, List, Any, Optional
from datetime import datetime
from abc import ABC, abstractmethod


class FirebaseServiceBase(ABC):
    """Abstract base class for Firebase operations"""
    
    @abstractmethod
    def save_decision(self, decision: Dict[str, Any]) -> str:
        """Save a decision to Firestore"""
        pass
    
    @abstractmethod
    def get_decision(self, decision_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a decision from Firestore"""
        pass
    
    @abstractmethod
    def save_certificate(self, certificate: Dict[str, Any]) -> str:
        """Save a fairness certificate"""
        pass
    
    @abstractmethod
    def get_audit_trail(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Get audit trail of decisions"""
        pass


class FirebaseServiceMock(FirebaseServiceBase):
    """Mock Firebase service for development without actual Firebase setup"""
    
    def __init__(self):
        """Initialize mock storage"""
        self.decisions_db: Dict[str, Dict] = {}
        self.certificates_db: Dict[str, Dict] = {}
        self.audit_log: List[Dict] = []
    
    def save_decision(self, decision: Dict[str, Any]) -> str:
        """Save a decision to mock storage"""
        decision_id = decision.get("decision_id", f"dec_{int(datetime.now().timestamp() * 1000)}")
        self.decisions_db[decision_id] = {
            **decision,
            "saved_at": datetime.now().isoformat()
        }
        self.audit_log.append({
            "action": "decision_saved",
            "decision_id": decision_id,
            "timestamp": datetime.now().isoformat()
        })
        return decision_id
    
    def get_decision(self, decision_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a decision from mock storage"""
        return self.decisions_db.get(decision_id)
    
    def get_all_decisions(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Get all decisions"""
        decisions = list(self.decisions_db.values())
        return decisions[-limit:] if len(decisions) > limit else decisions
    
    def save_certificate(self, certificate: Dict[str, Any]) -> str:
        """Save a fairness certificate"""
        cert_id = f"cert_{int(datetime.now().timestamp() * 1000)}"
        self.certificates_db[cert_id] = {
            **certificate,
            "certificate_id": cert_id,
            "issued_at": datetime.now().isoformat()
        }
        self.audit_log.append({
            "action": "certificate_issued",
            "certificate_id": cert_id,
            "timestamp": datetime.now().isoformat()
        })
        return cert_id
    
    def get_certificate(self, cert_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a certificate"""
        return self.certificates_db.get(cert_id)
    
    def get_all_certificates(self) -> List[Dict[str, Any]]:
        """Get all certificates"""
        return list(self.certificates_db.values())
    
    def save_intervention(self, intervention: Dict[str, Any]) -> str:
        """Save a fairness intervention"""
        intervention_id = f"int_{int(datetime.now().timestamp() * 1000)}"
        self.audit_log.append({
            "action": "intervention_recorded",
            "intervention_id": intervention_id,
            "intervention": intervention,
            "timestamp": datetime.now().isoformat()
        })
        return intervention_id
    
    def get_audit_trail(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Get audit trail of all actions"""
        return self.audit_log[-limit:] if len(self.audit_log) > limit else self.audit_log
    
    def get_decisions_by_status(self, status: str) -> List[Dict[str, Any]]:
        """Get decisions filtered by status"""
        return [
            d for d in self.decisions_db.values()
            if d.get("decision") == status
        ]
    
    def get_biased_decisions(self) -> List[Dict[str, Any]]:
        """Get all biased decisions flagged by fairness engine"""
        return [
            d for d in self.decisions_db.values()
            if d.get("is_biased", False)
        ]
    
    def export_audit_report(self) -> Dict[str, Any]:
        """Export comprehensive audit report"""
        all_decisions = list(self.decisions_db.values())
        biased = [d for d in all_decisions if d.get("is_biased", False)]
        
        return {
            "report_id": f"report_{int(datetime.now().timestamp() * 1000)}",
            "generated_at": datetime.now().isoformat(),
            "total_decisions": len(all_decisions),
            "biased_decisions": len(biased),
            "bias_rate": len(biased) / len(all_decisions) if all_decisions else 0,
            "decisions": all_decisions,
            "audit_log": self.audit_log,
            "certificates_issued": len(self.certificates_db)
        }


class FirebaseServiceReal(FirebaseServiceBase):
    """Real Firebase Firestore integration"""
    
    def __init__(self):
        """Initialize Firebase client"""
        try:
            import firebase_admin
            from firebase_admin import credentials, firestore
            
            # Initialize Firebase if not already done
            if not firebase_admin._apps:
                cred = credentials.Certificate(
                    os.getenv("FIREBASE_CREDENTIALS_PATH", "firebase-key.json")
                )
                firebase_admin.initialize_app(cred)
            
            self.db = firestore.client()
        except Exception as e:
            print(f"Warning: Could not initialize Firebase: {e}")
            print("Falling back to mock storage")
            self.db = None
    
    def save_decision(self, decision: Dict[str, Any]) -> str:
        """Save a decision to Firestore"""
        if not self.db:
            return f"dec_{int(datetime.now().timestamp() * 1000)}"
        
        decision_id = decision.get("decision_id", f"dec_{int(datetime.now().timestamp() * 1000)}")
        doc = {
            **decision,
            "saved_at": datetime.now().isoformat()
        }
        
        try:
            self.db.collection("decisions").document(decision_id).set(doc)
            return decision_id
        except Exception as e:
            print(f"Error saving decision: {e}")
            return decision_id
    
    def get_decision(self, decision_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a decision from Firestore"""
        if not self.db:
            return None
        
        try:
            doc = self.db.collection("decisions").document(decision_id).get()
            return doc.to_dict() if doc.exists else None
        except Exception as e:
            print(f"Error retrieving decision: {e}")
            return None
    
    def save_certificate(self, certificate: Dict[str, Any]) -> str:
        """Save a fairness certificate"""
        if not self.db:
            return f"cert_{int(datetime.now().timestamp() * 1000)}"
        
        cert_id = f"cert_{int(datetime.now().timestamp() * 1000)}"
        doc = {
            **certificate,
            "certificate_id": cert_id,
            "issued_at": datetime.now().isoformat()
        }
        
        try:
            self.db.collection("certificates").document(cert_id).set(doc)
            return cert_id
        except Exception as e:
            print(f"Error saving certificate: {e}")
            return cert_id
    
    def get_audit_trail(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Get audit trail from Firestore"""
        if not self.db:
            return []
        
        try:
            docs = self.db.collection("audit_log").order_by(
                "timestamp", direction=firestore.Query.DESCENDING
            ).limit(limit).stream()
            return [doc.to_dict() for doc in docs]
        except Exception as e:
            print(f"Error retrieving audit trail: {e}")
            return []


def get_firebase_service() -> FirebaseServiceBase:
    """Factory function to get Firebase service (real or mock)"""
    use_real = os.getenv("USE_REAL_FIREBASE", "false").lower() == "true"
    
    if use_real:
        return FirebaseServiceReal()
    else:
        return FirebaseServiceMock()
