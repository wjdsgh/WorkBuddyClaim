#!/bin/zsh
set -eu
SOURCE="${0:A:h}"
DEST="$HOME/Library/Application Support/WorkBuddyClaim"
PLIST="$HOME/Library/LaunchAgents/local.workbuddy.claim.plist"
mkdir -p "$DEST" "$HOME/Library/LaunchAgents"
launchctl bootout "gui/$(id -u)/local.workbuddy.claim" 2>/dev/null || true
cp "$SOURCE/WorkBuddyClaim.py" "$DEST/"
if [[ ! -f "$DEST/WorkBuddyClaim-config.json" ]]; then
  cp "$SOURCE/WorkBuddyClaim-config.json" "$DEST/"
fi
/usr/bin/python3 - "$DEST" "$PLIST" <<'PY'
import plistlib, sys
from pathlib import Path
dest, plist = map(Path, sys.argv[1:])
with plist.open('wb') as f:
    plistlib.dump({'Label': 'local.workbuddy.claim',
        'ProgramArguments': ['/usr/bin/python3', str(dest / 'WorkBuddyClaim.py')],
        'RunAtLoad': True, 'KeepAlive': True,
        'StandardOutPath': str(dest / 'WorkBuddyClaim.log'),
        'StandardErrorPath': str(dest / 'WorkBuddyClaim-error.log')}, f)
PY
launchctl bootstrap "gui/$(id -u)" "$PLIST"
print 'WorkBuddyClaim 积分自动领取助手已启动。'
