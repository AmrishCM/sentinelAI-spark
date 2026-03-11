# SentinelAI API Reference & Examples

Complete API documentation with curl examples.

## Base URL
- Development: `http://localhost:8000`
- Production: `http://your-domain.com`

## Authentication

All requests require a valid JWT token in the Authorization header:
```
Authorization: Bearer <your_token>
```

### 1. User Registration

**Endpoint**: `POST /api/register`

Register a new user account.

**Request**:
```bash
curl -X POST http://localhost:8000/api/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "secure_password123"
  }'
```

**Response** (201):
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "is_admin": false,
  "is_active": true,
  "created_at": "2024-01-15T10:30:00"
}
```

### 2. User Login

**Endpoint**: `POST /api/login`

Authenticate and receive access token.

**Request**:
```bash
curl -X POST http://localhost:8000/api/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

**Response** (200):
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com",
    "is_admin": true,
    "is_active": true,
    "created_at": "2024-01-01T00:00:00"
  }
}
```

### 3. Get Current User

**Endpoint**: `GET /api/me`

Get authenticated user details.

**Request**:
```bash
curl -X GET http://localhost:8000/api/me \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Response** (200):
```json
{
  "id": 1,
  "username": "admin",
  "email": "admin@example.com",
  "is_admin": true,
  "is_active": true,
  "created_at": "2024-01-01T00:00:00"
}
```

---

## Network Logs

### 4. Upload Single Log

**Endpoint**: `POST /api/upload-log`

Submit a single network log for threat detection.

**Request**:
```bash
curl -X POST http://localhost:8000/api/upload-log \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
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
  }'
```

**Response** (200):
```json
{
  "id": 1,
  "source_ip": "192.168.1.100",
  "destination_ip": "10.0.0.1",
  "source_port": 54321,
  "destination_port": 80,
  "protocol": "TCP",
  "packet_size": 512,
  "connection_duration": 10.5,
  "login_attempts": 0,
  "bytes_forward": 5000,
  "bytes_backward": 3000,
  "created_at": "2024-01-15T10:35:00",
  "threat_detected": false
}
```

### 5. Batch Upload Logs

**Endpoint**: `POST /api/upload-logs`

Upload multiple logs at once.

**Request**:
```bash
curl -X POST http://localhost:8000/api/upload-logs \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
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
      },
      {
        "source_ip": "203.0.113.45",
        "destination_ip": "192.168.1.10",
        "source_port": 45000,
        "destination_port": 3306,
        "protocol": "TCP",
        "packet_size": 2048,
        "connection_duration": 500.0,
        "login_attempts": 50,
        "bytes_forward": 50000,
        "bytes_backward": 40000
      }
    ]
  }'
```

**Response** (200):
```json
{
  "processed": 2,
  "threats_detected": 1,
  "alerts_generated": 1
}
```

### 6. Get Logs

**Endpoint**: `GET /api/logs?skip=0&limit=10`

Retrieve network logs with pagination.

**Request**:
```bash
curl -X GET "http://localhost:8000/api/logs?skip=0&limit=10" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response** (200):
```json
[
  {
    "id": 1,
    "source_ip": "192.168.1.100",
    "destination_ip": "10.0.0.1",
    "source_port": 54321,
    "destination_port": 80,
    "protocol": "TCP",
    "packet_size": 512,
    "connection_duration": 10.5,
    "login_attempts": 0,
    "bytes_forward": 5000,
    "bytes_backward": 3000,
    "created_at": "2024-01-15T10:35:00",
    "threat_detected": false
  }
]
```

### 7. Get Specific Log

**Endpoint**: `GET /api/logs/{log_id}`

Get details of a specific log.

**Request**:
```bash
curl -X GET http://localhost:8000/api/logs/1 \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response** (200): Same as single log

---

## Threats & Alerts

### 8. Get All Threats

**Endpoint**: `GET /api/threats?skip=0&limit=100`

Retrieve detected threats with pagination.

**Request**:
```bash
curl -X GET "http://localhost:8000/api/threats?skip=0&limit=100" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response** (200):
```json
[
  {
    "id": 1,
    "log_id": 2,
    "source_ip": "203.0.113.45",
    "destination_ip": "192.168.1.10",
    "attack_type": "ddos",
    "threat_score": 0.85,
    "severity": "critical",
    "anomaly_score": 0.92,
    "confidence": 0.78,
    "description": "Detected ddos attack with score 0.85",
    "created_at": "2024-01-15T10:40:00",
    "is_resolved": false
  }
]
```

### 9. Get Specific Threat

**Endpoint**: `GET /api/threats/{threat_id}`

Get detailed threat information.

**Request**:
```bash
curl -X GET http://localhost:8000/api/threats/1 \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response** (200): Same as threat object above

### 10. Resolve Threat

**Endpoint**: `POST /api/threats/{threat_id}/resolve`

Mark a threat as resolved.

