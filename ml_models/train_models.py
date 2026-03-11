# ML Model training script
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import pickle
import os
from typing import Tuple

class MLModelTrainer:
    """
    Train ML models for threat detection
    Supports CICIDS2017 and NSL-KDD datasets
    """
    
    def __init__(self, model_dir: str = "./models"):
        self.model_dir = model_dir
        os.makedirs(model_dir, exist_ok=True)
    
    def load_cicids2017_dataset(self, filepath: str) -> Tuple[np.ndarray, np.ndarray]:
        """
        Load CICIDS2017 dataset
        
        Expected columns:
        - Destination Port, Protocol, Packet Length, Flow Duration, etc.
        - Label: normal or attack type
        """
        print(f"Loading CICIDS2017 dataset from {filepath}")
        
        df = pd.read_csv(filepath)
        
        # Drop irrelevant columns
        drop_cols = ['Flow ID', 'Source IP', 'Destination IP', 'Timestamp']
        df = df.drop(columns=[col for col in drop_cols if col in df.columns])
        
        # Handle infinite values
        df = df.replace([np.inf, -np.inf], np.nan)
        df = df.fillna(0)
        
        # Separate features and labels
        label_col = 'Label' if 'Label' in df.columns else df.columns[-1]
        y = df[label_col].values
        X = df.drop(columns=[label_col]).values
        
        # Convert labels to numeric
        # 0: normal, 1: DDoS, 2: Brute Force, 3: Phishing, 4: Malware
        label_mapping = {
            'BENIGN': 0,
            'benign': 0,
            'Normal': 0,
            'normal': 0,
            'DDoS': 1,
            'ddos': 1,
            'Brute Force': 2,
            'brute force': 2,
            'brute_force': 2,
            'Phishing': 3,
            'phishing': 3,
            'Malware': 4,
            'malware': 4
        }
        
        y_numeric = np.array([label_mapping.get(label, 0) for label in y])
        
        return X, y_numeric
    
    def load_nsl_kdd_dataset(self, filepath: str) -> Tuple[np.ndarray, np.ndarray]:
        """
        Load NSL-KDD dataset
        
        Expected format: CSV with features and label
        """
        print(f"Loading NSL-KDD dataset from {filepath}")
        
        df = pd.read_csv(filepath, header=None)
        
        # NSL-KDD typically has numeric features and last column is label
        X = df.iloc[:, :-1].values
        y = df.iloc[:, -1].values
        
        # Convert labels to numeric
        label_mapping = {
            'normal': 0,
            'Normal': 0,
            0: 0,
            'dos': 1,
            'DoS': 1,
            1: 1,
            'probe': 2,
            'Probe': 2,
            2: 2,
            'r2l': 3,
            'R2L': 3,
            3: 3,
            'u2r': 4,
            'U2R': 4,
            4: 4
        }
        
        # Remap to our classes: 0: normal, 1: DDoS, 2: Brute Force, 3: Phishing, 4: Malware
        y_numeric = np.array([label_mapping.get(label, 0) for label in y])
        
        # Convert non-numeric values to DDoS (1) for attacks
        for i, val in enumerate(y_numeric):
            if isinstance(val, str):
                y_numeric[i] = 1
        
        return X, y_numeric.astype(int)
    
    def train_models(self, X_train: np.ndarray, y_train: np.ndarray):
        """
        Train both Isolation Forest and Random Forest models
        
        Args:
            X_train: Training features
            y_train: Training labels
        """
        print("Training ML models...")
        
        # Scale features
        print("Scaling features...")
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X_train)
        
        # Train Isolation Forest for anomaly detection
        print("Training Isolation Forest (anomaly detection)...")
        isolation_forest = IsolationForest(
            contamination=0.1,  # 10% expected anomalies
            random_state=42,
            n_estimators=100,
            n_jobs=-1
        )
        isolation_forest.fit(X_scaled)
        
        # Train Random Forest for classification
        print("Training Random Forest (attack classification)...")
        random_forest = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            n_jobs=-1,
            class_weight='balanced'  # Handle class imbalance
        )
        random_forest.fit(X_scaled, y_train)
        
        # Save models
        print("Saving models...")
        with open(os.path.join(self.model_dir, 'scaler.pkl'), 'wb') as f:
            pickle.dump(scaler, f)
        
        with open(os.path.join(self.model_dir, 'isolation_forest_model.pkl'), 'wb') as f:
            pickle.dump(isolation_forest, f)
        
        with open(os.path.join(self.model_dir, 'random_forest_model.pkl'), 'wb') as f:
            pickle.dump(random_forest, f)
        
        # Print model performance
        print("\n=== Model Training Summary ===")
        print(f"Training samples: {len(X_train)}")
        print(f"Feature dimensions: {X_train.shape[1]}")
        print(f"Classes: {np.unique(y_train)}")
        
        # Evaluate Random Forest
        train_accuracy = random_forest.score(X_scaled, y_train)
        print(f"\nRandom Forest Training Accuracy: {train_accuracy:.4f}")
        
        # Feature importance
        print("\nTop 10 Feature Importances:")
        feature_importance = random_forest.feature_importances_
        top_indices = np.argsort(feature_importance)[-10:][::-1]
        for idx in top_indices:
            print(f"  Feature {idx}: {feature_importance[idx]:.4f}")
        
        print("\nModels saved successfully!")
        return isolation_forest, random_forest, scaler
    
    def train_from_cicids2017(self, filepath: str):
        """Train models using CICIDS2017 dataset"""
        X, y = self.load_cicids2017_dataset(filepath)
        self.train_models(X, y)
    
    def train_from_nsl_kdd(self, filepath: str):
        """Train models using NSL-KDD dataset"""
        X, y = self.load_nsl_kdd_dataset(filepath)
        self.train_models(X, y)
    
    @staticmethod
    def generate_synthetic_training_data(n_samples: int = 5000, n_features: int = 18) -> Tuple[np.ndarray, np.ndarray]:
        """
        Generate synthetic training data for demo purposes
        
        Args:
            n_samples: Number of samples
            n_features: Number of features
            
        Returns:
            Synthetic X and y data
        """
        print(f"Generating synthetic training data: {n_samples} samples, {n_features} features")
        
        np.random.seed(42)
        
        # Generate normal traffic
        n_normal = int(n_samples * 0.8)
        X_normal = np.random.normal(100, 50, (n_normal, n_features))
        y_normal = np.zeros(n_normal)
        
        # Generate DDoS patterns
        n_ddos = int(n_samples * 0.05)
        X_ddos = np.random.normal(1000, 200, (n_ddos, n_features))
        y_ddos = np.ones(n_ddos)
        
        # Generate Brute Force patterns
        n_brute = int(n_samples * 0.05)
        X_brute = np.random.normal(200, 80, (n_brute, n_features))
        y_brute = np.full(n_brute, 2)
        
        # Generate Phishing patterns
        n_phishing = int(n_samples * 0.05)
        X_phishing = np.random.normal(150, 60, (n_phishing, n_features))
        y_phishing = np.full(n_phishing, 3)
        
        # Generate Malware patterns
        n_malware = n_samples - n_normal - n_ddos - n_brute - n_phishing
        X_malware = np.random.normal(300, 100, (n_malware, n_features))
        y_malware = np.full(n_malware, 4)
        
        # Combine
        X = np.vstack([X_normal, X_ddos, X_brute, X_phishing, X_malware])
        y = np.hstack([y_normal, y_ddos, y_brute, y_phishing, y_malware])
        
        # Shuffle
        indices = np.random.permutation(len(X))
        X = X[indices]
        y = y[indices]
        
        print(f"Generated data shape: {X.shape}")
        print(f"Class distribution: {np.bincount(y.astype(int))}")
        
        return X, y

# Main execution
if __name__ == "__main__":
    import sys
    
    trainer = MLModelTrainer(model_dir="./models")
    
    if len(sys.argv) > 1:
        dataset_path = sys.argv[1]
        dataset_type = sys.argv[2] if len(sys.argv) > 2 else "cicids2017"
        
        if dataset_type.lower() == "cicids2017":
            trainer.train_from_cicids2017(dataset_path)
        elif dataset_type.lower() == "nsl-kdd":
            trainer.train_from_nsl_kdd(dataset_path)
    else:
        # Generate and train on synthetic data
        print("No dataset provided. Training on synthetic data...")
        X, y = trainer.generate_synthetic_training_data(n_samples=5000, n_features=18)
        trainer.train_models(X, y)
