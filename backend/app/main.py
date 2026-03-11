# FastAPI main application
import os
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.models.database import init_db, get_db
from sqlalchemy.orm import Session
from app.routes import auth, logs, threats

# Initialize FastAPI app
app = FastAPI(
    title="SentinelAI",
    description="Full-stack AI Cybersecurity Monitoring System",
    version="1.0.0"
)

# Add CORS middleware for frontend communication
cors_origins_env = os.getenv("CORS_ORIGINS", "").strip()
if cors_origins_env:
    cors_origins = [origin.strip() for origin in cors_origins_env.split(",") if origin.strip()]
else:
    cors_origins = ["http://localhost:3000", "http://localhost:5173"]

allow_credentials = os.getenv("CORS_ALLOW_CREDENTIALS", "true").lower() == "true"
if "*" in cors_origins:
    # Wildcard origins cannot be used with credentials.
    allow_credentials = False

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=allow_credentials,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database
@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    init_db()
    print("Database initialized")

# Sample data loading endpoint
@app.post("/api/load-sample-data", tags=["admin"])
async def load_sample_data(db: Session = Depends(get_db)):
    """Load sample data for demonstration purposes"""
    from app.models.database import NetworkLog, Threat, Alert
    from app.services.threat_service import ThreatService
    
    # Sample data rows - mix of normal and malicious-looking traffic
    sample_data = [
        # Normal traffic
        {'source_ip': '192.168.1.100', 'destination_ip': '10.0.0.1', 'source_port': 54321, 'destination_port': 80, 'protocol': 'TCP', 'packet_size': 512, 'connection_duration': 10.5, 'login_attempts': 0, 'bytes_forward': 5000, 'bytes_backward': 3000},
        {'source_ip': '192.168.1.101', 'destination_ip': '10.0.0.2', 'source_port': 54322, 'destination_port': 443, 'protocol': 'TCP', 'packet_size': 1024, 'connection_duration': 25.3, 'login_attempts': 2, 'bytes_forward': 8000, 'bytes_backward': 5000},
        
        # Brute Force Attack (high login attempts)
        {'source_ip': '10.20.0.50', 'destination_ip': '192.168.1.1', 'source_port': 12345, 'destination_port': 22, 'protocol': 'TCP', 'packet_size': 256, 'connection_duration': 100.2, 'login_attempts': 150, 'bytes_forward': 2000, 'bytes_backward': 1000},
        
        # DDoS-like traffic (very small packets, high rate)
        {'source_ip': '192.168.1.102', 'destination_ip': '8.8.8.8', 'source_port': 52000, 'destination_port': 53, 'protocol': 'UDP', 'packet_size': 32, 'connection_duration': 0.5, 'login_attempts': 0, 'bytes_forward': 50, 'bytes_backward': 25},
        
        # Data exfiltration (large data transfer to external IP)
        {'source_ip': '203.0.113.45', 'destination_ip': '192.168.1.10', 'source_port': 45000, 'destination_port': 3306, 'protocol': 'TCP', 'packet_size': 2048, 'connection_duration': 500.0, 'login_attempts': 75, 'bytes_forward': 500000, 'bytes_backward': 400000},
        
        # Suspicious remote access (port 22, many login attempts)
        {'source_ip': '192.168.1.103', 'destination_ip': '10.0.0.3', 'source_port': 54323, 'destination_port': 22, 'protocol': 'TCP', 'packet_size': 256, 'connection_duration': 450.7, 'login_attempts': 80, 'bytes_forward': 12000, 'bytes_backward': 8000},
        
        # Normal web traffic
        {'source_ip': '192.168.1.104', 'destination_ip': '192.0.2.50', 'source_port': 54324, 'destination_port': 80, 'protocol': 'TCP', 'packet_size': 512, 'connection_duration': 5.2, 'login_attempts': 0, 'bytes_forward': 1000, 'bytes_backward': 500},
        
        # Port scan attempt (sequential port access, many connections)
        {'source_ip': '198.51.100.30', 'destination_ip': '192.168.1.1', 'source_port': 12346, 'destination_port': 22, 'protocol': 'TCP', 'packet_size': 128, 'connection_duration': 20.5, 'login_attempts': 200, 'bytes_forward': 500, 'bytes_backward': 200},
        
        # High-speed data transfer (potential malware C&C)
        {'source_ip': '192.168.1.105', 'destination_ip': '10.0.0.4', 'source_port': 54325, 'destination_port': 443, 'protocol': 'TCP', 'packet_size': 2048, 'connection_duration': 600.3, 'login_attempts': 0, 'bytes_forward': 2500000, 'bytes_backward': 1500000},
        
        # Normal HTTPS
        {'source_ip': '192.168.1.106', 'destination_ip': '172.16.0.1', 'source_port': 54326, 'destination_port': 443, 'protocol': 'TCP', 'packet_size': 1024, 'connection_duration': 30.1, 'login_attempts': 1, 'bytes_forward': 8000, 'bytes_backward': 4000},
    ]
    
    try:
        # First, delete existing data to avoid duplicates
        db.query(Alert).delete()
        db.query(Threat).delete()
        db.query(NetworkLog).delete()
        db.commit()
        
        threat_service = ThreatService()
        loaded_count = 0
        threat_count = 0
        
        for row in sample_data:
            # Create network log
            log = NetworkLog(
                source_ip=row['source_ip'],
                destination_ip=row['destination_ip'],
                source_port=row['source_port'],
                destination_port=row['destination_port'],
                protocol=row['protocol'],
                packet_size=row['packet_size'],
                connection_duration=row['connection_duration'],
                login_attempts=row['login_attempts'],
                bytes_forward=row['bytes_forward'],
                bytes_backward=row['bytes_backward']
            )
            
            db.add(log)
            db.flush()  # Get the log ID
            
            # Manually create threats for suspicious traffic based on heuristics
            is_threat = False
            threat_type = "normal"
            threat_score = 0.0
            severity = "low"
            
            # Simple heuristic-based threat detection
            if row['login_attempts'] > 50:
                is_threat = True
                threat_type = "brute_force"
                threat_score = min(0.95, 0.5 + (row['login_attempts'] / 1000.0))
                severity = "high" if row['login_attempts'] > 100 else "medium"
            elif row['bytes_forward'] > 100000 and row['connection_duration'] > 100:
                is_threat = True
                threat_type = "data_exfiltration"
                threat_score = 0.85
                severity = "critical"
            elif row['packet_size'] < 100 and row['connection_duration'] < 2:
                is_threat = True
                threat_type = "ddos"
                threat_score = 0.75
                severity = "critical"
            
            if is_threat:
                threat = Threat(
                    log_id=log.id,
                    source_ip=row['source_ip'],
                    destination_ip=row['destination_ip'],
                    attack_type=threat_type,
                    threat_score=threat_score,
                    severity=severity,
                    anomaly_score=threat_score,
                    confidence=0.9,
                    description=f"Detected {threat_type} attack from {row['source_ip']}"
                )
                db.add(threat)
                db.flush()
                
                # Create alert for the threat
                alert = Alert(
                    threat_id=threat.id,
                    source_ip=row['source_ip'],
                    destination_ip=row['destination_ip'],
                    attack_type=threat_type,
                    severity=severity,
                    threat_score=threat_score,
                    message=f"Security Alert: {threat_type.upper()} attack detected from {row['source_ip']}"
                )
                db.add(alert)
                threat_count += 1
            else:
                log.threat_detected = False
            
            log.processed = True
            db.add(log)
            loaded_count += 1
        
        db.commit()
        
        return {
            "message": "Sample data loaded successfully",
            "logs_loaded": loaded_count,
            "threats_detected": threat_count
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error loading sample data: {str(e)}")

# Include routers
app.include_router(auth.router)
app.include_router(logs.router)
app.include_router(threats.router)

# Health check endpoint
@app.get("/health", tags=["health"])
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "SentinelAI"}

# Root endpoint
@app.get("/", tags=["root"])
async def root():
    """Root endpoint with API information"""
    return {
        "name": "SentinelAI",
        "version": "1.0.0",
        "description": "Full-stack AI Cybersecurity Monitoring System",
        "docs": "/docs",
        "api_endpoints": {
            "auth": "/api/register, /api/login, /api/me",
            "logs": "/api/upload-logs, /api/upload-log, /api/logs",
            "threats": "/api/threats, /api/alerts, /api/dashboard",
            "analytics": "/api/analytics/trends, /api/analytics/distribution"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
