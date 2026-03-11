# 🔧 Troubleshooting Guide

## Common Issues & How to Fix Them

---

## Issue 1: Docker Desktop Won't Start

### Problem
- Clicking Docker doesn't open anything
- Icon doesn't appear in taskbar
- Error about WSL or virtualization

### Solution A: Check if Installed
1. Click Windows button
2. Type "Docker"
3. Look for "Docker Desktop" in results
4. If not found, [download it here](https://www.docker.com/products/docker-desktop)

### Solution B: Enable Virtualization (Advanced)
1. Restart your computer
2. During startup, enter BIOS (usually press F2, F10, or Del key - varies by computer)
3. Look for "Virtualization" or "VT-x" setting
4. Enable it
5. Save and restart

> If this seems complex, skip it - you might not need it

---

## Issue 2: "docker-compose: command not found"

### Problem
```
docker-compose: command not found
```

### Solution
1. Make sure Docker Desktop is **actually running**
2. In command window, type:
   ```
   docker --version
   ```
   - If it shows a version number → Docker is working ✓
   - If it says "not found" → Docker isn't installed properly
3. Reinstall Docker Desktop: https://www.docker.com/products/docker-desktop

---

## Issue 3: Can't Connect to localhost:3000

### Problem
- Website won't load
- "Cannot reach localhost:3000" or similar error
- Blank page

### Solution A: Wait Longer
- The app takes 30-60 seconds to start
- Keep the command window open
- Refresh browser after 60+ seconds

### Solution B: Check If Running
1. Look at the command window
2. You should see messages like:
   ```
   [+] Running 3/3
   [+] Running
   ```
3. If you don't see these, run:
   ```
   docker-compose up
   ```
   again

### Solution C: Port Already In Use
If you see "port 3000 is already allocated":

```
docker-compose down
docker-compose up
```

---

## Issue 4: "Failed to pull image"

### Problem
```
Error response from daemon: Get "https://registry-1.docker.io/...": network timeout
```

### Solution
- You need internet connection
- Click the refresh button in Docker Desktop or type:
  ```
  docker-compose up
  ```
  again

---

## Issue 5: Login Not Working

### Problem
- Can't log in with admin/admin123
- "Invalid credentials" message

### Solution
1. Make sure you typed exactly:
   - Username: **admin** (lowercase)
   - Password: **admin123** (no spaces)
2. Check CAPS LOCK is off
3. Refresh the page (F5)
4. Try again

---

## Issue 6: Lots of Errors in Command Window

### Problem
- Red error text appearing
- Warnings and exceptions

### Don't Panic! ✅
- Many errors are warnings that don't matter
- The app still works
- Look for:
  ```
  [+] Running 3/3
  ```
  at the bottom - this means it's working

### Real Errors to Fix
- "port 3000 already allocated" → Run `docker-compose down` first
- "Out of disk space" → Free up space on your hard drive
- "Not enough memory" → Close other apps

---

## Issue 7: Docker Takes Too Much Memory

### Problem
- Computer is slow
- Fan is loud
- Docker using lots of RAM

### Solution
1. Close unnecessary apps
2. Limit Docker memory:
   - Click Docker icon in taskbar
   - Click Settings ⚙️
   - Go to "Resources"
   - Set "Memory limit" to 4 GB (or what suits your computer)
   - Click "Apply & Restart"
3. Restart Docker:
   ```
   docker-compose down
   docker-compose up
   ```

---

## Issue 8: Database Errors

### Problem
- Error messages about database
- "Connection refused"
- "Database locked"

### Solution
```
docker-compose down -v
docker-compose up
```

The `-v` flag clears the database and starts fresh.

---

## Issue 9: API Not Responding

### Problem
- Buttons click but nothing happens
- "Cannot reach http://localhost:8000"

### Solution A: Wait
- API takes 30-60 seconds to start
- Refresh page and wait more

### Solution B: Check API Directly
1. Open browser
2. Go to: http://localhost:8000/docs
3. If you see colorful page → API is working ✓
4. If not → Check command window for errors

---

## Issue 10: CSV Upload Fails

### Problem
- "Upload failed" message
- Nothing happens when uploading file

### Solution A: Wrong File Format
- File must be `.csv` (comma-separated values)
- Open in Excel and save as CSV format

### Solution B: Sample File
- Use the included sample file:
  ```
  data/sample_logs.csv
  ```
- This is guaranteed to work

### Solution C: File Size
- If file is huge (>100 MB), split it into smaller parts
- Upload one at a time

---

## Issue 11: Browser Keeps Saying "Not Secure"

### Problem
- Lock icon with warning
- "Not secure" in address bar

### This is Normal ✓
- It's just because it's localhost
- Not using HTTPS locally
- This is expected for development

### Not a problem!

---

## Issue 12: Keyboard Shortcuts Not Working

### Problem
- Ctrl+C doesn't stop the app
- Nothing seems to respond

### Solution
1. Click in the command window
2. Press `Ctrl + C`
3. Wait 5 seconds
4. You should see:
   ```
   ^C
   [main] Stopping...
   ```

If that doesn't work:
1. Close the entire command window
2. Docker will stop in background
3. Open new command window:
   ```
   docker-compose down
   ```

---

## Issue 13: Can't Find the Project Folder

### Problem
- "Cannot find path" error
- "Directory does not exist"

### Solution
1. Make sure path is exactly:
   ```
   C:\Users\Asus\jaya\SentinelAI
   ```
2. Type carefully (case doesn't matter, but spelling does)
3. If it still doesn't work:
   - Open Windows Explorer
   - Navigate to the folder
   - Copy path from address bar
   - Paste in command window

---

## Issue 14: Forgot Login Password

### Problem
- Can't remember credentials
- Locked out

### Solution
1. Stop the app:
   ```
   docker-compose down -v
   ```
2. Start fresh:
   ```
   docker-compose up
   ```
3. This resets the database
4. Use default: admin / admin123

---

## Issue 15: New Changes Not Showing

### Problem
- You edited something but it's not visible
- Old data still showing

### Solution
1. Stop the app:
   ```
   docker-compose down -v
   ```
2. Start again:
   ```
   docker-compose up
   ```
3. This resets everything to default state

---

## Quick Reference

| Problem | Quick Fix |
|---------|-----------|
| Nothing works | Stop with `Ctrl+C`, run `docker-compose down`, run `docker-compose up` |
| Port in use | `docker-compose down` then up again |
| Database issues | `docker-compose down -v` then up |
| Slow performance | Close other apps, limit Docker memory |
| Can't login | Check CAPS LOCK, try admin/admin123 |
| Website not loading | Wait 60+ seconds, refresh browser |
| API not working | Check http://localhost:8000/docs |

---

## Nuclear Option (Fixes Almost Everything)

If nothing else works:

```
docker-compose down -v
docker system prune -a
docker-compose up
```

This:
1. Stops and removes everything
2. Cleans up Docker completely
3. Starts fresh

Takes 2-3 minutes but solves 90% of issues.

---

## Still Stuck?

1. **Check the basics:**
   - Docker Desktop running? ✓
   - Right folder? ✓
   - Waited 60 seconds? ✓

2. **Look at the errors:**
   - What exact error message? 
   - Google the error
   - Usually first result has the fix

3. **Restart everything:**
   - Stop Docker: `Ctrl+C`
   - Restart Docker Desktop
   - Run docker-compose up again

---

## 🎉 It's Working When You See:

```
[+] Running 3/3
 ✔ db 1 layers [████████████████████]
 ✔ backend Running
 ✔ frontend Running
```

Then go to http://localhost:3000 in your browser!

---

**Remember: Most issues are just timing-related. Waiting 60+ seconds and refreshing usually fixes it!** ⏰
