# SentinelAI - Full-Stack AI Cybersecurity Monitoring System

A production-ready cybersecurity monitoring system using machine learning for threat detection and classification. Built with FastAPI (backend), React (frontend), and scikit-learn (ML models).

## Features

- **Real-time Threat Detection**: ML-powered anomaly detection using Isolation Forest
- **Attack Classification**: Random Forest classifier for 5 attack types
- **Modern Dashboard**: Interactive charts, real-time alerts, and statistics
- **User Authentication**: Secure JWT-based authentication
- **Network Log Processing**: Feature extraction and batch log analysis
- **Database Integration**: PostgreSQL for persistent storage
- **RESTful API**: Comprehensive API for all operations
- **Responsive UI**: TailwindCSS-based modern interface

## System Architecture

```
SentinelAI/
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── models/         # SQLAlchemy models & Pydantic schemas
│   │   ├── routes/         # API endpoints
│   │   ├── services/       # Business logic
│   │   ├── ml/             # ML models
│   │   └── utils/          # Utilities
│   ├── requirements.txt    # Python dependencies
│   └── main.py             # FastAPI entry point
├── frontend/               # React application
│   ├── src/
│   │   ├── pages/         # Page components
│   │   ├── components/    # Reusable components
│   │   ├── services/      # API services
│   │   └── App.jsx        # Main app
│   └── package.json       # Node dependencies
├── ml_models/             # ML training
│   └── train_models.py    # Model training script
├── data/                  # Datasets
└── docs/                  # Documentation
```

## Tech Stack

### Backend
- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Auth**: JWT with python-jose
- **ML**: scikit-learn
- **Server**: Uvicorn

### Frontend
- **Framework**: React 18
- **Build**: Vite
- **Styling**: TailwindCSS
- **Routing**: React Router
- **HTTP**: Axios
- **Charts**: Recharts
- **Icons**: Lucide React

### Machine Learning
- **Anomaly Detection**: Isolation Forest
- **Classification**: Random Forest
- **Feature Scaling**: StandardScaler
- **Datasets**: CICIDS2017, NSL-KDD

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+
- PostgreSQL 12+
- pip and npm

### Backend Setup

1. **Create virtual environment**:
```bash
cd backend
python -m venv venv
# On Windows
venv\Scripts\activate
# On Linux/Mac
source venv/bin/activate
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Setup PostgreSQL Database**:
```sql
-- Create database
CREATE DATABASE sentinelaim;

-- Create user
CREATE USER sentineladmin WITH PASSWORD 'sentinelpass123';

-- Grant privileges
ALTER ROLE sentineladmin SET client_encoding TO 'utf8';
ALTER ROLE sentineladmin SET default_transaction_isolation TO 'read committed';
ALTER ROLE sentineladmin SET default_transaction_deferrable TO on;
GRANT ALL PRIVILEGES ON DATABASE sentinelaim TO sentineladmin;
```

4. **Create models directory**:
```bash
mkdir models
```

5. **Train ML models** (optional - uses synthetic data by default):
```bash
cd ..
python ml_models/train_models.py
# Or with your dataset:
python ml_models/train_models.py path/to/dataset.csv cicids2017
```

6. **Run backend server**:
```bash
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: `http://localhost:8000`
API docs: `http://localhost:8000/docs`

### Frontend Setup

1. **Install dependencies**:
```bash
cd frontend
npm install
```

2. **Create environment file** `.env.local`:
```
VITE_API_URL=http://localhost:8000
```

3. **Run development server**:
```bash
npm run dev
```

Frontend will be available at: `http://localhost:3000`

### Database Initialization

Tables are automatically created on first backend startup. If you want to manually initialize:

```python
from app.models.database import init_db
init_db()
```

## API Endpoints

### Authentication
- `POST /api/register` - Register new user
- `POST /api/login` - Login and get token
- `GET /api/me` - Get current user

