# Threat detection and management service
from sqlalchemy.orm import Session
from sqlalchemy import desc, func
from app.models.database import NetworkLog, Threat, Alert, ThreatSeverity, AttackType
from app.models.schemas import ThreatDetection, AlertCreate
from app.ml.threat_detector import ThreatDetector
from app.utils.feature_extraction import FeatureExtractor
from typing import List, Dict
from datetime import datetime

class ThreatService:
    """Service for threat detection and management"""
    
    def __init__(self):
        self.threat_detector = ThreatDetector()
        self.feature_extractor = FeatureExtractor()
        self.threat_threshold = 0.5  # Threat score threshold for alerting
    
    def process_log(self, db: Session, log: NetworkLog) -> Dict:
        """
        Process network log and detect threats
        Returns: threat detection results
        """
        # Extract features from log
        log_dict = {
            'source_ip': log.source_ip,
            'destination_ip': log.destination_ip,
            'source_port': log.source_port,
            'destination_port': log.destination_port,
            'protocol': log.protocol,
            'packet_size': log.packet_size,
            'connection_duration': log.connection_duration,
            'login_attempts': log.login_attempts,
            'bytes_forward': log.bytes_forward,
            'bytes_backward': log.bytes_backward
        }
        
        features = self.feature_extractor.extract_features(log_dict)
        
        # Detect threat
        threat_result = self.threat_detector.detect_threat(features)
        
        # Update log
        log.processed = True
        
        # Create threat record if threat detected
        threat_record = None
        if threat_result['threat_score'] > self.threat_threshold:
            log.threat_detected = True
            
            threat_record = Threat(
                log_id=log.id,
                source_ip=log.source_ip,
                destination_ip=log.destination_ip,
                attack_type=threat_result['attack_type'],
                threat_score=threat_result['threat_score'],
                severity=threat_result['severity'],
                anomaly_score=threat_result['anomaly_score'],
                confidence=threat_result['confidence'],
                description=f"Detected {threat_result['attack_type']} attack with score {threat_result['threat_score']:.2f}"
            )
            
            db.add(threat_record)
            db.flush()  # Get the ID
            
            # Create alert
            alert = Alert(
                threat_id=threat_record.id,
                source_ip=log.source_ip,
                destination_ip=log.destination_ip,
                attack_type=threat_result['attack_type'],
                severity=threat_result['severity'],
                threat_score=threat_result['threat_score'],
                message=f"Security Alert: {threat_result['attack_type'].upper()} attack detected from {log.source_ip}"
            )
            
            db.add(alert)
        
        db.add(log)
        db.commit()
        
        return {
            'log_id': log.id,
            'threat_detected': log.threat_detected,
            'threat_score': threat_result['threat_score'],
            'attack_type': threat_result['attack_type'],
            'severity': threat_result['severity']
        }
    
    def batch_process_logs(self, db: Session, logs: List[NetworkLog]) -> Dict:
        """Process multiple logs and detect threats"""
        results = {
            'processed': 0,
            'threats_detected': 0,
            'alerts_generated': 0
        }
        
        for log in logs:
            result = self.process_log(db, log)
            results['processed'] += 1
            if result['threat_detected']:
                results['threats_detected'] += 1
                results['alerts_generated'] += 1
        
        return results
    
    def get_threats(self, db: Session, limit: int = 100, offset: int = 0) -> List[Threat]:
        """Get recent threats"""
        return db.query(Threat).order_by(desc(Threat.created_at)).offset(offset).limit(limit).all()
    
    def get_alerts(self, db: Session, limit: int = 100, offset: int = 0) -> List[Alert]:
        """Get recent alerts"""
        return db.query(Alert).order_by(desc(Alert.created_at)).offset(offset).limit(limit).all()
    
    def get_unresolved_threats(self, db: Session) -> List[Threat]:
        """Get unresolved threats"""
        return db.query(Threat).filter(Threat.is_resolved == False).order_by(desc(Threat.created_at)).all()
    
    def resolve_threat(self, db: Session, threat_id: int) -> Threat:
        """Mark threat as resolved"""
        threat = db.query(Threat).filter(Threat.id == threat_id).first()
        if threat:
            threat.is_resolved = True
            db.commit()
            db.refresh(threat)
        return threat
    
    def acknowledge_alert(self, db: Session, alert_id: int) -> Alert:
        """Acknowledge an alert"""
        alert = db.query(Alert).filter(Alert.id == alert_id).first()
        if alert:
            alert.is_acknowledged = True
            alert.acknowledged_at = datetime.utcnow()
            db.commit()
            db.refresh(alert)
        return alert
    
    def get_threat_stats(self, db: Session) -> Dict:
        """Get threat statistics"""
        total_threats = db.query(func.count(Threat.id)).scalar() or 0
        
        critical_count = db.query(func.count(Threat.id)).filter(
            Threat.severity == 'critical'
        ).scalar() or 0
        
        high_count = db.query(func.count(Threat.id)).filter(
            Threat.severity == 'high'
        ).scalar() or 0
        
        medium_count = db.query(func.count(Threat.id)).filter(
            Threat.severity == 'medium'
        ).scalar() or 0
        
        low_count = db.query(func.count(Threat.id)).filter(
            Threat.severity == 'low'
        ).scalar() or 0
        
        unresolved_count = db.query(func.count(Threat.id)).filter(
            Threat.is_resolved == False
        ).scalar() or 0
        
        return {
            'total_threats': total_threats,
            'critical_count': critical_count,
            'high_count': high_count,
            'medium_count': medium_count,
            'low_count': low_count,
            'unresolved_count': unresolved_count
        }
    
    def get_attack_distribution(self, db: Session) -> List[Dict]:
        """Get attack type distribution"""
        attacks = db.query(
            Threat.attack_type,
            func.count(Threat.id).label('count')
        ).group_by(Threat.attack_type).all()
        
        total = sum([a.count for a in attacks])
        
        return [
            {
                'attack_type': attack.attack_type,
                'count': attack.count,
                'percentage': (attack.count / total * 100) if total > 0 else 0
            }
            for attack in attacks
        ]
    
    def get_threat_timeline(self, db: Session, hours: int = 24) -> List[Dict]:
        """Get threat timeline for the last N hours"""
        from datetime import timedelta
        from sqlalchemy import func as sql_func
        import os
        
        # Use different date grouping based on database type
        db_type = os.getenv("DB_TYPE", "sqlite")
        
        cutoff_time = datetime.utcnow() - timedelta(hours=hours)
        
        if db_type == "postgresql":
            threats = db.query(
                sql_func.date_trunc('hour', Threat.created_at).label('hour'),
                sql_func.count(Threat.id).label('count')
            ).filter(
                Threat.created_at >= cutoff_time
            ).group_by(
                sql_func.date_trunc('hour', Threat.created_at)
            ).order_by('hour').all()
        else:
            # SQLite doesn't have date_trunc, use strftime instead
            threats = db.query(
                sql_func.strftime('%Y-%m-%d %H:00:00', Threat.created_at).label('hour'),
                sql_func.count(Threat.id).label('count')
            ).filter(
                Threat.created_at >= cutoff_time
            ).group_by(
                sql_func.strftime('%Y-%m-%d %H:00:00', Threat.created_at)
            ).order_by('hour').all()
        
        return [
            {'timestamp': str(t.hour), 'count': t.count}
            for t in threats
        ]
    
    def get_suspicious_ips(self, db: Session, limit: int = 10) -> List[str]:
        """Get most suspicious IPs (source of threats)"""
        ips = db.query(
            Threat.source_ip,
            func.count(Threat.id).label('count')
        ).group_by(Threat.source_ip).order_by(
            desc(func.count(Threat.id))
        ).limit(limit).all()
        
        return [ip.source_ip for ip in ips]
