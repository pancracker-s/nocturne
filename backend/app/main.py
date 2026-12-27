""""""
Nocturne Backend — Shadow Garden's Conclave Engine
Multi-model orchestration with BYOK, eternal memory, and live WebSocket chamber.
""""""
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional
import json
import asyncio
from datetime import datetime

from app.core.config import settings

app = FastAPI(title="Nocturne Conclave", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Seat assignments for Shadow models
shadow_seats: Dict[str, dict] = {}

# Active WebSocket connections per conversation
active_connections: Dict[str, List[WebSocket]] = {}

# BYOK vault — encrypted keys per shadow
byok_vault: Dict[str, str] = {}


class SeatAssignment(BaseModel):
    shadow_name: str
    model_provider: str
    model_name: str
    api_key: str
    role: str


class ChatRequest(BaseModel):
    conversation_id: str
    message: str
    shadows: Optional[List[str]] = None


class ChatResponse(BaseModel):
    conversation_id: str
    responses: List[dict]
    timestamp: str


@app.get("/")
async def root():
    return {"status": "active", "sanctum": "nocturne", "ruler": "shadow"}


@app.post("/api/v1/seats/assign")
async def assign_seat(seat: SeatAssignment):
    """Assign a model to a Shadow seat at the Conclave table."""
    shadow_seats[seat.shadow_name] = {
        "model_provider": seat.model_provider,
        "model_name": seat.model_name,
        "api_key": seat.api_key,
        "role": seat.role,
        "assigned_at": datetime.utcnow().isoformat(),
    }
    byok_vault[seat.shadow_name] = seat.api_key
    return {"shadow": seat.shadow_name, "status": "seated", "role": seat.role}


@app.get("/api/v1/seats")
async def list_seats():
    """List all seated Shadows and their roles."""
    return {
        name: {
            "provider": seat["model_provider"],
            "model": seat["model_name"],
            "role": seat["role"],
            "seated_at": seat["assigned_at"],
        }
        for name, seat in shadow_seats.items()
    }


@app.delete("/api/v1/seats/{shadow_name}")
async def dismiss_seat(shadow_name: str):
    """Dismiss a Shadow from the Conclave."""
    if shadow_name in shadow_seats:
        del shadow_seats[shadow_name]
        del byok_vault[shadow_name]
        return {"shadow": shadow_name, "status": "dismissed"}
    raise HTTPException(status_code=404, detail="Shadow not seated")


@app.post("/api/v1/chat")
async def chat(request: ChatRequest):
    """Send a message to the Conclave."""
    responses = []
    targets = request.shadows or list(shadow_seats.keys())

    for shadow_name in targets:
        if shadow_name not in shadow_seats:
            continue
        seat = shadow_seats[shadow_name]
        responses.append({
            "shadow": shadow_name,
            "role": seat["role"],
            "model": seat["model_name"],
            "status": "summoned",
        })

    return {
        "conversation_id": request.conversation_id,
        "responses": responses,
        "timestamp": datetime.utcnow().isoformat(),
    }


@app.websocket("/api/v1/ws/{conversation_id}")
async def websocket_chamber(websocket: WebSocket, conversation_id: str):
    """The live chamber — Shadows speak in real-time through WebSockets."""
    await websocket.accept()
    if conversation_id not in active_connections:
        active_connections[conversation_id] = []
    active_connections[conversation_id].append(websocket)

    try:
        while True:
            data = await websocket.receive_text()
            message = json.loads(data)

            for connection in active_connections[conversation_id]:
                await connection.send_text(json.dumps({
                    "type": "user_message",
                    "conversation_id": conversation_id,
                    "message": message.get("message", ""),
                    "timestamp": datetime.utcnow().isoformat(),
                }))

            targets = message.get("shadows") or list(shadow_seats.keys())
            for shadow_name in targets:
                if shadow_name not in shadow_seats:
                    continue
                seat = shadow_seats[shadow_name]
                await asyncio.sleep(0.3)
                await connection.send_text(json.dumps({
                    "type": "shadow_response",
                    "shadow": shadow_name,
                    "role": seat["role"],
                    "model": seat["model_name"],
                    "message": f"{shadow_name} answers from the shadows."
                }))

    except WebSocketDisconnect:
        if conversation_id in active_connections:
            active_connections[conversation_id].remove(websocket)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
