import asyncio, time
from . import state
from .broadcast import broadcast


async def game_loop():
    round_number = 0
    print("Waiting for game start")

    while True:
        if not state.game_running or state.game_paused:
            await asyncio.sleep(1.0)
            continue

        round_number += 1
        tick_time = time.strftime("%H:%M:%S")

        await broadcast(
            {"round": round_number, "time": tick_time, "status": "round_start"}
        )
        await asyncio.sleep(state.TICK_RATE)

        actions = {
            pid: state.current_actions.get(pid, {"message": "<no action>"})
            for pid in state.connected_players
        }

        state.round_log.append(
            {"round": round_number, "time": tick_time, "actions": actions}
        )
        print(f"[{tick_time}] Round {round_number} -> {actions}")

        await broadcast(
            {
                "round": round_number,
                "time": tick_time,
                "actions": actions,
                "status": "round_result",
            }
        )

        state.current_actions.clear()
