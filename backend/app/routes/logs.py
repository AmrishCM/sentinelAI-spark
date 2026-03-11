# Network log routes
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db, NetworkLog
from app.models.schemas import NetworkLogCreate, NetworkLogResponse, LogBatch, BulkAnalyticsResponse
from app.services.threat_service import ThreatService

router = APIRouter(prefix="/api", tags=["logs"])
threat_service = ThreatService()

@router.post("/upload-logs", response_model=BulkAnalyticsResponse)
def upload_logs(batch: LogBatch, db: Session = Depends(get_db)):
    """
    Upload network logs for threat detection
    
    Args:
        batch: Batch of network logs
        db: Database session
        
    Returns:
        Processing results with threat detection summary
    """
    logs = []
    
    # Create NetworkLog objects
    for log_data in batch.logs:
        db_log = NetworkLog(**log_data.dict())
        db.add(db_log)
        logs.append(db_log)
    
    db.flush()  # Get IDs
    
    # Process logs for threat detection
    results = threat_service.batch_process_logs(db, logs)
    
    return results

@router.post("/upload-log", response_model=NetworkLogResponse)
def upload_single_log(log: NetworkLogCreate, db: Session = Depends(get_db)):
    """
    Upload a single network log
    
    Args:
        log: Network log data
        db: Database session
        
    Returns:
        Created log information
    """
    db_log = NetworkLog(**log.dict())
    db.add(db_log)
    db.flush()
    
    # Process for threats
    threat_service.process_log(db, db_log)
    
    db.refresh(db_log)
    return db_log

@router.get("/logs", response_model=List[NetworkLogResponse])
def get_logs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Get network logs
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        db: Database session
        
    Returns:
        List of network logs
    """
    logs = db.query(NetworkLog).offset(skip).limit(limit).all()
    return logs

@router.get("/logs/{log_id}", response_model=NetworkLogResponse)
def get_log(log_id: int, db: Session = Depends(get_db)):
    """
    Get a specific log by ID
    
    Args:
        log_id: Log ID
        db: Database session
        
    Returns:
        Log information
    """
    log = db.query(NetworkLog).filter(NetworkLog.id == log_id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Log not found")
    return log
