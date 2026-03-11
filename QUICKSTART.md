# Quick Start Guide - SentinelAI

Get SentinelAI running in 5 minutes!

## 1. Database Setup (1 min)

Ensure PostgreSQL is running, then create the database:

```bash
psql -U postgres
```

```sql
CREATE DATABASE sentinelaim;
CREATE USER sentineladmin WITH PASSWORD 'sentinelpass123';
ALTER ROLE sentineladmin SET client_encoding TO 'utf8';
ALTER ROLE sentineladmin SET default_transaction_isolation TO 'read committed';
ALTER ROLE sentineladmin SET default_transaction_deferrable TO on;
GRANT ALL PRIVILEGES ON DATABASE sentinelaim TO sentineladmin;
\q
```

## 2. Backend Setup (2 min)

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate
# Or Linux/Mac
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create models directory
mkdir models

# Run server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend running at: http://localhost:8000

## 3. Frontend Setup (2 min)

In a new terminal:

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend running at: http://localhost:3000

## 4. Access Dashboard

1. Go to http://localhost:3000
2. Login with:
   - Username: `admin`
   - Password: `admin123`

Or register a new account.

## 5. Test with Sample Data

### Option A: Upload Sample Logs

1. Go to **Logs** page
2. Create a file `test_logs.csv`:
```csv
source_ip,destination_ip,source_port,destination_port,protocol,packet_size,connection_duration,login_attempts,bytes_forward,bytes_backward
192.168.1.100,10.0.0.1,54321,80,TCP,512,10.5,0,5000,3000
192.168.1.101,10.0.0.2,54322,443,TCP,1024,25.3,5,8000,5000
10.20.0.50,192.168.1.1,12345,22,TCP,256,100.2,15,2000,1000
```

3. Click **Upload CSV**
4. View detected threats on Dashboard

### Option B: Use API

```bash
# Get token
curl -X POST http://localhost:8000/api/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'

# Upload logs (replace TOKEN with actual token)
curl -X POST http://localhost:8000/api/upload-logs \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TOKEN" \
  -d '{
    "logs": [
      {
        "source_ip": "192.168.1.100",
        "destination_ip": "10.0.0.1",
        "source_port": 54321,
        "destination_port": 80,
        "protocol": "TCP",
        "packet_size": 512,
        "connection_duration": 10.5,
        "login_attempts": 0,
        "bytes_forward": 5000,
        "bytes_backward": 3000
      }
    ]
  }'
```

## 6. Train ML Models (Optional)

To train on real datasets:

```bash
# Download dataset (CICIDS2017 or NSL-KDD)
# Extract to data/ folder

# Train models
python ml_models/train_models.py data/cicids2017.csv cicids2017
```

Default: Models are trained on synthetic data automatically.

## Dashboard Features

- **Dashboard**: Real-time threat statistics and charts
- **Threats**: View and manage detected threats
- **Alerts**: Security alerts with acknowledgment
- **Logs**: Upload and view network logs

## Stopping Services

```bash
# Stop backend (Ctrl+C in backend terminal)
# Stop frontend (Ctrl+C in frontend terminal)
```

## Troubleshooting

### Backend fails to start
- Check PostgreSQL is running: `psql -l`
- Verify database exists: `psql -l | grep sentinelaim`
- Check logs in terminal

### Frontend can't connect to backend
- Ensure backend is running on 8000
- Check browser console for errors (F12)
- Verify proxy in `frontend/vite.config.js`

### Database connection refused
- Install PostgreSQL if not installed
- Check PostgreSQL is running
- Verify credentials in backend connection string

### ML models not found
- Models are auto-trained on first use
- Check `backend/models/` directory exists

## What's Next?

1. Upload your real network logs
2. Monitor threats on dashboard
3. Configure alert thresholds (in `threat_service.py`)
4. Train models on real datasets
5. Deploy with Docker

## API Documentation

Full API docs available at: http://localhost:8000/docs

## Need Help?

Check README.md for:
- Detailed setup instructions
- API endpoints reference
- ML model details
- Production deployment
- Troubleshooting guide
