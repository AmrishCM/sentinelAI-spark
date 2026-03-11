# Database models for SentinelAI
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, Boolean, Text, Enum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import enum
import os

# Database configuration
# Prefer DATABASE_URL (Render, etc.), fallback to SQLite for local dev/demo.
DB_TYPE = os.getenv("DB_TYPE", "").lower()
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    if DB_TYPE == "postgresql":
        DATABASE_URL = "postgresql://sentineladmin:sentinelpass123@localhost:5432/sentinelaim"
    else:
        DATABASE_URL = "sqlite:///./sentinelaim.db"

# SQLAlchemy prefers postgresql:// over postgres://
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

# SQLAlchemy setup
is_sqlite = DATABASE_URL.startswith("sqlite")
if is_sqlite:
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False}, echo=True)
else:
    engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Threat severity enum
class ThreatSeverity(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

# Attack type enum
class AttackType(str, enum.Enum):
    NORMAL = "normal"
    DDoS = "ddos"
    BRUTE_FORCE = "brute_force"
    PHISHING = "phishing"
    MALWARE = "malware"

# User model
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_admin = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Network log model
class NetworkLog(Base):
    __tablename__ = "logs"
    
    id = Column(Integer, primary_key=True, index=True)
    source_ip = Column(String, index=True)
    destination_ip = Column(String, index=True)
    source_port = Column(Integer)
    destination_port = Column(Integer)
    protocol = Column(String)  # TCP, UDP, ICMP, etc.
    packet_size = Column(Integer)
    connection_duration = Column(Float)  # in seconds
    login_attempts = Column(Integer, default=0)
    bytes_forward = Column(Integer)
    bytes_backward = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    processed = Column(Boolean, default=False)
    threat_detected = Column(Boolean, default=False)

# Threat detection result model
class Threat(Base):
    __tablename__ = "threats"
    
    id = Column(Integer, primary_key=True, index=True)
    log_id = Column(Integer, index=True)
    source_ip = Column(String, index=True)
    destination_ip = Column(String, index=True)
    attack_type = Column(String)  # normal, ddos, brute_force, phishing, malware
    threat_score = Column(Float)  # 0.0 to 1.0
    severity = Column(String)  # low, medium, high, critical
    anomaly_score = Column(Float)  # Isolation Forest score
    confidence = Column(Float)  # Model confidence
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    is_resolved = Column(Boolean, default=False)

# Alert model
class Alert(Base):
    __tablename__ = "alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    threat_id = Column(Integer, index=True)
    source_ip = Column(String, index=True)
    destination_ip = Column(String, index=True)
    attack_type = Column(String)
    severity = Column(String)
    threat_score = Column(Float)
    message = Column(Text)
    is_acknowledged = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    acknowledged_at = Column(DateTime, nullable=True)

# Create all tables
def init_db():
    """Initialize database tables and create default admin user"""
    Base.metadata.create_all(bind=engine)
    
    # Create default admin user if it doesn't exist
    db = SessionLocal()
    try:
        # Check if admin user exists
        from app.utils.security import get_password_hash
        admin_user = db.query(User).filter(User.username == "admin").first()
        
        if not admin_user:
            # Hash the password
            hashed_password = get_password_hash("admin123")
            admin_user = User(
                username="admin",
                email="admin@sentinelaim.local",
                hashed_password=hashed_password,
                is_admin=True,
                is_active=True
            )
            db.add(admin_user)
            db.commit()
            print("Default admin user created (username: admin, password: admin123)")
        else:
            print("Admin user already exists")
    except Exception as e:
        print(f"Error creating default admin user: {e}")
        db.rollback()
    finally:
        db.close()

# Dependency for getting database session
def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
