from fastapi import APIRouter
from fastapi.responses import JSONResponse
from app.game import state

router = APIRouter()


@router.post("/start")
async def start_game():
    state.game_running = True
    return {"status": "started"}


@router.post("/pause")
async def pause_game():
    state.game_paused = True
    return {"status": "paused"}


@router.post("/resume")
async def resume_game():
    state.game_paused = False
    return {"status": "running"}


@router.get("/status")
async def game_status():
    return {
        "paused": state.game_paused,
        "connected_players": list(state.connected_players.keys()),
        "rounds_played": len(state.round_log),
    }


@router.get("/round_log")
async def get_round_log():
    return JSONResponse(content=state.round_log)