### Logs
- `POST /api/upload-logs` - Batch upload logs
- `POST /api/upload-log` - Single log upload
- `GET /api/logs` - Get logs with pagination
- `GET /api/logs/{id}` - Get specific log

### Threats
- `GET /api/threats` - Get detected threats
- `GET /api/threats/{id}` - Get threat details
- `POST /api/threats/{id}/resolve` - Mark threat as resolved
- `GET /api/alerts` - Get alerts
- `POST /api/alerts/{id}/acknowledge` - Acknowledge alert

### Analytics
- `GET /api/dashboard` - Dashboard statistics
- `GET /api/analytics/trends` - Threat trends
- `GET /api/analytics/distribution` - Attack distribution

## Usage

### 1. Login
Navigate to `http://localhost:3000` and login with:
- Username: `admin`
- Password: `admin123`

Or register a new account.

### 2. Upload Network Logs
Go to **Logs** page and upload a CSV file with columns:
```
source_ip,destination_ip,source_port,destination_port,protocol,packet_size,connection_duration,login_attempts,bytes_forward,bytes_backward
192.168.1.10,10.0.0.5,54321,80,TCP,1024,15.5,0,5000,3000
...
```

### 3. View Dashboard
The dashboard automatically displays:
- Total threats detected
- Critical threat count
- Attack distribution
- Threat timeline
- Latest alerts
- Suspicious IPs

### 4. Manage Threats
- View all detected threats with severity levels
- Resolve threats to mark them as handled
- Acknowledge alerts

## ML Models

### Isolation Forest
**Purpose**: Anomaly detection
- **Contamination**: 10% (expected anomalies)
- **Features Used**: 18 network traffic features
- **Output**: Anomaly score (0.0 - 1.0)

**Features**:
- Destination port
- Protocol type
- Packet size
- Bytes forward/backward
- Connection duration
- Login attempts
- IP address features

### Random Forest Classifier
**Purpose**: Attack classification
- **Classes**: 
  - 0: Normal traffic
  - 1: DDoS attack
  - 2: Brute force
  - 3: Phishing
  - 4: Malware
- **Trees**: 100
- **Max Depth**: 10
- **Feature Importance**: Tracks important features for detection

## Threat Detection Flow

1. **Log Ingestion**: Network logs uploaded via API
2. **Feature Extraction**: Extract 18 features from raw logs
3. **Preprocessing**: Scale features using StandardScaler
4. **Anomaly Detection**: Isolation Forest generates anomaly score
5. **Attack Classification**: Random Forest classifies attack type
6. **Threat Scoring**: Combined score = (anomaly + confidence) / 2
7. **Severity Assessment**:
   - Critical: score >= 0.8
   - High: score >= 0.6
   - Medium: score >= 0.4
   - Low: score < 0.4
8. **Alert Generation**: Threats above 0.5 threshold generate alerts
9. **Dashboard Display**: Real-time visualization and notifications

## Configuration

### Backend (.env)
```
DATABASE_URL=postgresql://sentineladmin:sentinelpass123@localhost:5432/sentinelaim
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Frontend (vite.config.js)
```javascript
proxy: {
  '/api': {
    target: 'http://localhost:8000',
    changeOrigin: true
  }
}
```

## Dataset Formats

### CICIDS2017
Download from: https://www.unb.ca/cic/datasets/ids-2017.html

CSV format with columns:
- Flow ID
- Source IP
- Source Port
- Destination IP
- Destination Port
- Protocol
- Timestamp
- ... (flow statistics)
- Label (BENIGN, DDoS, Brute Force, Phishing, Malware)

### NSL-KDD
Download from: https://www.unb.ca/cic/datasets/nsl-kdd.html

Format: Numeric features + label (normal, dos, probe, r2l, u2r)

## Production Deployment

### Using Docker

**Dockerfile** (Backend):
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Dockerfile** (Frontend):
```dockerfile
FROM node:18 as build
WORKDIR /app
COPY package*.json .
RUN npm install
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

