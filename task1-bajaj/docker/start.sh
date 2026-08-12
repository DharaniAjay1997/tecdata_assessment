#!/bin/bash

set -e

echo "Starting Xvfb..."

Xvfb :99 \
    -screen 0 1440x900x24 \
    -ac \
    +extension GLX \
    +render \
    -noreset &

XVFB_PID=$!

export DISPLAY=:99

sleep 1

if ! kill -0 "$XVFB_PID" 2>/dev/null; then
    echo "ERROR: Xvfb failed to start"
    exit 1
fi

echo "Xvfb started successfully."

echo "Starting Fluxbox..."

fluxbox > /tmp/fluxbox.log 2>&1 &

sleep 1

echo "Starting VNC server..."

x11vnc \
    -display :99 \
    -forever \
    -shared \
    -rfbport 5900 \
    -nopw \
    > /tmp/x11vnc.log 2>&1 &

sleep 1

if ! ss -lnt | grep -q ":5900"; then
    echo "ERROR: VNC server failed to start"
    cat /tmp/x11vnc.log
    exit 1
fi

echo "VNC server started successfully."
echo "Display: $DISPLAY"
echo "VNC port: 5900"

exec "$@"