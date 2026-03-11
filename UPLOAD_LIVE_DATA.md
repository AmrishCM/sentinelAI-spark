# 📡 Upload Live Network Data to SentinelAI

This guide shows you how to send real network logs to SentinelAI for real-time threat detection.

## Quick Start

### Option 1: Use the Python Script (Easiest)

```bash
python upload_live_data.py
```

Then select an option from the menu to upload different types of network logs.

### Option 2: Send Data via API (PowerShell)

#### Single Log Upload

```powershell
$body = @{
    source_ip = "192.168.1.100"
    destination_ip = "10.0.0.1"
    source_port = 54321
    destination_port = 80
    protocol = "TCP"
    packet_size = 512
    connection_duration = 10.5
    login_attempts = 0
    bytes_forward = 5000
    bytes_backward = 3000
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/api/upload-log" `
  -Method POST `
  -Body $body `
  -ContentType "application/json"
```

#### Batch Upload (Multiple Logs)

```powershell
$logs = @(
    @{
        source_ip = "192.168.1.100"
        destination_ip = "10.0.0.1"
        source_port = 54321
        destination_port = 80
        protocol = "TCP"
        packet_size = 512
        connection_duration = 10.5
        login_attempts = 0
        bytes_forward = 5000
        bytes_backward = 3000
    },
    @{
        source_ip = "10.20.0.50"
        destination_ip = "192.168.1.1"
        source_port = 12345
        destination_port = 22
        protocol = "TCP"
        packet_size = 256
        connection_duration = 100.2
        login_attempts = 150  # High login attempts = brute force
        bytes_forward = 2000
        bytes_backward = 1000
    }
)

$body = @{ logs = $logs } | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/api/upload-logs" `
  -Method POST `
  -Body $body `
  -ContentType "application/json"
```

## Data Fields Explained

| Field | Description | Example |
|-------|-------------|---------|
| `source_ip` | Source IP address | "192.168.1.100" |
| `destination_ip` | Destination IP address | "10.0.0.1" |
| `source_port` | Source port | 54321 |
| `destination_port` | Destination port | 80 |
| `protocol` | Protocol (TCP/UDP) | "TCP" |
| `packet_size` | Size of packets in bytes | 512 |
| `connection_duration` | Duration in seconds | 10.5 |
| `login_attempts` | Number of login attempts | 0 |
| `bytes_forward` | Bytes sent forward | 5000 |
| `bytes_backward` | Bytes received backward | 3000 |

## What Gets Detected as Threats

### 🔴 Brute Force Attack
- **Indicator**: High login attempts (>50)
- **Example**: 150 login attempts
- **Risk**: High - someone trying to crack passwords

### 🔴 Data Exfiltration
- **Indicator**: Large data transfer (>100KB) with long connection
- **Example**: 500GB transferred over 500 seconds
- **Risk**: Critical - potential data theft

### 🔴 DDoS Attack
- **Indicator**: Very small packets (<100 bytes) with short duration
- **Example**: 32-byte packets lasting <1 second
- **Risk**: Critical - denial of service attack

### 🟢 Normal Traffic
- **Indicator**: Moderate packet sizes, reasonable duration, no login attempts
- **Example**: Web browsing, API calls, file downloads
- **Risk**: Low

## Real-World Integration

### From Network Capture (tcpdump)

```bash
# Capture network traffic
tcpdump -i eth0 -w capture.pcap

# Convert to JSON and upload (requires custom script)
python3 <<EOF
import dpkt
import json
import requests

with open('capture.pcap', 'rb') as f:
    pcap = dpkt.pcap.Reader(f)
    for ts, buf in pcap:
        eth = dpkt.ethernet.Ethernet(buf)
        # Extract relevant data and upload
        # ...
EOF
```

### From IDS/IPS System (Suricata)

```bash
# Export Suricata alerts as JSON and upload
curl -X POST http://localhost:8000/api/upload-logs \
  -H "Content-Type: application/json" \
  -d @suricata_alerts.json
```

### From Cloud Log Service (AWS CloudTrail, etc.)

```python
import boto3
import requests

# Get logs from AWS
cloudtrail = boto3.client('cloudtrail')
events = cloudtrail.lookup_events()

# Convert and upload to SentinelAI
for event in events['Events']:
    log_data = {
        "source_ip": event['SourceIPAddress'],
        "destination_ip": "10.0.0.1",  # Your network
        "source_port": 443,
        "destination_port": 443,
        "protocol": "TCP",
        "packet_size": 1024,
        "connection_duration": 5.0,
        "login_attempts": 0,
        "bytes_forward": 10000,
        "bytes_backward": 5000
    }
    
    requests.post('http://localhost:8000/api/upload-log', json=log_data)
```

## View Results

After uploading logs, you can:

1. **Dashboard** - See threat statistics at http://localhost:3000
2. **Threats Page** - View detailed threat information
3. **Logs Page** - See all uploaded logs
4. **Alerts Page** - Check triggered security alerts

## API Endpoints

- `POST /api/upload-log` - Upload single log
- `POST /api/upload-logs` - Upload batch of logs
- `GET /api/logs` - Get all uploaded logs
- `GET /api/threats` - Get detected threats
- `GET /api/alerts` - Get security alerts
- `GET /api/dashboard` - Get dashboard statistics

## Need Help?

- Check that Docker containers are running: `docker ps`
- Verify API is reachable: `curl http://localhost:8000/health`
- Check backend logs: `docker logs sentinelaim-backend`
- Review the main README.md for more information