**docker-compose.yml**:
```yaml
version: '3.8'

services:
  postgres:
    image: postgres:13
    environment:
      POSTGRES_DB: sentinelaim
      POSTGRES_USER: sentineladmin
      POSTGRES_PASSWORD: sentinelpass123
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  backend:
    build: ./backend
    environment:
      DATABASE_URL: postgresql://sentineladmin:sentinelpass123@postgres:5432/sentinelaim
    ports:
      - "8000:8000"
    depends_on:
      - postgres

  frontend:
    build: ./frontend
    ports:
      - "80:80"
    depends_on:
      - backend

volumes:
  postgres_data:
```

Deploy with:
```bash
docker-compose up -d
```

### Auto Live Data Feeder (Feed Test Data Automatically!)

Once Docker is running, start feeding continuous network logs for testing:

**Windows:**
```bash
start_live_feeder.bat
```

**Linux/Mac:**
```bash
python auto_feed_live_data.py 1
```

This will:
- ✅ Generate realistic network traffic
- ✅ Automatically upload logs every 10 seconds
- ✅ Include random attacks (30% brute force, DDoS, data theft)
- ✅ Watch threats appear in real-time on dashboard!

Visit http://localhost:3000 to see live threat detection in action.

See `AUTO_FEEDER_GUIDE.md` for detailed options and configurations.

### Using systemd (Linux)

Create `/etc/systemd/system/sentinelaim-backend.service`:
```ini
[Unit]
Description=SentinelAI Backend
After=network.target

[Service]
User=sentinelaim
WorkingDirectory=/opt/sentinelaim/backend
ExecStart=/opt/sentinelaim/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable sentinelaim-backend
sudo systemctl start sentinelaim-backend
```

## Performance Optimization

1. **Database Indexing**:
   - Index on `Threat.created_at`
   - Index on `Threat.severity`
   - Index on `Alert.source_ip`

2. **Caching**:
   - Cache dashboard stats (30s)
   - Cache threat timeline (1 min)
   - Cache attack distribution (1 min)

3. **Batch Processing**:
   - Process logs in batches
   - Use vectorized operations in ML models
   - Limit API response sizes

4. **Frontend Optimization**:
   - Code splitting with React Router
   - Lazy loading of pages
   - Memoization of expensive computations
   - Chart data optimization

## Troubleshooting

### Database Connection Error
```bash
# Check PostgreSQL is running
sudo systemctl status postgresql

# Verify credentials
psql -U sentineladmin -d sentinelaim -h localhost
```

### Port Already in Use
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Kill process on port 3000
lsof -ti:3000 | xargs kill -9
```

### ML Models Not Loading
```bash
# Retrain models
python ml_models/train_models.py

# Check models directory
ls -la backend/models/
```

### Frontend Not Connecting to Backend
Check `vite.config.js` proxy configuration and ensure backend is running on port 8000.

## Testing

### Manual Testing
1. Login with demo credentials
2. Upload sample logs (see sample_logs.csv)
3. Check dashboard for detected threats
4. Test alert acknowledgment
5. Test threat resolution

### API Testing with curl
```bash
# Login
curl -X POST http://localhost:8000/api/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'

# Get dashboard
curl http://localhost:8000/api/dashboard \
  -H "Authorization: Bearer YOUR_TOKEN"

# Upload log
curl -X POST http://localhost:8000/api/upload-log \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{...log data...}'
```

## License

MIT License

## Support

For issues and questions, please check:
- API Documentation: http://localhost:8000/docs
- Database Logs: Check PostgreSQL logs
- Backend Logs: Check terminal output
- Frontend Console: Browser Developer Tools

## Future Enhancements

- WebSocket for real-time alerts
- Advanced filtering and search
- Custom alert rules
- Model retraining pipeline
- Multi-user RBAC
- Email/SMS notifications
- Historical trend analysis
- Threat intelligence integration
- Automated incident response
- Container security monitoring
