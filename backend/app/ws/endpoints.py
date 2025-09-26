import json
from fastapi import WebSocket, WebSocketDisconnect, APIRouter
from app.game import state

router = APIRouter()


@router.websocket("/ws/{player_id}")
async def websocket_endpoint(websocket: WebSocket, player_id: str):
    await websocket.accept()
    state.connected_players[player_id] = websocket
    print(f"Player {player_id} connected")

    try:
        while True:
            data = await websocket.receive_text()
            message_data = json.loads(data)
            state.current_actions[player_id] = message_data
    except WebSocketDisconnect:
        print(f"Player {player_id} disconnected")
        state.connected_players.pop(player_id, None)
        state.current_actions.pop(player_id, None)
