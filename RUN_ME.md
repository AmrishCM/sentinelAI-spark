# 🚀 Run SentinelAI - Beginner's Guide

**Don't worry if you're not technical - just follow these simple steps!**

---

## ⚡ The Easiest Way: Using Docker (Recommended)

### What You Need
- **Docker Desktop** installed on your computer
- That's it! Everything else is included.

### Don't have Docker? 
📥 [Download Docker Desktop here](https://www.docker.com/products/docker-desktop) (5 minute install)

---

## Step 1: Open Command Prompt or PowerShell

**Windows 10/11:**
- Press `Windows Key + R`
- Type: `cmd` or `powershell`
- Press Enter

You should see a black window with a blinking cursor.

---

## Step 2: Go to the Project Folder

Copy and paste this into your command window:

```
cd C:\Users\Asus\jaya\SentinelAI
```

Press Enter.

---

## Step 3: Start the Application

**IMPORTANT: Make sure Docker Desktop is running first!** 
- Look for the Docker whale icon in your system tray (bottom right)
- If you don't see it, open Docker Desktop first

Then copy and paste this:

```
docker-compose up
```

Press Enter and wait 30-60 seconds...

**You should see colorful text appearing.** This is normal! It's starting:
- PostgreSQL database
- Backend server
- Frontend website

---

## Step 4: Open Your Browser

Wait for the messages to stop scrolling, then:

1. Open your web browser (Chrome, Edge, Firefox, etc.)
2. Go to: **http://localhost:3000**
3. You should see the SentinelAI login page!

---

## Step 5: Log In

Use these test credentials:

```
Username: admin
Password: admin123
```

Click "Login" or "Sign In"

---

## Step 6: Explore!

Now you can:
- ✅ View the Dashboard (real-time stats)
- ✅ Check Threats page (detected security issues)
- ✅ View Alerts (security notifications)
- ✅ Upload Logs (CSV file with network data)
- ✅ See API documentation (http://localhost:8000/docs)

---

## How to Stop the Application

When you're done:

1. Go back to your command window
2. Press: `Ctrl + C`
3. Wait a few seconds for everything to shut down
4. Close the command window

---

## ❌ Something Went Wrong? Try This

### "Docker is not installed"
→ Download Docker Desktop: https://www.docker.com/products/docker-desktop

### "Docker Desktop is not running"
→ Open Docker Desktop from your Start Menu or Applications folder

### "Port 3000 is already in use"
→ You have another app running on that port. Close other apps or use:
```
docker-compose down
docker-compose up
```

### "Cannot connect to localhost:3000"
→ Wait 30-60 seconds, then refresh your browser (F5 or Ctrl+R)

### "Command not found: docker-compose"
→ Make sure you're in the right folder:
```
C:\Users\Asus\jaya\SentinelAI> docker-compose up
```

### Still having issues?
→ See the **TROUBLESHOOTING.md** file in this folder

---

## 🎯 What to Expect

| Step | What You'll See | Time |
|------|----------------|------|
| Running docker-compose up | Lots of colored text | 30-60 sec |
| Browser loads localhost:3000 | Login page appears | 1-2 sec |
| Login with admin/admin123 | Dashboard with charts | Instant |
| Everything running | Real-time stats updating | Ongoing |

---

## 📊 Sample Data to Test With

There's a sample CSV file with test network logs:

**Location:** `data/sample_logs.csv`

**How to upload:**
1. Click "Logs" in the menu
2. Click "Upload CSV"
3. Choose the file from `data/sample_logs.csv`
4. Wait for processing
5. See threats detected automatically!

---

## 🔑 Demo Accounts

| Username | Password | Role |
|----------|----------|------|
| admin | admin123 | Administrator |

---

## 📚 Learn More

- **API Documentation:** http://localhost:8000/docs (click Authorize, use admin/admin123)
- **Full Guide:** See `README.md` in this folder
- **Architecture:** See `PROJECT_STRUCTURE.md` in this folder

---

## ✨ Features You Can Try

✅ **Dashboard**
- Real-time threat statistics
- Attack distribution pie chart
- Threat timeline graph
- Latest security alerts
- Suspicious IP addresses

✅ **Threats**
- View all detected threats
- Severity levels (Critical, High, Medium, Low)
- Resolve threats
- See attack type and confidence

✅ **Alerts**
- Real-time security alerts
- Acknowledge important alerts
- See timestamps and details

✅ **Logs**
- Upload network log files (CSV)
- View processed logs
- Automatic threat detection

✅ **API**
- Test all 17 API endpoints
- See live request/response examples
- Interactive documentation

---

## � Uploading Live Network Data

The system is designed to process real network logs in real-time!
### ⚡ Method 0: Automatic Live Data Feeder (RECOMMENDED!)

This script **automatically generates and uploads realistic network traffic continuously**! Perfect for:
- ✅ Testing the system
- ✅ Demonstrating threat detection
- ✅ Watching threats appear in real-time
- ✅ Generating dashboard data

**Start it (keep `docker-compose up` running in another window):**

```powershell
python auto_feed_live_data.py
```

**It will ask you to choose:**
1. **Default** - Normal traffic + 30% attacks, every 10 seconds
2. **Custom** - You choose settings
3. **High volume** - Heavy traffic simulation
4. **Continuous attacks** - Constant attack scenario (80% attacks)

**What you'll see:**
```
🤖 SentinelAI - Live Data Feeder Started
📡 Uploading to: http://localhost:8000
⏱️  Interval: 10 seconds
🎲 Attack ratio: 30%
📦 Batch size: 3 logs per upload
────────────────────────────────────────────────────────────────────────────────
[14:32:15] 📊 Logs: 15 | Threats: 4 | Critical: 1 | Top: brute_force | Uptime: 125s
```

**Stop it anytime:** Press `Ctrl+C`

Then check your dashboard at **http://localhost:3000** to see threats appearing in real-time! 🎬

---
### Method 1: Upload Single Log Entry

You can send network log data to the API:

```bash
curl -X POST "http://localhost:8000/api/upload-log" \
  -H "Content-Type: application/json" \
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

### Method 2: Upload Batch of Logs

Send multiple logs at once:

```bash
curl -X POST "http://localhost:8000/api/upload-logs" \
  -H "Content-Type: application/json" \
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
        "source_ip": "10.20.0.50",
        "destination_ip": "192.168.1.1",
        "source_port": 12345,
        "destination_port": 22,
        "protocol": "TCP",
        "packet_size": 256,
        "connection_duration": 100.2,
        "login_attempts": 150,
        "bytes_forward": 2000,
        "bytes_backward": 1000
      }
    ]
  }'
