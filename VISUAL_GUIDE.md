# 🎬 QUICK VISUAL GUIDE - Auto Live Data Feeder

## 3 Ways to Start

### Way 1: Windows Users (Easiest! ✨)

```
┌─────────────────────────────────┐
│  SentinelAI Folder              │
│  ├─ ... files ...               │
│  ├─ start_live_feeder.bat  👈   │
│  └─ ... more files ...          │
└─────────────────────────────────┘
         ↓
    Double-click
         ↓
    Menu appears:
    1. Default (Recommended)
    2. Custom
    3. High Volume
    4. Continuous Attacks
         ↓
    Select: 1
         ↓
    ✅ Feeder running!
```

### Way 2: Command Line (Quick)

```
CMD/PowerShell:
└─ cd C:\Users\Asus\jaya\SentinelAI
└─ python auto_feed_live_data.py 1
         ↓
         ✅ Feeder running!
```

### Way 3: Custom Config

```
CMD/PowerShell:
└─ python auto_feed_live_data.py 2
         ↓
    Prompts for settings:
    • Upload interval (seconds)
    • Attack percentage (0-100)
    • Logs per batch
         ↓
         ✅ Feeder running!
```

---

## What You'll See

```
🔍 Checking API connectivity...
✅ API is reachable at http://localhost:8000
🤖 SentinelAI - Live Data Feeder Started
📡 Uploading to: http://localhost:8000
⏱️  Interval: 10 seconds
🎲 Attack ratio: 30%
📦 Batch size: 3 logs per upload
────────────────────────────────────────────────────────────────────────────────
Press Ctrl+C to stop
────────────────────────────────────────────────────────────────────────────────
[14:32:15] 📊 Logs: 15 | Threats: 4 | Critical: 1 | Top: brute_force | Uptime: 125s
[14:32:25] 📊 Logs: 18 | Threats: 5 | Critical: 1 | Top: brute_force | Uptime: 135s
[14:32:35] 📊 Logs: 21 | Threats: 6 | Critical: 2 | Top: brute_force | Uptime: 145s
```

---

## Dashboard in Real-Time

```
YOUR BROWSER
http://localhost:3000

┌─────────────────────────────────────────┐
│  🛡️ SentinelAI Dashboard                │
├─────────────────────────────────────────┤
│                                         │
│  THREAT STATISTICS                      │
│  ├─ Total Threats: 6                    │
│  ├─ Critical: 2                         │
│  ├─ High: 1                             │
│  └─ Medium: 3                           │
│                                         │
│  ATTACK BREAKDOWN                       │
│  ├─ Brute Force: 4 (66%)  █████         │
│  ├─ DDoS: 1 (17%)         ██            │
│  └─ Data Theft: 1 (17%)   ██            │
│                                         │
│  TIMELINE CHART                         │
│  14:32 ●●●●●●                          │
│        (6 threats in this hour)         │
│                                         │
│  SUSPICIOUS IPs                         │
│  ├─ 203.45.67.89 (2 attacks)            │
│  ├─ 10.20.0.50 (1 attack)               │
│  └─ ... more ...                        │
│                                         │
│  RECENT ALERTS                          │
│  ├─ 🔴 CRITICAL: DDoS from 203.45...    │
│  ├─ 🟠 HIGH: Brute Force SSH attempt    │
│  └─ 🟡 MEDIUM: Unusual data transfer    │
│                                         │
└─────────────────────────────────────────┘
     ↑
  Updates in real-time
  as feeder uploads logs!
```

---

## Complete Workflow

