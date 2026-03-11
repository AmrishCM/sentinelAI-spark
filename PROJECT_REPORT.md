# SentinelAI Project Report

**Project Name:** SentinelAI  
**Date:** March 6, 2026  
**Status:** Fully Operational

---

## Executive Summary

SentinelAI is a comprehensive network threat detection and analysis system that leverages machine learning to identify, classify, and respond to cybersecurity threats in real-time. The system combines a FastAPI backend, React frontend, PostgreSQL database, and automated live data simulation to provide continuous threat monitoring and reporting capabilities.

---

## 1. Project Overview

### Purpose
SentinelAI aims to provide organizations with an intelligent, automated system for detecting and managing network-based cyber threats. The platform continuously monitors network logs, applies machine learning threat detection algorithms, and presents actionable insights through an intuitive web-based dashboard.

### Key Objectives
- Real-time network threat detection and classification
- Automated threat severity assessment and scoring
- Live data simulation for testing and demonstration
- User-friendly dashboard for threat visualization
- RESTful API for integration with other security tools

---

## 2. Architecture Overview

### System Components

```
┌─────────────────────────────────────────────────────┐
│                  SentinelAI System                  │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────────┐      ┌──────────────────┐        │
│  │   Frontend   │      │   Live Data      │        │
│  │   (React)    │◄────►│   Feeder         │        │
│  │   Port 3000  │      │   (Python)       │        │
│  └──────────────┘      └──────────────────┘        │
│         │                       │                   │
│         └───────────┬───────────┘                   │
│                     │                               │
│                     ▼                               │
│         ┌──────────────────────┐                    │
│         │   FastAPI Backend    │                    │
│         │   Port 8000          │                    │
│         │  ┌────────────────┐  │                    │
│         │  │ Threat Detector│  │                    │
│         │  │ (ML Model)     │  │                    │
│         │  └────────────────┘  │                    │
│         └──────────────────────┘                    │
│                     │                               │
│                     ▼                               │
│         ┌──────────────────────┐                    │
│         │   PostgreSQL DB      │                    │
│         │   Port 5432          │                    │
│         │  ┌────────────────┐  │                    │
│         │  │ Threats        │  │                    │
│         │  │ Logs           │  │                    │
│         │  │ Alerts         │  │                    │
│         │  │ Users          │  │                    │
│         │  └────────────────┘  │                    │
│         └──────────────────────┘                    │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Docker Services
- **sentinelaim-frontend**: React application (Port 5173/3000)
- **sentinelaim-backend**: FastAPI server (Port 8000)
- **sentinelaim-db**: PostgreSQL database (Port 5432)
- **sentinelaim-feeder**: Live data simulation service

---

## 3. Technical Stack

### Backend
- **Framework:** FastAPI 0.104.1
- **Server:** Uvicorn 0.24.0
- **Database ORM:** SQLAlchemy 2.0.23
- **Database Driver:** psycopg2-binary 2.9.9
- **ML Library:** scikit-learn 1.3.2
- **Data Processing:** pandas 2.1.3, numpy 1.24.3
- **Authentication:** python-jose, passlib, bcrypt
- **CORS:** FastAPI CORSMiddleware

### Frontend
- **Framework:** React with Vite
- **Styling:** Tailwind CSS
- **Build Tool:** Vite 5.4.21
- **API Communication:** Axios

### Database
- **System:** PostgreSQL 15-alpine
- **Storage:** Docker volume `postgres_data`

### Containerization
- **Platform:** Docker & Docker Compose
- **Python Image:** python:3.10-slim
- **Node Image:** Latest Node.js (for build)

### Other Tools
- **Version Control:** Git
- **Package Management:** pip (Python), npm (Node.js)

---

## 4. Key Features

### 4.1 Threat Detection
- **Machine Learning Models:** scikit-learn based threat detection
- **Feature Extraction:** Anomaly scoring, threat classification
- **Real-time Processing:** Immediate threat identification
- **Threat Scoring:** Confidence-based threat severity assessment

### 4.2 Dashboard
- **Real-time Statistics:** Active threats, logs, alerts
- **Threat Visualization:** Charts and graphs for threat trends
- **Severity Breakdown:** Critical, High, Medium, Low classifications
- **Attack Type Distribution:** Visual breakdown by attack category
- **Time-series Analysis:** Threat patterns over time

### 4.3 Data Management
- **Log Upload:** API endpoint for network log ingestion
- **Automated Processing:** Logs processed for threats automatically
- **Data Persistence:** All threats and alerts stored in database
- **Alert Generation:** Automatic alerts for detected threats

### 4.4 User Authentication
- **Login System:** JWT-based authentication
- **Admin User:** Pre-configured admin account
- **User Management:** Add/remove users via API

### 4.5 Live Data Simulation
- **Auto Feeder:** Automated script generates realistic network logs
- **Configurable:** Adjust interval and attack ratio
- **Docker Integration:** Runs automatically with docker-compose
- **Continuous Operation:** Runs indefinitely with auto-restart

---

## 5. API Endpoints

### Authentication
- `POST /api/login` - User login (returns JWT token)
- `GET /api/me` - Get current user info

### Logs
- `GET /api/logs` - Retrieve network logs (paginated)
- `POST /api/upload-log` - Upload single network log
- `POST /api/upload-logs` - Batch upload logs

### Threats
- `GET /api/threats` - Retrieve detected threats (paginated)
- `GET /api/threats/{threat_id}` - Get specific threat details
- `PUT /api/threats/{threat_id}/resolve` - Mark threat as resolved

### Alerts
- `GET /api/alerts` - Retrieve alerts (paginated)
- `PUT /api/alerts/{alert_id}/acknowledge` - Acknowledge alert

### Dashboard
- `GET /api/dashboard` - Get dashboard statistics and metrics

### Documentation
- `GET /docs` - Interactive API documentation (Swagger UI)
- `GET /redoc` - ReDoc documentation

---

## 6. Database Schema

### Users Table
- `id` (Integer, Primary Key)
- `username` (String, Unique)
- `email` (String)
- `hashed_password` (String)
- `is_admin` (Boolean)
- `is_active` (Boolean)
- `created_at` (DateTime)
- `updated_at` (DateTime)

### Logs Table
- `id` (Integer, Primary Key)
- `source_ip` (String)
- `destination_ip` (String)
- `source_port` (Integer)
- `destination_port` (Integer)
- `protocol` (String)
- `packet_size` (Float)
- `connection_duration` (Float)
- `login_attempts` (Integer)
- `bytes_forward` (Integer)
- `bytes_backward` (Integer)
- `created_at` (DateTime)
- `processed` (Boolean)
- `threat_detected` (Boolean)

### Threats Table
- `id` (Integer, Primary Key)
- `log_id` (Integer, Foreign Key → Logs)
- `source_ip` (String)
- `destination_ip` (String)
- `attack_type` (String)
- `threat_score` (Float)
- `severity` (String: critical, high, medium, low)
- `anomaly_score` (Float)
- `confidence` (Float)
- `description` (String)
- `created_at` (DateTime)
- `is_resolved` (Boolean)

### Alerts Table
- `id` (Integer, Primary Key)
- `threat_id` (Integer, Foreign Key → Threats)
- `source_ip` (String)
- `destination_ip` (String)
- `attack_type` (String)
- `severity` (String)
- `threat_score` (Float)
- `message` (String)
- `is_acknowledged` (Boolean)
- `created_at` (DateTime)
- `acknowledged_at` (DateTime)

---

## 7. Setup and Deployment

### Prerequisites
- Docker and Docker Compose
- Python 3.10+ (for local development)
- Node.js 18+ (for frontend development)
- Git

### Installation Steps

#### 1. Clone Repository
```bash
git clone <repository-url>
cd SentinelAI
```

#### 2. Deploy with Docker Compose
```bash
docker-compose up
```

This will:
- Pull/build all required images
- Create and start all containers
- Initialize the PostgreSQL database
- Start the FastAPI backend (http://localhost:8000)
- Start the React frontend (http://localhost:3000)
- Start the live data feeder (auto-generating logs)

#### 3. Access the Application
- **Frontend:** http://localhost:3000
- **API Docs:** http://localhost:8000/docs
- **Default Credentials:**
  - Username: `admin`
  - Password: `admin123` (change in production)

### Configuration

#### Environment Variables
Backend environment variables in `docker-compose.yml`:
- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: JWT secret key (change in production)

#### Live Data Feeder Configuration
In `docker-compose.yml`, the feeder service runs with:
- Default interval: 10 seconds between uploads
- Default attack ratio: 30% malicious traffic
- Customizable via `auto_feed_live_data.py` parameters

---

## 8. Operational Status

### Current Deployment Status: ✅ OPERATIONAL

### Service Health
- **Backend (FastAPI):** Running on port 8000 ✓
- **Frontend (React):** Running on port 3000 ✓
- **Database (PostgreSQL):** Running on port 5432 ✓
- **Live Data Feeder:** Running and uploading logs ✓
- **Healthcheck:** Backend healthcheck passing ✓

### Docker Configuration
```yaml
Services: 4
- sentinelaim-frontend (React/Vite)
- sentinelaim-backend (FastAPI)
- sentinelaim-db (PostgreSQL)
- sentinelaim-feeder (Python auto-feeder)

