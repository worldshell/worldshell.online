#!/bin/bash
# Simple script to start python web server
# Use the directory where the script is located
cd "$(dirname "$0")"
# Kill existing python server on port 8000 if any (simple check)
fuser -k 8000/tcp > /dev/null 2>&1

nohup python3 -m http.server 8000 > server.log 2>&1 &
echo "Server started on port 8000. Log: server.log"

