# SentinelAI Project Structure

Complete file structure and component overview:

```
SentinelAI/
│
├── backend/                          # FastAPI Backend (Python)
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                   # FastAPI application entry point
│   │   │
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── database.py           # SQLAlchemy models & DB config
│   │   │   └── schemas.py            # Pydantic request/response schemas
│   │   │
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py               # /api/register, /api/login, /api/me
│   │   │   ├── logs.py               # /api/upload-logs, /api/upload-log
│   │   │   └── threats.py            # /api/threats, /api/alerts, /api/dashboard
│   │   │
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py       # Authentication logic
│   │   │   └── threat_service.py     # Threat detection & management
│   │   │
│   │   ├── ml/
│   │   │   ├── __init__.py
│   │   │   └── threat_detector.py    # ML models (Isolation Forest + Random Forest)
│   │   │
│   │   └── utils/
│   │       ├── __init__.py
│   │       ├── security.py           # JWT token & password hashing
│   │       └── feature_extraction.py # Network log feature engineering
│   │
│   ├── requirements.txt              # Python dependencies
│   ├── Dockerfile                    # Docker container config
│   └── .env                          # Environment variables (create locally)
│
├── frontend/                         # React Frontend
│   ├── src/
│   │   ├── index.css                 # Global styles with Tailwind
│   │   ├── main.jsx                  # React DOM entry point
│   │   ├── App.jsx                   # Main app router
│   │   │
│   │   ├── pages/
│   │   │   ├── LoginPage.jsx         # Login/Register page
│   │   │   ├── DashboardPage.jsx     # Main dashboard with charts
│   │   │   ├── ThreatsPage.jsx       # Threats management
│   │   │   ├── AlertsPage.jsx        # Security alerts
│   │   │   └── LogsPage.jsx          # Network logs viewer
│   │   │
│   │   ├── components/
│   │   │   └── Navbar.jsx            # Navigation bar
│   │   │
│   │   └── services/
│   │       └── api.js                # Axios API client & endpoints
│   │
│   ├── public/                       # Static assets
│   ├── package.json                  # Node.js dependencies
│   ├── vite.config.js                # Vite build config
│   ├── tailwind.config.js            # Tailwind CSS config
│   ├── postcss.config.js             # PostCSS config
│   ├── nginx.conf                    # Nginx config for production
│   ├── Dockerfile                    # Docker container config
│   └── index.html                    # HTML entry point
│
├── ml_models/                        # Machine Learning
│   └── train_models.py               # ML training script
│       ├── Isolation Forest trainer
│       ├── Random Forest classifier
│       ├── CICIDS2017 dataset loader
│       ├── NSL-KDD dataset loader
│       └── Synthetic data generator
│
├── data/                             # Data & Datasets
│   └── sample_logs.csv               # Example network logs
│
├── docs/                             # Documentation
│   └── (API docs auto-generated)
│
├── README.md                         # Full documentation
├── QUICKSTART.md                     # Quick start guide
├── docker-compose.yml                # Docker compose orchestration
├── setup.sh                          # Setup script (Linux/Mac)
├── setup.ps1                         # Setup script (Windows PowerShell)
├── start.sh                          # Start script (Linux/Mac)
├── start.bat                         # Start script (Windows)
└── .gitignore                        # Git ignore rules

```

## Key Components

### Backend Architecture

**Database Layer (database.py)**
- User model (authentication)
- NetworkLog model (network traffic data)
- Threat model (detected threats)
- Alert model (security alerts)

**ML Layer (threat_detector.py)**
- Isolation Forest: Anomaly detection (0.0-1.0 score)
- Random Forest: Attack classification (5 classes)
- Feature scaling with StandardScaler
- Model persistence (pickle)

**Service Layer**
- AuthService: User management & JWT tokens
- ThreatService: Threat detection & analytics

**API Routes**
- Authentication endpoints
- Log ingestion endpoints
- Threat & alert management
- Analytics & dashboard endpoints

### Frontend Architecture

**Pages**
- LoginPage: User authentication
- DashboardPage: Main dashboard with real-time statistics
- ThreatsPage: Detected threats management
- AlertsPage: Security alerts viewer
- LogsPage: Network log upload & viewing

**Components**
- Navbar: Navigation and user menu

**Services**
- api.js: Centralized API client with Axios

**Styling**
- TailwindCSS for utility-first styling
- Dark theme optimized for security dashboard

### Machine Learning

