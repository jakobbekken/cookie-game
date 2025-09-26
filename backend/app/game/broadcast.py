import json
from . import state


async def broadcast(message: dict):
    data = json.dumps(message)
    for ws in list(state.connected_players.values()):
        try:
            await ws.send_text(data)
        except Exception:
            pass
