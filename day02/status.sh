#!/usr/bin/env bash

PID_FILE="./server.pid"

if [ ! -f "$PID_FILE" ]; then
    echo "PID file not found, service is not running."
    exit 2
fi

PID=$(cat "$PID_FILE")

if ! kill -0 "$PID" 2>/dev/null; then
    echo "PID file exists, but process $PID has exited(abnormal)."
    exit 1
fi

if ps -p "$PID" -o args= | grep -q "mock_server.py"; then
    echo "Status: Service is running normally, PID: $PID"
    ps -p "$PID" -o pid,args
else
    echo "Status: PID $PID exists, but it is not our mock server(PID reuse risk)."
fi