```

### Method 3: Using Python (Easy Integration)

```python
import requests
import json

# Single log
log_data = {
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

response = requests.post(
    "http://localhost:8000/api/upload-log",
    json=log_data
)

print(response.json())
```

### What Gets Detected

The system automatically analyzes each log for:
- ✅ **Brute Force Attacks** - High login attempts (>50)
- ✅ **Data Exfiltration** - Large data transfers (>100KB)
- ✅ **DDoS Attacks** - Very small packets with short duration
- ✅ **Port Scanning** - Multiple connection attempts
- ✅ **Suspicious Access** - Access on sensitive ports (SSH port 22, databases, etc.)

---
## ❓ Frequently Asked Questions

### General Questions

**Q: What is SentinelAI?**
A: It's a real-time AI-powered network threat detection system that analyzes network logs and identifies cyber attacks (brute force, DDoS, data theft, etc.) automatically.

**Q: Do I need to be technical to use it?**
A: No! Just follow the steps above. The dashboard is designed to be simple and intuitive.

**Q: What does it do with my network data?**
A: It analyzes logs to detect suspicious patterns. It doesn't store or transmit data outside your computer - everything runs locally.

**Q: Can I use it with my existing network tools?**
A: Yes! You can send logs from Zeek, Suricata, tcpdump, AWS CloudTrail, or any system that exports JSON data.

**Q: Is it free?**
A: Yes, SentinelAI is open source and free to use.

---

### Setup & Installation

**Q: Do I really need Docker?**
A: It's the easiest way. Docker handles all the complexity for you - you just run one command. Without it, you'd need to install Python, Node.js, PostgreSQL, and configure everything manually.

**Q: What if Docker is slow on my computer?**
A: It needs about 4GB of RAM. If your computer is slow:
- Close other applications
- Wait longer (first startup takes 2-3 minutes)
- Check Docker Desktop settings to increase memory/CPU allocation

**Q: Can I run this on a Mac or Linux?**
A: Yes! The steps are the same. Just run `docker-compose up` in your terminal.

**Q: I see "connection refused" - what does that mean?**
A: It means Docker isn't running or it's still starting up. 
- Check the Docker whale icon in your taskbar
- Wait 60+ seconds
- Restart Docker Desktop

**Q: How long does it take to start?**
A: First time: 2-3 minutes (downloading images)
- Subsequent times: 30-60 seconds

---

### Dashboard & User Interface

**Q: How do I access the dashboard?**
A: Open your web browser and go to: **http://localhost:3000**

**Q: What does the dashboard show?**
A: 
- Total threats detected
- Types of attacks (brute force, DDoS, data theft)
- Timeline of attacks over time
- List of suspicious IP addresses
- Detailed alerts with severity levels

**Q: What's the login username and password?**
A: Username: **admin**
Password: **admin123**

**Q: Can I change the admin password?**
A: Not yet through the UI, but you can modify it by accessing the database. This feature will be added soon.

**Q: What are the different severity levels?**
A:
- 🟢 **Low**: Minor suspicious activity
- 🟡 **Medium**: Potential threat requiring attention
- 🔴 **High**: Serious attack detected
- 🔴🔴 **Critical**: Major attack (data theft, DDoS, etc.)

---

### Uploading Network Data

**Q: How do I upload network logs?**
A: Three ways:
1. **Python script** (easiest): `python upload_live_data.py`
2. **PowerShell**: Use curl or Invoke-WebRequest to send JSON
3. **API directly**: Post data to `http://localhost:8000/api/upload-log`

**Q: What format does the data need to be in?**
A: JSON format with these fields:
```json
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
```

**Q: Can I upload multiple logs at once?**
A: Yes! Use the `/api/upload-logs` endpoint with a list of logs.

**Q: Where does the data come from?**
A: You provide it from:
- Network monitoring tools (Zeek, Suricata)
- Packet capture files (tcpdump, Wireshark)
- Cloud logs (AWS CloudTrail, Azure Monitor)
- Firewall logs (converted to JSON)
- Network sensors
- Your own scripts

---

### Threat Detection

**Q: How does threat detection work?**
A: The system uses smart pattern matching to identify:
- **Brute Force**: Detects >50 login attempts in one connection
- **Data Exfiltration**: Detects large data transfers (>100KB) lasting >100 seconds
- **DDoS**: Detects very small packets (<100 bytes) with short duration
- **Suspicious Activity**: Identifies unusual patterns

**Q: Does it use artificial intelligence?**
A: Currently, it uses intelligent rule-based detection (heuristics). In the future, we'll add machine learning models trained on real attack data.

**Q: How accurate is the detection?**
A: It catches obvious attacks very well. Like all security tools, some alerts might be false positives (normal activity flagged as attack) or false negatives (real attacks missed). Always verify with your security team.

**Q: What is "Threat Score"?**
A: A number from 0-1 (0 = not a threat, 1 = definite threat) indicating how confident the system is about the detected attack.

**Q: Can I customize detection rules?**
A: Not yet through the UI. Currently, detection rules are in the backend code. Contact us for custom rules.

---

### API & Integration

**Q: What is an API endpoint?**
A: A URL where you can send/receive data. For example:
- `POST /api/upload-log` - Send one log
- `GET /api/dashboard` - Get threat statistics
- `GET /api/threats` - Get detected threats

**Q: Where is the API documentation?**
A: Visit: **http://localhost:8000/docs**
You'll see all endpoints with examples and can test them directly.

**Q: Can I integrate with my SIEM system?**
A: Yes! Use the REST API endpoints. You can write scripts in Python, PowerShell, or any language that makes HTTP requests.

**Q: Is the API secure?**
A: It uses JWT tokens for authentication. For production use, enable HTTPS and use strong API keys.

---

### Troubleshooting

**Q: The dashboard shows "0 threats" - what's wrong?**
A: You haven't uploaded any data yet. Run:
```
Invoke-WebRequest -Uri "http://localhost:8000/api/load-sample-data" -Method POST
```

**Q: Login fails with "Invalid username or password"**
A: Try restarting the backend:
```
docker-compose restart backend
```
Wait 10 seconds, then try admin / admin123 again.

**Q: The frontend won't load (blank page)**
A: Wait 60+ seconds for everything to start, then refresh the browser (Ctrl+F5).

**Q: I see "CORS error" in the browser console**
A: The backend isn't running. Make sure `docker-compose up` is still running.

**Q: How do I see error messages?**
A: Check the logs:
```
docker logs sentinelaim-backend
docker logs sentinelaim-frontend
docker logs sentinelaim-postgres
```

**Q: How do I reset everything?**
A: Stop and remove all containers:
```
docker-compose down -v
docker-compose up
```

**Q: Can I run it without Docker?**
A: Technically yes, but it's complicated:
- Install Python 3.10
- Install Node.js 18
- Install PostgreSQL 15
- Set up virtual environments
- Install 30+ Python packages
- Configure environment variables
- Start 3 services separately
We don't recommend this.

---

### Performance & Resources

**Q: How much space does it need?**
A: About 3GB (mostly Docker images).

**Q: How much RAM does it use?**
A: About 1-2GB. We recommend 4GB+ available.

**Q: Can I run it on a laptop?**
A: Yes, as long as it has 4GB+ RAM and 5GB+ free disk space.

**Q: Will it slow down my computer?**
A: Only when it's running. Docker isolates everything, so it won't affect other programs. When you run `docker-compose down`, everything stops.

**Q: How many logs can it process?**
A: Thousands per hour. For massive scale (millions per hour), you'd need to deploy it on a server.

---

### Data & Privacy

**Q: Where is my data stored?**
A: In a local PostgreSQL database (in a Docker container). Everything stays on your computer.

**Q: Is my data encrypted?**
A: Network logs are stored in the database as plaintext (same as any SIEM system). Passwords are encrypted with bcrypt.

**Q: Can I export my data?**
A: Yes! You can query the database or use the API to get all logs and threats.

**Q: Can I delete data?**
A: Yes. Run `docker-compose down -v` to delete everything, or use database commands for selective deletion.

**Q: Is this suitable for production?**
A: For small deployments (single office/small organization), yes. For large enterprises, you'd want to deploy on dedicated servers with backups and redundancy.

---

### Getting More Help

**Q: Where's more detailed documentation?**
A: Check these files:
- `README.md` - Project overview
- `TROUBLESHOOTING.md` - Common issues & solutions
- `UPLOAD_LIVE_DATA.md` - Detailed guide on uploading logs
- `SYSTEM_STATUS.md` - Current system status & validation
- `API_REFERENCE.md` - Complete API documentation

**Q: What if my question isn't answered here?**
A: 
1. Check the files above
2. Look at `http://localhost:8000/docs` for API help
3. Check Docker logs: `docker logs sentinelaim-backend`
4. Try restarting: `docker-compose restart`

**Q: Who made this?**
A: SentinelAI is an open-source project. See README.md for credits.

---
## �🛑 When Done: Cleanup

To free up space and resources:

```
docker-compose down
```

This removes all containers but keeps your data.

To remove everything (including data):

```
docker-compose down -v
```

---

## 🆘 Still Need Help?

1. Check `TROUBLESHOOTING.md` in this folder
2. See if Docker is running (whale icon in taskbar)
3. Try waiting 60+ seconds - it takes time to start
4. Try `docker-compose down` then `docker-compose up` again
5. Restart Docker Desktop

---

**That's it! You're now running a professional AI cybersecurity monitoring system.** 🎉

Enjoy exploring SentinelAI!
