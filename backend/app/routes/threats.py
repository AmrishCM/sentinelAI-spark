# Threat detection routes
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models.schemas import ThreatResponse, AlertResponse, DashboardStats, AttackDistribution, ThreatTrend
from app.services.threat_service import ThreatService

router = APIRouter(prefix="/api", tags=["threats"])
threat_service = ThreatService()

@router.get("/threats", response_model=List[ThreatResponse])
def get_threats(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Get detected threats
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        db: Database session
        
    Returns:
        List of threats
    """
    threats = threat_service.get_threats(db, limit=limit, offset=skip)
    return threats

@router.get("/threats/{threat_id}", response_model=ThreatResponse)
def get_threat(threat_id: int, db: Session = Depends(get_db)):
    """
    Get a specific threat by ID
    
    Args:
        threat_id: Threat ID
        db: Database session
        
    Returns:
        Threat information
    """
    from app.models.database import Threat
    threat = db.query(Threat).filter(Threat.id == threat_id).first()
    if not threat:
        raise HTTPException(status_code=404, detail="Threat not found")
    return threat

@router.post("/threats/{threat_id}/resolve")
def resolve_threat(threat_id: int, db: Session = Depends(get_db)):
    """
    Mark a threat as resolved
    
    Args:
        threat_id: Threat ID
        db: Database session
        
    Returns:
        Updated threat information
    """
    threat = threat_service.resolve_threat(db, threat_id)
    if not threat:
        raise HTTPException(status_code=404, detail="Threat not found")
    return threat

@router.get("/alerts", response_model=List[AlertResponse])
def get_alerts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Get security alerts
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        db: Database session
        
    Returns:
        List of alerts
    """
    alerts = threat_service.get_alerts(db, limit=limit, offset=skip)
    return alerts

@router.post("/alerts/{alert_id}/acknowledge")
def acknowledge_alert(alert_id: int, db: Session = Depends(get_db)):
    """
    Acknowledge an alert
    
    Args:
        alert_id: Alert ID
        db: Database session
        
    Returns:
        Updated alert information
    """
    alert = threat_service.acknowledge_alert(db, alert_id)
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert

@router.get("/dashboard", response_model=DashboardStats)
def get_dashboard_stats(db: Session = Depends(get_db)):
    """
    Get dashboard statistics
    
    Args:
        db: Database session
        
    Returns:
        Dashboard statistics with threats, alerts, and trends
    """
    # Get threat stats
    stats = threat_service.get_threat_stats(db)
    total_threats = stats['total_threats']
    
    # Get attack distribution
    attack_dist = threat_service.get_attack_distribution(db)
    
    # Get threat timeline
    timeline = threat_service.get_threat_timeline(db)
    
    # Convert timeline to proper format
    threat_trends = [
        ThreatTrend(timestamp=item['timestamp'], count=item['count'])
        for item in timeline
    ]
    
    # Get latest alerts
    latest_alerts = threat_service.get_alerts(db, limit=10)
    
    # Get suspicious IPs
    suspicious_ips = threat_service.get_suspicious_ips(db, limit=10)
    
    # Get top attack type
    top_attack_type = "normal"
    if attack_dist:
        top_attack_type = max(attack_dist, key=lambda x: x['count'])['attack_type']
    
    # Convert attack distribution
    attack_distributions = [
        AttackDistribution(
            attack_type=item['attack_type'],
            count=item['count'],
            percentage=item['percentage']
        )
        for item in attack_dist
    ]
    
    return DashboardStats(
        total_threats_detected=total_threats,
        attack_distribution=attack_distributions,
        threat_timeline=threat_trends,
        latest_alerts=latest_alerts,
        suspicious_ips=suspicious_ips,
        top_attack_type=top_attack_type,
        critical_threats_count=stats['critical_count']
    )

@router.get("/analytics/trends")
def get_threat_trends(hours: int = 24, db: Session = Depends(get_db)):
    """
    Get threat trends over time
    
    Args:
        hours: Number of hours to look back
        db: Database session
        
    Returns:
        Threat trend data
    """
    trends = threat_service.get_threat_timeline(db, hours=hours)
    return {'trends': trends}

@router.get("/analytics/distribution")
def get_attack_distribution(db: Session = Depends(get_db)):
    """
    Get attack type distribution
    
    Args:
        db: Database session
        
    Returns:
        Attack distribution data
    """
    distribution = threat_service.get_attack_distribution(db)
    return {'distribution': distribution}
