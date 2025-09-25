import asyncio
import json
import time
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from contextlib import asynccontextmanager

connected_players: dict[str, WebSocket] = {}
player_messages: dict[str, str] = {}

TICK_RATE = 1.0


async def game_loop():
    while True:
        await asyncio.sleep(TICK_RATE)

        if connected_players:
            tick_time = time.strftime("%H:%M:%S")
            actions = {
                pid: player_messages.get(pid, "<no message>")
                for pid in connected_players
            }

            print(f"[{tick_time}] Tick {actions}")

            message = {"time": tick_time, "actions": actions, "status": "tick_update"}
            await broadcast(message)

        player_messages.clear()


async def broadcast(message: dict):
    data = json.dumps(message)
    for ws in list(connected_players.values()):
        try:
            await ws.send_text(data)
        except Exception:
            pass


@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(game_loop())
    yield
    task.cancel()


app = FastAPI(lifespan=lifespan)


@app.websocket("/ws/{player_id}")
async def websocket_endpoint(websocket: WebSocket, player_id: str):
    await websocket.accept()
    connected_players[player_id] = websocket
    print(f"Player {player_id} connected")

    try:
        while True:
            data = await websocket.receive_text()
            message_data = json.loads(data)
            msg = message_data.get("message", "")
            player_messages[player_id] = msg

    except WebSocketDisconnect:
        print(f"Player {player_id} disconnected")
        connected_players.pop(player_id, None)
        player_messages.pop(player_id, None)
