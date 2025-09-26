from fastapi import WebSocket

connected_players: dict[str, WebSocket] = {}
current_actions: dict[str, dict] = {}
round_log: list[dict] = []

TICK_RATE: float = 1
game_paused: bool = False
game_running: bool = False