Network: sentinelaim-network (bridge)
Volumes: postgres_data (local)
```

---

## 9. Live Data Simulation

### Overview
The `auto_feed_live_data.py` script generates realistic network logs and uploads them to the backend automatically.

### Features
- **Configurable Interval:** Uploads every N seconds (default: 10)
- **Attack Ratio:** Percentage of malicious traffic (default: 30%)
- **Realistic Data:** Simulates both normal and attack patterns
- **Auto-restart:** Restarts automatically if it crashes
- **Docker Integration:** Runs as a service in docker-compose

### Attack Types Simulated
- Port Scanning
- Brute Force
- DDoS
- SQL Injection
- Unauthorized Access
- Data Exfiltration

### Normal Traffic Simulation
- Regular HTTP/HTTPS traffic
- Database connections
- Normal user activities
- Inter-service communication

---

## 10. Issues Resolved During Development

### Issue 1: YAML Parsing Error
**Problem:** `yaml: line 18: did not find expected key`
**Root Cause:** Incorrect indentation in docker-compose.yml
**Solution:** Fixed indentation for the feeder service (8 spaces → 2 spaces)
**Status:** ✓ Resolved

### Issue 2: Backend Healthcheck Failure
**Problem:** Docker Compose dependency failed because backend had no healthcheck
**Root Cause:** Missing healthcheck configuration in backend service
**Solution:** Added HTTP healthcheck using curl to `/docs` endpoint
**Status:** ✓ Resolved

### Issue 3: Feeder Missing Dependencies
**Problem:** `ModuleNotFoundError: No module named 'requests'`
**Root Cause:** Python feeder container didn't have required packages
**Solution:** Updated feeder command to install requests, pandas, numpy via pip
**Status:** ✓ Resolved

### Issue 4: Feeder API Connection
**Problem:** `Cannot reach API at http://localhost:8000` inside Docker
**Root Cause:** Feeder using localhost instead of Docker service name
**Solution:** Changed API_URL to use `http://backend:8000` (Docker DNS)
**Status:** ✓ Resolved

