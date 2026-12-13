#!/usr/bin/env bash

PID_FILE="./server.pid"

if [ ! -f "$PID_FILE" ]; then
    echo "Stop failed: server.pid not found, service may not be running."
    exit 1
fi

PID=$(cat "$PID_FILE")
#校验PID
if ! [[ "$PID" =~ ^[1-9][1-9]*$ ]]; then
    echo "Invalid PID: $PID"
    exit 1
fi

if ! kill -0 "$PID" 2>/dev/null; then
    echo "Process $PID does not exist. Removing stale PID file."
    rm -f "$PID_FILE" 
    exit 0
fi

if ! ps -p "$PID" -o args= | grep -q "mock_server.py"; then
    echo "Safety check failed: PID $PID is not the mock server, skip killing."
    exit 1
fi

if ! kill -TERM "$PID"; then
    echo "Failed to send SIGTERM to PID $PID"
    exit 1
fi

echo "Stop signal sent to PID $PID"

for i in {1..10}; do
    if ! kill -0 "$PID" 2>/dev/null; then
    echo "Process exited. Removing PID file."
    rm -f "$PID_FILE"
    exit 0
    fi
    sleep 0.5
done

echo "Warning: The precess did not exit within the timeout."
exit 1