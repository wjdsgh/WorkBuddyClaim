#!/bin/zsh
set -eu
DEST="$HOME/Library/Application Support/WorkBuddyClaim"
PLIST="$HOME/Library/LaunchAgents/local.workbuddy.claim.plist"
launchctl bootout "gui/$(id -u)/local.workbuddy.claim" 2>/dev/null || true
rm -f "$PLIST" "$DEST/WorkBuddyClaim.py" "$DEST/WorkBuddyClaim-config.json" "$DEST/WorkBuddyClaim-state.json" "$DEST/WorkBuddyClaim.log" "$DEST/WorkBuddyClaim-error.log"
rmdir "$DEST" 2>/dev/null || true
print 'WorkBuddyClaim 已卸载。'
