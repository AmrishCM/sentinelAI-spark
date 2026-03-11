# ⚡ QUICK REFERENCE CARD

## 🚀 Start Live Data Feeder (60 Seconds)

### Windows Users:
```
Double-click: start_live_feeder.bat
Select option: 1
```

### Mac/Linux Users:
```
python auto_feed_live_data.py 1
```

### Then Open:
```
http://localhost:3000
```

Watch threats appear! ✅

---

## 📊 4 Feeder Modes

| Mode | Command | When | Speed |
|------|---------|------|-------|
| **Normal** | `python auto_feed_live_data.py 1` | Testing | 10s |
| **Custom** | `python auto_feed_live_data.py 2` | Advanced | Yours |
| **Stress** | `python auto_feed_live_data.py 3` | Testing limits | 1s |
| **Attack** | `python auto_feed_live_data.py 4` | Demo/show | 2s |

---

## 🎯 Quick Commands

**Start Docker:**
```
docker-compose up
```

**Start Feeder:**
```
python auto_feed_live_data.py 1
```

**View Dashboard:**
```
http://localhost:3000
```

**Check API:**
```
http://localhost:8000/docs
```

**View Stats (New Terminal):**
```
Invoke-WebRequest http://localhost:8000/api/dashboard | ConvertFrom-Json
```

**Stop Feeder:**
```
Ctrl+C
```

**Stop Docker:**
```
docker-compose down
```

---

## 📈 What You Should See

**After 1 Minute:**
```
Logs: 6
Threats: 1-2
Critical: 0-1
```

**After 2 Minutes:**
```
Logs: 12
Threats: 3-4
Critical: 1
```

**After 5 Minutes:**
```
Logs: 30
Threats: 8-10
Critical: 2-3
```

---

## 🔑 Credentials

```
Username: admin
Password: admin123
Dashboard: http://localhost:3000
API: http://localhost:8000
```

---

## 📚 Documentation Files

- **RUN_ME.md** - Getting started
- **AUTO_FEEDER_GUIDE.md** - Detailed feeder guide
- **UPLOAD_LIVE_DATA.md** - Manual upload methods
- **SYSTEM_STATUS.md** - System validation
- **README.md** - Project overview
- **FEEDER_SETUP_COMPLETE.md** - What was added
- **TROUBLESHOOTING.md** - Problem solving

---

## ❓ Common Issues

**"Connection refused"**
→ Docker not running. Start with `docker-compose up`

**"0 threats showing"**
→ Feeder not running. Start with `python auto_feed_live_data.py 1`

**"API error"**
→ Wait 60 seconds for startup

**"Port already in use"**
→ Run `docker-compose down` then `docker-compose up`

---

## 💡 Pro Tips

- Run multiple feeders in different terminals
- Use mode 4 for impressive demos (80% attacks!)
- Check logs while feeder runs: `docker logs sentinelaim-backend`
- Combine with manual uploads from UPLOAD_LIVE_DATA.md

---

**Status: ✅ READY TO USE**

Your SentinelAI is live and ready to feed!