```
┌──────────────────────────────────────────────────────────────┐
│ Your Computer                                                │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  STEP 1: Start Docker                                        │
│  ┌──────────────────────────────────────┐                   │
│  │ Terminal 1                           │                   │
│  │ $ docker-compose up                  │                   │
│  │                                      │                   │
│  │ ✅ postgres: healthy                 │                   │
│  │ ✅ backend: healthy                  │                   │
│  │ ✅ frontend: healthy                 │                   │
│  └──────────────────────────────────────┘                   │
│           ↓ (Wait 30 seconds)                                │
│                                                              │
│  STEP 2: Start Auto Feeder                                   │
│  ┌──────────────────────────────────────┐                   │
│  │ Terminal 2                           │                   │
│  │ $ python auto_feed_live_data.py 1    │                   │
│  │                                      │                   │
│  │ 🤖 Feeder started                    │                   │
│  │ 📊 Uploading logs...                 │                   │
│  │ [14:32:15] Logs: 15 | Threats: 4    │                   │
│  └──────────────────────────────────────┘                   │
│           ↓ (Uploads every 10 seconds)                       │
│                                                              │
│  STEP 3: View Dashboard                                      │
│  ┌──────────────────────────────────────┐                   │
│  │ Browser: localhost:3000              │                   │
│  │                                      │                   │
│  │ ✅ Dashboard loads                   │                   │
│  │ ✅ Shows 4 threats                   │                   │
│  │ ✅ Updates in real-time              │                   │
│  │ ✅ Attack chart updating             │                   │
│  └──────────────────────────────────────┘                   │
│           ↓ (Continuous monitoring)                          │
│                                                              │
│  STEP 4: Stop When Done                                      │
│  ┌──────────────────────────────────────┐                   │
│  │ Terminal 2                           │                   │
│  │ Press Ctrl+C                         │                   │
│  │                                      │                   │
│  │ 🛑 Feeder stopped                    │                   │
│  │ 📈 Final Stats: 21 logs, 6 threats   │                   │
│  └──────────────────────────────────────┘                   │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

---

## 4 Modes Comparison

```
┌─────────────────┬──────────┬──────────┬───────────┬─────────────┐
│ Mode            │ Interval │ Attacks  │ Batch     │ Use Case    │
├─────────────────┼──────────┼──────────┼───────────┼─────────────┤
│ 1️⃣ Default      │ 10s      │ 30%      │ 3 logs    │ Testing     │
│                 │          │          │           │ & Demo      │
├─────────────────┼──────────┼──────────┼───────────┼─────────────┤
│ 2️⃣ Custom       │ Your     │ Your     │ Your      │ Specific    │
│                 │ choice   │ choice   │ choice    │ testing     │
├─────────────────┼──────────┼──────────┼───────────┼─────────────┤
│ 3️⃣ High Volume  │ 1s ⚡    │ 50%      │ 10 logs   │ Stress      │
│                 │ (FAST!)  │          │           │ testing     │
├─────────────────┼──────────┼──────────┼───────────┼─────────────┤
│ 4️⃣ Continuous   │ 2s       │ 80% 🔥   │ 5 logs    │ Demo/       │
│    Attacks      │          │ (LOTS!)  │           │ Showcase    │
└─────────────────┴──────────┴──────────┴───────────┴─────────────┘

Choose based on your goal:
🎯 Testing/Development     → Mode 1 (Default)
🔧 Custom parameters       → Mode 2
💪 Stress test the system  → Mode 3
🎬 Impress people         → Mode 4
```

---

## Data Flow Diagram

```
┌─────────────────────┐
│  Auto Feeder Script │
│  auto_feed_live...  │
└────────────┬────────┘
             │
             │ Generates realistic
             │ network logs:
             │ • Normal traffic (70%)
             │ • Brute force (10%)
             │ • DDoS (10%)
             │ • Data theft (10%)
             │
             ↓
         ┌─────────────────┐
         │   FastAPI       │
         │   Backend       │
         │   /api/upload   │
         └────────┬────────┘
                  │
                  │ Analyzes each log
                  │ with heuristics:
                  │ • Login attempts >50
                  │ • Packets <100 bytes
                  │ • Transfer >100KB
                  │
                  ↓
         ┌──────────────────┐
         │   PostgreSQL     │
         │   Database       │
         │ • network_logs   │
         │ • threats        │
         │ • alerts         │
         └────────┬─────────┘
                  │
                  │ Real-time updates
                  │
                  ↓
         ┌──────────────────┐
         │   React          │
         │   Dashboard      │
         │ localhost:3000   │
         └──────────────────┘
              ↑
              │
          Visible in browser!