**Isolation Forest**
- Purpose: Detect anomalies in network traffic
- Input: 18 engineered features
- Output: Anomaly probability (0.0-1.0)
- Contamination: 10%

**Random Forest**
- Purpose: Classify attack type
- Classes: normal, ddos, brute_force, phishing, malware
- Input: Same 18 features
- Output: Attack type + confidence

**Feature Engineering (18 features)**
1. Destination port
2. Is well-known port
3. Protocol (TCP/UDP/ICMP/OTHER)
4. Packet size
5. Bytes forward
6. Bytes backward
7. Total bytes
8. Forward ratio
9. Backward ratio
10. Connection duration
11. Login attempts
12. Suspicious login flag
13. Bytes per second
14. Packets per second
15. Source IP (numeric)
16. Destination IP (numeric)
17. Is source private IP
18. Is destination private IP

### Database Schema

**users**
- id (PK)
- username (unique)
- email (unique)
- hashed_password
- is_admin
- is_active
- created_at
- updated_at

**logs**
- id (PK)
- source_ip
- destination_ip
- source_port
- destination_port
- protocol
- packet_size
- connection_duration
- login_attempts
- bytes_forward
- bytes_backward
- created_at
- processed
- threat_detected

**threats**
- id (PK)
- log_id (FK)
- source_ip
- destination_ip
- attack_type
- threat_score
- severity
- anomaly_score
- confidence
- description
- created_at
- is_resolved

**alerts**
- id (PK)
- threat_id (FK)
- source_ip
- destination_ip
- attack_type
- severity
- threat_score
- message
- is_acknowledged
- created_at
- acknowledged_at

### API Endpoints (30+ endpoints)

**Authentication (3)**
- POST /api/register
- POST /api/login
- GET /api/me

**Logs (4)**
- POST /api/upload-logs
- POST /api/upload-log
- GET /api/logs
- GET /api/logs/{id}

**Threats (6)**
- GET /api/threats
- GET /api/threats/{id}
- POST /api/threats/{id}/resolve
- GET /api/alerts
- POST /api/alerts/{id}/acknowledge
- GET /api/dashboard

**Analytics (2)**
- GET /api/analytics/trends
- GET /api/analytics/distribution

**Health (2)**
- GET /health
- GET /

### Dependencies

**Backend (requirements.txt)**
- fastapi: Web framework
- uvicorn: ASGI server
- sqlalchemy: ORM
- psycopg2-binary: PostgreSQL adapter
- pydantic: Data validation
- python-jose: JWT tokens
- passlib: Password hashing
- scikit-learn: ML models
- numpy, pandas: Data processing

**Frontend (package.json)**
- react: UI framework
- react-dom: React rendering
- react-router-dom: Routing
- axios: HTTP client
- recharts: Data visualization
- tailwindcss: Styling
- lucide-react: Icons
- vite: Build tool

## Configuration Files

**vite.config.js**
- API proxy configuration
- Hot module replacement
- Development server settings

**tailwind.config.js**
- Custom color palette
- Theme extensions
- Component classes

**docker-compose.yml**
- PostgreSQL service
- Backend service
- Frontend service
- Network configuration
- Volume management

**Dockerfile (Backend)**
- Python 3.10 slim base
- Dependencies installation
- Application setup
- Port 8000 exposure

**Dockerfile (Frontend)**
- Node.js 18 build stage
- Vite build process
- Nginx production stage
- Port 80 exposure

## Deployment

**Development**
- Run setup.sh (Linux/Mac) or setup.ps1 (Windows)
- Run start.sh (Linux/Mac) or start.bat (Windows)

**Docker**
- docker-compose up -d
- Access at http://localhost

**Production**
- Deploy with Docker/Kubernetes
- Use environment variables for secrets
- Setup SSL/TLS certificates
- Configure reverse proxy (Nginx/Apache)
- Database backups

## Performance Optimizations

- Database indexing on frequently queried fields
- Pagination for large datasets
- Response caching
- Frontend code splitting
- Lazy loading of components
- Vectorized ML predictions
- Batch log processing

## Security Features

- JWT-based authentication
- Password hashing with bcrypt
- CORS configuration
- SQL injection prevention (SQLAlchemy)
- XSS protection (React escaping)
- Database transaction integrity
- Role-based access control (admin flag)

## Monitoring & Logging

- FastAPI automatic docs (/docs)
- Error tracking in responses
- Database query logging
- Terminal output logging
- Frontend console error tracking
