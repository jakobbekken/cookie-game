import asyncio, time
from . import state
from .broadcast import broadcast
from .logic import resolve_round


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

        round_entry = resolve_round(round_number, tick_time)

        print(f"[{tick_time}] Round {round_number} -> {round_entry['results']}")

        await broadcast(
            {
                "round": round_number,
                "time": tick_time,
                "results": round_entry["results"],
                "status": "round_result",
            }
        )

        state.current_actions.clear()
