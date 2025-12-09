import asyncio
import re
import pandas as pd
from collections import deque
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict

# --- Configuration ---
MAX_LOG_ENTRIES = 1000  # Maximum number of log entries to keep in memory

# --- FastAPI App Initialization ---
app = FastAPI()

# --- CORS Middleware ---
# Allow all origins for simplicity in this demo project
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- In-Memory Data Storage ---
# Use a deque for efficient appends and pops from both ends
log_entries = deque(maxlen=MAX_LOG_ENTRIES)

# Regular expression to parse a common log format
log_pattern = re.compile(
    r'(?P<ip>[\d\.]+) - - \[(?P<timestamp>.*?)\] "(?P<request>.*?)" (?P<status>\d{3}) (?P<size>\d+)'
)

# --- Pydantic Models ---
class LogEntry(BaseModel):
    log: str

class AnalyticsData(BaseModel):
    top_ips: Dict[str, int]
    status_codes: Dict[str, int]
    top_urls: Dict[str, int]

# --- WebSocket Connection Manager ---
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, data: dict):
        for connection in self.active_connections:
            await connection.send_json(data)

manager = ConnectionManager()

# --- Data Processing Logic ---
def process_logs() -> dict:
    """Analyzes the logs stored in memory and returns aggregated data."""
    if not log_entries:
        return {"top_ips": {}, "status_codes": {}, "top_urls": {}}

    df = pd.DataFrame(list(log_entries))
    
    # Top IPs
    top_ips = df['ip'].value_counts().nlargest(5).to_dict()

    # Status Codes
    status_codes = df['status'].astype(str).value_counts().to_dict()

    # Top URLs
    # Extracting the URL path from the full request string
    df['url'] = df['request'].apply(lambda x: x.split(' ')[1] if len(x.split(' ')) > 1 else '')
    top_urls = df['url'].value_counts().nlargest(10).to_dict()

    return {
        "top_ips": top_ips,
        "status_codes": status_codes,
        "top_urls": top_urls,
    }

# --- API Endpoints ---
@app.post("/log")
async def receive_log(log_entry: LogEntry):
    """Receives a single log entry, parses it, and stores it."""
    match = log_pattern.match(log_entry.log)
    if match:
        log_data = match.groupdict()
        log_entries.append(log_data)
        
        # Process and broadcast analytics on each new log
        analytics = process_logs()
        await manager.broadcast(analytics)
        
        return {"status": "log received"}
    return {"status": "log format error"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for clients to receive real-time analytics."""
    await manager.connect(websocket)
    try:
        # Send initial data on connect
        analytics = process_logs()
        await websocket.send_json(analytics)
        
        while True:
            # Keep the connection alive
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
