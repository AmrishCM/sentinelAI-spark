# Pydantic schemas for request/response validation
from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List

# User schemas
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    is_admin: bool
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# Token schema
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse

# Network log schemas
class NetworkLogCreate(BaseModel):
    source_ip: str
    destination_ip: str
    source_port: int
    destination_port: int
    protocol: str
    packet_size: int
    connection_duration: float
    login_attempts: int = 0
    bytes_forward: int = 0
    bytes_backward: int = 0

class NetworkLogResponse(BaseModel):
    id: int
    source_ip: str
    destination_ip: str
    source_port: int
    destination_port: int
    protocol: str
    packet_size: int
    connection_duration: float
    login_attempts: int
    bytes_forward: int
    bytes_backward: int
    created_at: datetime
    threat_detected: bool
    
    class Config:
        from_attributes = True

# Threat detection schemas
class ThreatDetection(BaseModel):
    log_id: int
    source_ip: str
    destination_ip: str
    attack_type: str  # normal, ddos, brute_force, phishing, malware
    threat_score: float
    severity: str  # low, medium, high, critical
    anomaly_score: float
    confidence: float
    description: str

class ThreatResponse(BaseModel):
    id: int
    log_id: int
    source_ip: str
    destination_ip: str
    attack_type: str
    threat_score: float
    severity: str
    anomaly_score: float
    confidence: float
    description: str
    created_at: datetime
    is_resolved: bool
    
    class Config:
        from_attributes = True

# Alert schemas
class AlertCreate(BaseModel):
    threat_id: int
    source_ip: str
    destination_ip: str
    attack_type: str
    severity: str
    threat_score: float
    message: str

class AlertResponse(BaseModel):
    id: int
    threat_id: int
    source_ip: str
    destination_ip: str
    attack_type: str
    severity: str
    threat_score: float
    message: str
    is_acknowledged: bool
    created_at: datetime
    acknowledged_at: Optional[datetime]
    
    class Config:
        from_attributes = True

# Analytics schemas
class ThreatStatsResponse(BaseModel):
    total_threats: int
    critical_count: int
    high_count: int
    medium_count: int
    low_count: int
    unresolved_count: int

class AttackDistribution(BaseModel):
    attack_type: str
    count: int
    percentage: float

class ThreatTrend(BaseModel):
    timestamp: datetime
    count: int

class DashboardStats(BaseModel):
    total_threats_detected: int
    attack_distribution: List[AttackDistribution]
    threat_timeline: List[ThreatTrend]
    latest_alerts: List[AlertResponse]
    suspicious_ips: List[str]
    top_attack_type: str
    critical_threats_count: int

# Batch log upload schema
class LogBatch(BaseModel):
    logs: List[NetworkLogCreate]

class BulkAnalyticsResponse(BaseModel):
    processed: int
    threats_detected: int
    alerts_generated: int
