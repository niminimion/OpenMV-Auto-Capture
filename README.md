# Auto Screenshot Capture Script

[🇫🇷 Lire en Français](README.fr.md)

A Python script that automatically captures screenshots at customizable intervals using a floating countdown overlay.

## Features

- **Automatic Screenshot Capture**: Takes screenshots at regular intervals using `Ctrl+Shift+S`
- **Floating Countdown Display**: Shows a real-time countdown on screen before each screenshot
- **Customizable Interval**: Adjust capture interval from 1 to 5 seconds during runtime
- **Keyboard Controls**: Easy hotkey-based control system
- **Responsive Controls**: F9 press during countdown immediately pauses/resumes

## Requirements

- Python 3.6 or higher
- Windows OS (uses Windows screenshot hotkey)

## Installation

### 1. Install Python
Download and install Python from [python.org](https://www.python.org/). Make sure to check "Add Python to PATH" during installation.

### 2. Install Required Dependencies

Open PowerShell or Command Prompt and run:

```powershell
pip install pyautogui keyboard
```

If you encounter permission issues, try:

```powershell
pip install --user pyautogui keyboard
```

Alternatively, if you're using pip3:

```powershell
pip3 install pyautogui keyboard
```

## Usage

### Starting the Script

Navigate to the script directory and run:

```powershell
python capture.py
```

### Keyboard Controls

| Key | Action |
|-----|--------|
| **F9** | Start/Pause screenshot capture |
| **← (Left Arrow)** | Decrease interval (minimum 1 second) |
| **→ (Right Arrow)** | Increase interval (maximum 5 seconds) |
| **Ctrl+C** | Stop script completely |

### How It Works

1. Press **F9** to start the automatic capture
2. A green countdown appears on the screen (starting from current interval)
3. When countdown reaches 0, "SAVE" is displayed and screenshot is triggered
4. Press **F9** again to pause, or adjust timing with arrow keys
5. Press **Ctrl+C** in the terminal to exit

## Troubleshooting

### "ModuleNotFoundError: No module named 'pyautogui'"
- Run: `pip install pyautogui`

### "ModuleNotFoundError: No module named 'keyboard'"
- Run: `pip install keyboard`

### Screenshots not capturing
- Ensure your screenshot tool is set to `Ctrl+Shift+S`
- Try manually pressing `Ctrl+Shift+S` to verify your system's shortcut
- Some applications may intercept the hotkey

### "No module named 'tkinter'"
- Install tkinter: `pip install tk` or `python -m pip install tk`

## License

Free to use and modify.
