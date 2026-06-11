# Mouse Activity Simulator

A Python script that simulates mouse/keyboard activity to prevent system idle timeout. Useful for maintaining active sessions on remote connections or keeping your system awake during long-running processes.

## Features

- Presses Shift key at regular intervals (every 3 minutes)
- Prevents system from going idle
- Optional loop limit to auto-lock workstation after N iterations
- Timestamps all activity
- Cross-platform (Windows-specific lock functionality included)
- Run in background (no console window)

## Requirements

- Python 3.6+
- `pyautogui` library

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/partha37/mouse-activity-simulator.git
   cd mouse-activity-simulator
   ```

2. Install dependencies:
   ```bash
   pip install pyautogui
   ```

## Usage

### Run indefinitely:
```bash
python mouse_activity_simulator.py
```

### Run for a specific number of iterations:
```bash
python mouse_activity_simulator.py 10
```

This will simulate activity 10 times (every 3 minutes), then lock the workstation and exit.

### How it works:

- **Default mode**: Runs continuously, pressing Shift every 3 minutes indefinitely
- **With argument**: Specify a number (e.g., `5`, `10`, `20`) to limit iterations
  - The script will simulate activity that many times
  - After reaching the limit, it locks the workstation and exits

## Configuration

Modify these variables in the script:

- `numMin = 3`: Time interval between activity in minutes (change to adjust frequency)
- `maxip`: Maximum iterations (passed as command-line argument)

## Examples

```bash
# Keep system active for the next 30 minutes (10 iterations × 3 min)
python mouse_activity_simulator.py 10

# Keep system active for the next hour (20 iterations × 3 min)
python mouse_activity_simulator.py 20

# Keep system active indefinitely
python mouse_activity_simulator.py
```

---

## Running in Background

### Windows - Using pythonw.exe

The easiest way to run the script without a console window:

```bash
pythonw.exe mouse_activity_simulator.py 20
```

**Note**: `pythonw.exe` is the windowless Python interpreter. It runs identically to `python.exe` but without showing a console window.

**To find pythonw.exe path:**
```bash
where pythonw.exe
```

### Windows - Using Task Scheduler

For scheduled background execution:

1. **Open Task Scheduler:**
   - Press `Win + R`, type `taskschd.msc`, press Enter
   
2. **Create a new task:**
   - Right-click "Task Scheduler Library" → "Create Task"
   
3. **Configure the task:**
   - **General tab:**
     - Name: "Mouse Activity Simulator"
     - Description: "Prevents system idle timeout"
     - ☑ "Run whether user is logged in or not"
     - ☑ "Run with highest privileges" (optional)
   
   - **Triggers tab:**
     - Click "New..."
     - Begin the task: "At log on"
     - Click OK
   
   - **Actions tab:**
     - Click "New..."
     - Action: "Start a program"
     - Program/script: `pythonw.exe` (full path or add to PATH)
     - Add arguments: `C:\path\to\mouse_activity_simulator.py 20`
     - Start in: `C:\path\to\script\directory`
     - Click OK
   
   - **Conditions tab:** (Optional)
     - Uncheck "Start the task only if the computer is on AC power"
   
   - **Settings tab:** (Optional)
     - ☑ "Allow task to be run on demand"
     - ☑ "Run task as soon as possible after a scheduled start is missed"

4. **Click OK** to save the task

### Windows - Using VB Script Launcher

Create a launcher script to hide the console window:

**Create file: `run_hidden.vbs`**
```vbscript
Set oShell = CreateObject("WScript.Shell")
oShell.Run "pythonw.exe " & Chr(34) & "C:\path\to\mouse_activity_simulator.py" & Chr(34) & " 20", 0, False
```

Then create a shortcut to `run_hidden.vbs` (see shortcut section below)

---

### Linux/macOS - Using nohup

Run the script in the background and detach from terminal:

```bash
nohup python mouse_activity_simulator.py 20 > activity.log 2>&1 &
```

This will:
- `nohup`: Run immune to hangups
- `> activity.log`: Redirect output to a log file
- `2>&1`: Redirect errors to the same log file
- `&`: Run in background

**View the log:**
```bash
tail -f activity.log
```

**Kill the background process:**
```bash
ps aux | grep mouse_activity_simulator.py
kill <PID>
```

### Linux/macOS - Using screen or tmux

**Using screen:**
```bash
screen -dm -S mouse_sim python mouse_activity_simulator.py 20
```

Reattach to the session:
```bash
screen -r mouse_sim
```

**Using tmux:**
```bash
tmux new-session -d -s mouse_sim python mouse_activity_simulator.py 20
```

Reattach to the session:
```bash
tmux attach-session -t mouse_sim
```

### Linux - Using Systemd Service

For permanent background execution as a service:

**Create file: `/etc/systemd/system/mouse-activity.service`**
```ini
[Unit]
Description=Mouse Activity Simulator
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/home/your_username/mouse-activity-simulator
ExecStart=/usr/bin/python3 /home/your_username/mouse-activity-simulator/mouse_activity_simulator.py 20
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

