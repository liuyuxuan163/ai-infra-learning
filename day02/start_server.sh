#!/usr/bin/env bash

PID_FILE="./server.pid"
LOG_FILE="./server.log"
SERVER_PY="../day01/mock_server.py"

#判断PID是否存在
if [ -f "$PID_FILE" ] ; then
    PID=$(cat "$PID_FILE")
    #判断进程是否存在
    if kill -0 "$PID" 2>/dev/null; then
        #校验命令行参数，防止PID复用
        if ps -p "$PID" -o args= | grep -q "mock_server.py"; then
            echo "The server is already running, PID=$PID. Duplicate start is not allowed."
            exit 1
        else
            echo "PID file is exists, but the PID does not belong to mock_server. Cleaning stale PID file."
            rm -f "$PID_FILE"
        fi
    else
        echo "PID file exists, but the process has exited. Cleaning stale PID file."
        rm -f "$PID_FILE"
    fi
fi

#启动服务，-u 无缓冲输出，nohup + & 后台运行
nohup python3 -u "$SERVER_PY" > "$LOG_FILE" 2>&1 &
PID=$!
echo "$PID" > server.pid
echo "Server started successfully, PID: $PID, log file: $LOG_FILE"

