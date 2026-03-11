# 🤖 Auto Live Data Feeder - Quick Start

**Want to see threats appear in real-time on your SentinelAI dashboard?**

The automatic live data feeder generates and uploads realistic network logs continuously!

---

## ⚡ Quick Start (60 seconds)

### Step 1: Open Command Prompt (Keep docker-compose running!)

Make sure you have `docker-compose up` running in one terminal.

### Step 2: Open a NEW command window and run:

```powershell
cd C:\Users\Asus\jaya\SentinelAI
python auto_feed_live_data.py 1
```

### Step 3: Watch the Dashboard

While the feeder is running, open http://localhost:3000 in your browser and watch:
- ✅ New logs appearing
- ✅ Threats being detected
- ✅ Attack types appearing on the chart
- ✅ Suspicious IPs being identified

### Step 4: Stop when done

Press `Ctrl+C` in the command window.

---

## 🎛️ Configuration Options

### Option 1: Default (Recommended)
```powershell
python auto_feed_live_data.py 1
```
- 10-second upload interval
- 30% attacks, 70% normal traffic
- 3 logs per batch
- **Good for**: Testing & demonstration

### Option 2: Custom Settings
```powershell
python auto_feed_live_data.py 2
```
You'll be asked:
- Upload interval (seconds)
- Attack percentage
- Logs per batch

### Option 3: High Volume Testing
```powershell
python auto_feed_live_data.py 3
```
- 1-second upload interval (very fast!)
- 50% attacks
- 10 logs per batch
- **Good for**: Stress testing the API

### Option 4: Continuous Attack Scenario
```powershell
python auto_feed_live_data.py 4
```
- 2-second upload interval
- 80% attacks (constant threats!)
- 5 logs per batch
- **Good for**: Testing alert systems

---

## 📊 What It Does

The feeder generates three types of traffic:

### 🟢 Normal Traffic (Default: 70%)
```
Normal web browsing, API calls, file downloads
- Regular packet sizes
- Short to medium duration
- No login attempts
- Moderate data transfer
```

### 🔴 Brute Force Attack (Random)
```
Someone trying to guess SSH passwords
- SSH port (22)
- 60-200 login attempts
- Long duration (50-200 seconds)
- Detected as HIGH threat
```

### 🔴 DDoS Attack (Random)
```
Denial of service attack
- Very small packets (32-64 bytes)
- Very short duration (<2 seconds)
- High volume
- Detected as CRITICAL threat
```

### 🔴 Data Exfiltration (Random)
```
Stealing data from your network
- Large data transfer (150KB-500KB)
- Long connection (150-500 seconds)
- Detected as CRITICAL threat
```

---

## 📈 Real-Time Monitoring

While the feeder runs, you'll see output like:

```
🤖 SentinelAI - Live Data Feeder Started
📡 Uploading to: http://localhost:8000
⏱️  Interval: 10 seconds
🎲 Attack ratio: 30%
📦 Batch size: 3 logs per batch
────────────────────────────────────────────────────────────────────────────────
[14:32:15] 📊 Logs: 15 | Threats: 4 | Critical: 1 | Top: brute_force | Uptime: 125s
[14:32:25] 📊 Logs: 18 | Threats: 5 | Critical: 1 | Top: brute_force | Uptime: 135s
[14:32:35] 📊 Logs: 21 | Threats: 6 | Critical: 2 | Top: brute_force | Uptime: 145s
```

**Meaning:**
- `Logs: 21` - 21 total logs uploaded
- `Threats: 6` - 6 threats detected
- `Critical: 2` - 2 of them are critical
- `Top: brute_force` - Most common attack type
- `Uptime: 145s` - Running for 2 minutes 25 seconds

---

## 🎯 Example Scenarios

### Demo Scenario (30 seconds)
```powershell
# Terminal 1
docker-compose up

# Terminal 2 (after 10 seconds)
python auto_feed_live_data.py 1

# Terminal 3
# Open http://localhost:3000 in browser
```

Watch threats appear in real-time for 20 seconds, then press Ctrl+C.

### Stress Test (5 minutes)
```powershell
python auto_feed_live_data.py 3
```

Runs high-volume attack simulation to test the system's capability.

### Presentation Mode (Continuous Attacks)
```powershell
python auto_feed_live_data.py 4
```

Great for showing security threat detection to stakeholders - lots of threats!

---

## 📱 Viewing Results

### Dashboard (http://localhost:3000)
- See live threat counts
- Watch attack timeline update
- Monitor suspicious IPs
- View attack distribution

### API Endpoint (http://localhost:8000/api/dashboard)
```
GET http://localhost:8000/api/dashboard
```

Returns JSON with:
```json
{
  "total_threats_detected": 6,
  "critical_threats_count": 2,
  "top_attack_type": "brute_force",
  "attack_distribution": [
    {"attack_type": "brute_force", "count": 4, "percentage": 66.7},
    {"attack_type": "data_exfiltration", "count": 1, "percentage": 16.7},
    {"attack_type": "ddos", "count": 1, "percentage": 16.7}
  ]
}
```

---

## 🛑 Stopping the Feeder

**In the terminal running the feeder:**

Press `Ctrl+C`

You'll see:
```
🛑 Feeder stopped by user
📈 Final Statistics:
  Total Logs Uploaded: 18
  Total Runtime: 175 seconds
  Upload Rate: 0.10 logs/second
  Total Threats Detected: 6
  Critical Threats: 2
  Top Attack Type: brute_force
```

---

## 🔧 Advanced: Run Without Interactive Prompt

If the script is being called from another program or script:

```powershell
# Use command-line argument instead of menu
python auto_feed_live_data.py 1    # Default
python auto_feed_live_data.py 3    # High volume
python auto_feed_live_data.py 4    # Continuous attacks
```

No menu prompts - starts immediately!

---

## ❓ Troubleshooting

**Issue: "Cannot reach API at http://localhost:8000"**
- Make sure `docker-compose up` is running in another terminal
- Wait 60 seconds for containers to fully start
- Check Docker Desktop is running

**Issue: No new threats appearing on dashboard**
- Give it 10-20 seconds to upload and process logs
- Check that the feeder shows "Logs: X" counter increasing
- Refresh the dashboard page (F5)

**Issue: "API is reachable" but feeder stops immediately**
- Check backend logs: `docker logs sentinelaim-backend`
- Ensure database is initialized
- Try restarting: `docker-compose down && docker-compose up`

---

## 💡 Tips & Tricks

**Tip 1: Run Multiple Feeders**
You can run the feeder on different configurations simultaneously:
```
# Terminal 1
python auto_feed_live_data.py 1    # Normal traffic

# Terminal 2 (after 30 seconds)
python auto_feed_live_data.py 4    # Attack simulation
```

**Tip 2: Monitor Via API**
While feeder is running, check stats in another terminal:
```powershell
Invoke-WebRequest -Uri "http://localhost:8000/api/dashboard" -Method GET | ConvertFrom-Json | ConvertTo-Json
```

**Tip 3: Combine With Manual Uploads**
The feeder doesn't stop you from manual uploads. You can:
- Let feeder run in Terminal 1
- Upload custom logs in Terminal 2
- Dashboard shows everything combined!

---

## 📚 See Also

- **RUN_ME.md** - Complete startup guide
- **UPLOAD_LIVE_DATA.md** - Manual data upload methods
- **SYSTEM_STATUS.md** - System validation & status
- **http://localhost:8000/docs** - API documentation

---

**Enjoy watching threats appear in real-time!** 🎬🔴