**Enable and start the service:**
```bash
sudo systemctl daemon-reload
sudo systemctl enable mouse-activity.service
sudo systemctl start mouse-activity.service
```

**View status:**
```bash
sudo systemctl status mouse-activity.service
```

**View logs:**
```bash
sudo journalctl -u mouse-activity.service -f
```

---

## Creating Shortcuts

### Windows - Desktop Shortcut

**Method 1: Direct Python shortcut**

1. Right-click on Desktop → "New" → "Shortcut"
2. Location: 
   ```
   pythonw.exe "C:\full\path\to\mouse_activity_simulator.py" 20
   ```
3. Name: "Mouse Activity Simulator"
4. Click Finish
5. (Optional) Right-click shortcut → Properties → Advanced → Check "Run as administrator"

**Method 2: Using VB Script**

1. Create `run_hidden.vbs` (see above)
2. Right-click on Desktop → "New" → "Shortcut"
3. Location: 
   ```
   wscript.exe "C:\full\path\to\run_hidden.vbs"
   ```
4. Name: "Mouse Activity Simulator"
5. Click Finish

### Windows - Start Menu Shortcut

1. Press `Win + R`, type `shell:startup`, press Enter
2. Right-click → "New" → "Shortcut"
3. Location (for background execution):
   ```
   pythonw.exe "C:\full\path\to\mouse_activity_simulator.py" 20
   ```
4. Name: "Mouse Activity Simulator"
5. Click Finish

This will launch automatically when you log in.

### Windows - Quick Launch Batch File

**Create file: `launch.bat`**
```batch
@echo off
pythonw.exe "%~dp0mouse_activity_simulator.py" 20
exit
```

Then create a shortcut to `launch.bat` on Desktop or Start Menu.

---

### Linux/macOS - Desktop Shortcut (GUI)

**Create file: `~/.local/share/applications/mouse-activity.desktop`**
```ini
[Desktop Entry]
Version=1.0
Type=Application
Name=Mouse Activity Simulator
Comment=Prevents system idle timeout
Exec=python /home/your_username/mouse-activity-simulator/mouse_activity_simulator.py 20
Icon=utilities-system-monitor
Terminal=false
Categories=Utility;
```

Make it executable:
```bash
chmod +x ~/.local/share/applications/mouse-activity.desktop
```

Now you can search for "Mouse Activity Simulator" in your applications menu.

### Linux - Command Alias

Add to `~/.bashrc` or `~/.zshrc`:
```bash
alias mouse-sim='python ~/mouse-activity-simulator/mouse_activity_simulator.py'
```

Then use:
```bash
mouse-sim 20
```

---

## Stopping the Script

### Windows
- **Kill from Task Manager:** Ctrl + Shift + Esc → Find "pythonw.exe" → Right-click → End Task
- **Kill from Command Prompt:**
  ```bash
  taskkill /IM pythonw.exe /F
  ```

### Linux/macOS
```bash
pkill -f mouse_activity_simulator.py
```

---

## Troubleshooting

**Issue:** Script won't start in background
- **Solution:** Ensure Python is added to your system PATH

**Issue:** pyautogui not found
- **Solution:** Run `pip install pyautogui`

**Issue:** Permission denied (Linux)
- **Solution:** Run `chmod +x mouse_activity_simulator.py`

**Issue:** Script needs admin privileges
- **Solution:** Run as administrator (Windows) or with `sudo` (Linux)

---

## Warnings

⚠️ **Use responsibly!** This script:
- Prevents your system from sleeping, which may increase power consumption
- Should only be used when necessary (e.g., during remote sessions, long downloads)
- Simulates Shift key presses (non-destructive, but visible in some applications)
- May interfere with screen lockers or security policies

## Supported Platforms

- **Windows**: Full support (python.exe, pythonw.exe, Task Scheduler)
- **macOS**: Full support (nohup, launchd, desktop shortcuts)
- **Linux**: Full support (nohup, systemd, desktop shortcuts)

## License

MIT License - Feel free to use and modify as needed.

## Disclaimer

This tool is provided as-is for educational and legitimate productivity purposes. Users are responsible for adhering to their organization's policies regarding system usage and idle timeout settings.