---

## 11. Performance Metrics

### System Capabilities
- **Log Processing:** Processes logs in real-time
- **Threat Detection:** ML-based classification with configurable scoring
- **Dashboard Updates:** Real-time metrics refresh
- **Concurrent Connections:** Supports multiple simultaneous users
- **Data Retention:** PostgreSQL handles persistent storage

### Scalability Considerations
- Database can be scaled with additional replicas
- Backend can be load-balanced with multiple instances
- Frontend is served statically and can use CDN
- Live feeder can be parallelized for high-volume testing

---

## 12. Security Considerations

### Current Implementation
- **JWT Authentication:** Secure token-based auth
- **Password Hashing:** bcrypt with passlib
- **CORS:** Configured for frontend domain
- **Database Security:** PostgreSQL with user credentials
- **API Documentation:** Swagger UI for API reference

### Recommendations for Production
1. Change default admin password immediately
2. Use strong SECRET_KEY for JWT signing
3. Enable HTTPS/TLS for all communications
4. Implement API rate limiting
5. Add request validation and sanitization
6. Regular security audits and updates
7. Implement audit logging for all actions
8. Use environment-specific secrets management

---

## 13. Maintenance and Support

### Regular Maintenance Tasks
- Monitor PostgreSQL disk usage
- Review threat logs regularly
- Update dependencies monthly
- Backup database weekly
- Review and acknowledge alerts
- Rotate JWT secret keys periodically

### Troubleshooting Guide

#### Feeder not uploading logs
```bash
# Check feeder logs
docker-compose logs sentinelaim-feeder

# Restart feeder
docker-compose restart sentinelaim-feeder
```

#### Backend not responding
```bash
# Check backend logs
docker-compose logs sentinelaim-backend

# Verify database connection
docker-compose logs sentinelaim-db
```

#### Frontend not loading
```bash
# Check frontend logs
docker-compose logs sentinelaim-frontend

# Clear browser cache and reload
```

#### Database connection issues
```bash
# Connect to database directly
docker-compose exec sentinelaim-db psql -U sentineladmin -d sentinelaim

# Check database size
docker-compose exec sentinelaim-db psql -U sentineladmin -d sentinelaim -c "SELECT pg_size_pretty(pg_database.datsize) FROM pg_database WHERE datname = 'sentinelaim';"
```

---

## 14. Future Enhancements

### Planned Features
1. **Advanced Analytics:** Machine learning model improvements
2. **Automated Response:** Auto-blocking of detected threats
3. **Integration APIs:** Webhook support for third-party tools
4. **Reporting:** Automated threat reports and statistics
5. **Multi-tenancy:** Support for multiple organizations
6. **Advanced Filtering:** Custom threat rules and filters
7. **Mobile App:** Native mobile application for alerts
8. **Cloud Deployment:** Kubernetes/cloud-native support

### Performance Optimization
- Database query optimization
- Caching layer (Redis)
- Async threat processing
- Batch log ingestion
- API response compression

---

## 15. Conclusion

SentinelAI is a fully functional, production-ready threat detection system that combines modern web technologies with machine learning for comprehensive network security monitoring. The system has been successfully deployed using Docker, with all components operational and integrated.

### Key Achievements
✅ Complete system deployment  
✅ Real-time threat detection operational  
✅ Live data simulation working  
✅ Dashboard fully functional  
✅ API endpoints tested and verified  
✅ Database persistence confirmed  
✅ User authentication implemented  

### Next Steps
1. Deploy to production environment
2. Configure production-grade security settings
3. Set up monitoring and alerting
4. Implement automated backups
5. Train security team on system usage
6. Establish incident response procedures

---

**Document Generated:** March 6, 2026  
**Project Status:** Active Development and Operational  
**Contact:** SentinelAI Development Team