**Request**:
```bash
curl -X POST http://localhost:8000/api/threats/1/resolve \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response** (200):
```json
{
  "id": 1,
  "is_resolved": true,
  ...
}
```

### 11. Get All Alerts

**Endpoint**: `GET /api/alerts?skip=0&limit=100`

Retrieve security alerts.

**Request**:
```bash
curl -X GET "http://localhost:8000/api/alerts?skip=0&limit=100" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response** (200):
```json
[
  {
    "id": 1,
    "threat_id": 1,
    "source_ip": "203.0.113.45",
    "destination_ip": "192.168.1.10",
    "attack_type": "ddos",
    "severity": "critical",
    "threat_score": 0.85,
    "message": "Security Alert: DDoS attack detected from 203.0.113.45",
    "is_acknowledged": false,
    "created_at": "2024-01-15T10:40:00",
    "acknowledged_at": null
  }
]
```

### 12. Acknowledge Alert

**Endpoint**: `POST /api/alerts/{alert_id}/acknowledge`

Mark an alert as acknowledged.

**Request**:
```bash
curl -X POST http://localhost:8000/api/alerts/1/acknowledge \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response** (200):
```json
{
  "id": 1,
  "is_acknowledged": true,
  "acknowledged_at": "2024-01-15T10:45:00",
  ...
}
```

---

## Analytics & Dashboard

### 13. Get Dashboard Statistics

**Endpoint**: `GET /api/dashboard`

Get comprehensive dashboard statistics.

**Request**:
```bash
curl -X GET http://localhost:8000/api/dashboard \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response** (200):
```json
{
  "total_threats_detected": 5,
  "critical_threats_count": 2,
  "top_attack_type": "ddos",
  "attack_distribution": [
    {
      "attack_type": "ddos",
      "count": 3,
      "percentage": 60.0
    },
    {
      "attack_type": "brute_force",
      "count": 2,
      "percentage": 40.0
    }
  ],
  "threat_timeline": [
    {
      "timestamp": "2024-01-15 10:00",
      "count": 1
    },
    {
      "timestamp": "2024-01-15 11:00",
      "count": 4
    }
  ],
  "latest_alerts": [
    {
      "id": 1,
      "source_ip": "203.0.113.45",
      "attack_type": "ddos",
      "severity": "critical",
      "threat_score": 0.85,
      "is_acknowledged": false,
      "created_at": "2024-01-15T11:00:00"
    }
  ],
  "suspicious_ips": [
    "203.0.113.45",
    "198.51.100.30",
    "10.20.0.50"
  ]
}
```

### 14. Get Threat Trends

**Endpoint**: `GET /api/analytics/trends?hours=24`

Get threat timeline data.

**Request**:
```bash
curl -X GET "http://localhost:8000/api/analytics/trends?hours=24" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response** (200):
```json
{
  "trends": [
    {
      "timestamp": "2024-01-15 00:00",
      "count": 0
    },
    {
      "timestamp": "2024-01-15 01:00",
      "count": 1
    },
    {
      "timestamp": "2024-01-15 02:00",
      "count": 0
    },
    {
      "timestamp": "2024-01-15 10:00",
      "count": 4
    }
  ]
}
```

### 15. Get Attack Distribution

**Endpoint**: `GET /api/analytics/distribution`

Get attack type distribution.

**Request**:
```bash
curl -X GET http://localhost:8000/api/analytics/distribution \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response** (200):
```json
{
  "distribution": [
    {
      "attack_type": "normal",
      "count": 95,
      "percentage": 95.0
    },
    {
      "attack_type": "ddos",
      "count": 3,
      "percentage": 3.0
    },
    {
      "attack_type": "brute_force",
      "count": 2,
      "percentage": 2.0
    }
  ]
}
```

---

## Health Endpoints

### 16. Health Check

**Endpoint**: `GET /health`

Simple health check.

**Request**:
```bash
curl http://localhost:8000/health
```

**Response** (200):
```json
{
  "status": "healthy",
  "service": "SentinelAI"
}
```

### 17. API Info

**Endpoint**: `GET /`

Get API information.

**Request**:
```bash
curl http://localhost:8000/
```

**Response** (200):
```json
{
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
```

---

## Error Responses

All error responses follow this format:

**4xx Client Errors**:
```json
{
  "detail": "Error description"
}
```

**Common Status Codes**:
- 200 OK - Successful request
- 201 Created - Resource created
- 400 Bad Request - Invalid request data
- 401 Unauthorized - Missing or invalid token
- 403 Forbidden - Insufficient permissions
- 404 Not Found - Resource not found
- 500 Internal Server Error - Server error

## Rate Limiting

- Dashboard requests: Max 10 per second
- Log uploads: Max 100 per minute
- Alert queries: Unlimited

## Pagination

Use `skip` and `limit` query parameters:
- `skip`: Number of records to skip (default: 0)
- `limit`: Number of records to return (default: 100, max: 1000)

Example:
```
GET /api/threats?skip=20&limit=10
```

## Data Types

**Threat Score**: Float 0.0 to 1.0
- 0.8 - 1.0: Critical
- 0.6 - 0.8: High
- 0.4 - 0.6: Medium
- 0.0 - 0.4: Low

**Attack Types**: normal, ddos, brute_force, phishing, malware

**Severity**: critical, high, medium, low

**Protocols**: TCP, UDP, ICMP, OTHER
