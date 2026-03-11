# Threat detection models and prediction logic
import numpy as np
import pickle
import os
from typing import Dict, Tuple
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.preprocessing import StandardScaler

class ThreatDetector:
    """
    Threat detection using Isolation Forest (anomaly detection)
    and Random Forest (attack classification)
    """
    
    def __init__(self, model_dir: str = "./models"):
        self.model_dir = model_dir
        self.isolation_forest = None
        self.random_forest = None
        self.scaler = None
        self.load_models()
    
    def load_models(self):
        """Load pre-trained models from disk"""
        iso_forest_path = os.path.join(self.model_dir, "isolation_forest_model.pkl")
        rf_path = os.path.join(self.model_dir, "random_forest_model.pkl")
        scaler_path = os.path.join(self.model_dir, "scaler.pkl")
        
        try:
            if os.path.exists(iso_forest_path):
                with open(iso_forest_path, 'rb') as f:
                    self.isolation_forest = pickle.load(f)
            
            if os.path.exists(rf_path):
                with open(rf_path, 'rb') as f:
                    self.random_forest = pickle.load(f)
            
            if os.path.exists(scaler_path):
                with open(scaler_path, 'rb') as f:
                    self.scaler = pickle.load(f)
        except Exception as e:
            print(f"Error loading models: {e}")
            print("Models will be trained on first use")
    
    def save_models(self):
        """Save trained models to disk"""
        os.makedirs(self.model_dir, exist_ok=True)
        
        if self.isolation_forest:
            with open(os.path.join(self.model_dir, "isolation_forest_model.pkl"), 'wb') as f:
                pickle.dump(self.isolation_forest, f)
        
        if self.random_forest:
            with open(os.path.join(self.model_dir, "random_forest_model.pkl"), 'wb') as f:
                pickle.dump(self.random_forest, f)
        
        if self.scaler:
            with open(os.path.join(self.model_dir, "scaler.pkl"), 'wb') as f:
                pickle.dump(self.scaler, f)
    
    def detect_anomaly(self, features: np.ndarray) -> float:
        """
        Detect anomalies using Isolation Forest
        Returns anomaly score (0.0 to 1.0)
        """
        if self.isolation_forest is None:
            return 0.0
        
        # Scale features
        if self.scaler:
            features_scaled = self.scaler.transform(features.reshape(1, -1))
        else:
            features_scaled = features.reshape(1, -1)
        
        # Isolation Forest returns -1 for anomalies, 1 for normal
        # Convert to probability score
        anomaly_pred = self.isolation_forest.predict(features_scaled)[0]
        
        # Get anomaly score from decision_function
        # Convert to 0-1 range
        anomaly_score = -self.isolation_forest.score_samples(features_scaled)[0]
        # Normalize to 0-1
        anomaly_score = 1.0 / (1.0 + np.exp(-anomaly_score))
        
        return float(anomaly_score)
    
    def classify_attack(self, features: np.ndarray) -> Tuple[str, float]:
        """
        Classify attack type using Random Forest
        Returns: (attack_type, confidence)
        """
        if self.random_forest is None:
            return "normal", 0.0
        
        # Scale features
        if self.scaler:
            features_scaled = self.scaler.transform(features.reshape(1, -1))
        else:
            features_scaled = features.reshape(1, -1)
        
        # Predict
        prediction = self.random_forest.predict(features_scaled)[0]
        probabilities = self.random_forest.predict_proba(features_scaled)[0]
        confidence = float(np.max(probabilities))
        
        # Map to class labels
        attack_types = ["normal", "ddos", "brute_force", "phishing", "malware"]
        attack_type = attack_types[int(prediction)] if int(prediction) < len(attack_types) else "normal"
        
        return attack_type, confidence
    
    def detect_threat(self, features: np.ndarray) -> Dict:
        """
        Detect threat using both anomaly detection and classification
        Returns: threat detection results
        """
        anomaly_score = self.detect_anomaly(features)
        attack_type, confidence = self.classify_attack(features)
        
        # Calculate overall threat score
        threat_score = (anomaly_score + confidence) / 2.0
        
        # Determine severity
        if threat_score >= 0.8:
            severity = "critical"
        elif threat_score >= 0.6:
            severity = "high"
        elif threat_score >= 0.4:
            severity = "medium"
        else:
            severity = "low"
        
        return {
            'attack_type': attack_type,
            'threat_score': float(threat_score),
            'severity': severity,
            'anomaly_score': float(anomaly_score),
            'confidence': float(confidence)
        }
    
    def batch_detect(self, features_batch: np.ndarray) -> list:
        """Detect threats in batch"""
        results = []
        for features in features_batch:
            result = self.detect_threat(features)
            results.append(result)
        return results
    
    def train_isolation_forest(self, X_train: np.ndarray, contamination: float = 0.1):
        """Train Isolation Forest model"""
        self.isolation_forest = IsolationForest(
            contamination=contamination,
            random_state=42,
            n_estimators=100
        )
        self.isolation_forest.fit(X_train)
    
    def train_random_forest(self, X_train: np.ndarray, y_train: np.ndarray):
        """Train Random Forest classifier"""
        self.random_forest = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            n_jobs=-1
        )
        self.random_forest.fit(X_train, y_train)
    
    def train_scaler(self, X_train: np.ndarray):
        """Train feature scaler"""
        self.scaler = StandardScaler()
        self.scaler.fit(X_train)