```

---

## Expected Timeline

```
⏱️  TIME → EXPECTED RESULTS

0s     Start feeder
       🤖 Initializing...

10s    First batch uploaded
       📊 Logs: 3 | Threats: 0-1

20s    Second batch uploaded
       📊 Logs: 6 | Threats: 1-2

30s    Third batch uploaded
       📊 Logs: 9 | Threats: 2-3
       ✅ Dashboard showing data

1m     Sixth batch uploaded
       📊 Logs: 18 | Threats: 4-5

2m     Twelfth batch uploaded
       📊 Logs: 36 | Threats: 8-10
       ✅ Clear attack patterns visible

5m     Thirtieth batch uploaded
       📊 Logs: 90 | Threats: 20-30
       ✅ Comprehensive data set

10m    Sixtieth batch uploaded
       📊 Logs: 180 | Threats: 40-60
       ✅ Heavy threat load visible
```

---

## Troubleshooting Flowchart

```
                    Something not working?
                            ↓
                ┌───────────────────────────┐
                │ Is Docker running?        │
                │ (docker ps)               │
                └───┬───────────────────┬───┘
                    │ YES           NO  │
                    ↓                   ↓
                 Continue    Start Docker: docker-compose up
                    ↓
                ┌───────────────────────────┐
                │ Is Python installed?      │
                │ (python --version)        │
                └───┬───────────────────┬───┘
                    │ YES           NO  │
                    ↓                   ↓
                 Continue       Install Python
                    ↓
                ┌───────────────────────────┐
                │ Does script run?          │
                │ (python auto_feed...)     │
                └───┬───────────────────┬───┘
                    │ YES           NO  │
                    ↓                   ↓
            Feeder working   Check: docker logs backend
                ↓            Wait 60s, try again
           ✅ SUCCESS!

                    Open browser
                    localhost:3000
                         ↓
                    ✅ Dashboard showing
                       threats appearing
```

---

## Success Indicators

```
✅ All Working When You See:

[terminal]
🤖 SentinelAI - Live Data Feeder Started
✅ API is reachable at http://localhost:8000
[14:32:15] 📊 Logs: 15 | Threats: 4 | Critical: 1
                           ↑
                      Threats increasing
[14:32:25] 📊 Logs: 18 | Threats: 5 | Critical: 1
                           ↑
                      More threats detected

[browser]
Dashboard at localhost:3000 showing:
✅ Total Threats: 5+ (and increasing)
✅ Attack types visible
✅ Timeline updating
✅ Suspicious IPs listed
```

---

## Quick Command Reference

```
├─ Start Docker:
│  └─ docker-compose up
│
├─ Start Feeder:
│  ├─ python auto_feed_live_data.py 1  (default)
│  ├─ python auto_feed_live_data.py 2  (custom)
│  ├─ python auto_feed_live_data.py 3  (high volume)
│  └─ python auto_feed_live_data.py 4  (continuous)
│
├─ Or Windows:
│  └─ start_live_feeder.bat
│
├─ View Dashboard:
│  └─ http://localhost:3000
│
├─ Check API:
│  └─ http://localhost:8000/docs
│
└─ Stop Everything:
   ├─ Ctrl+C (stops feeder)
   └─ docker-compose down
```

---

## That's It! 🎉

```
┌─────────────────────────────────────────┐
│  Your SentinelAI is ready to:            │
│                                         │
│  ✅ Generate realistic network logs     │
│  ✅ Detect threats in real-time         │
│  ✅ Display on beautiful dashboard      │
│  ✅ Show you cybersecurity in action    │
│                                         │
│  Start with:                            │
│  python auto_feed_live_data.py 1        │
│                                         │
│  View at:                               │
│  http://localhost:3000                  │
│                                         │
│  Enjoy! 🛡️                              │
└─────────────────────────────────────────┘
```

---

**Need help?** Read: [QUICK_REFERENCE.md](QUICK_REFERENCE.md) or [AUTO_FEEDER_GUIDE.md](AUTO_FEEDER_GUIDE.md)
