#!/usr/bin/env python3
"""Daily WorkBuddy credit claim using the visible macOS interface."""
import datetime
import json
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parent
STATE = ROOT / 'WorkBuddyClaim-state.json'


def command(args):
    return subprocess.run(args, capture_output=True, text=True, timeout=60)


def apple(script):
    return command(['/usr/bin/osascript', '-e', script])


def log(message):
    print(datetime.datetime.now().isoformat(timespec='seconds'), message, flush=True)


def attempt():
    was_running = apple('tell application "System Events" to return exists process "WorkBuddy"')
    if was_running.returncode:
        log('无法访问窗口')
        return
    existing = was_running.stdout.strip() == 'true'
    if not existing:
        if command(['/usr/bin/open', '-g', '-a', 'WorkBuddy']).returncode:
            log('无法启动 WorkBuddy')
            return
        time.sleep(8)
    script = '''
tell application "System Events"
  if not (exists process "WorkBuddy") then return "missing"
  tell process "WorkBuddy"
    repeat with w in windows
      try
        repeat with el in entire contents of w
          try
            if role of el is "AXButton" and name of el is "立即领取" and enabled of el then
              click el
              return "clicked"
            end if
          end try
        end repeat
      end try
    end repeat
  end tell
end tell
return "missing"
'''
    result = apple(script)
    if result.returncode or result.stdout.strip() != 'clicked':
        log('未点击，请检查页面及窗口访问权限')
        return
    log('已点击，请在 WorkBuddy 中确认到账')
    if not existing:
        front = apple('tell application "System Events" to return name of first application process whose frontmost is true')
        if front.returncode == 0 and front.stdout.strip() not in ('', 'WorkBuddy'):
            apple('tell application "WorkBuddy" to quit')


def main():
    while True:
        try:
            config = json.loads((ROOT / 'WorkBuddyClaim-config.json').read_text())
            now = datetime.datetime.now()
            hour, minute = map(int, config['daily_time'].split(':'))
            due = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
            today = now.date().isoformat()
            previous = STATE.read_text().strip() if STATE.exists() else ''
            if now >= due and previous != today:
                STATE.write_text(today)
                attempt()
        except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
            log('执行失败 ' + type(error).__name__)
        time.sleep(60)


if __name__ == '__main__':
    main()
