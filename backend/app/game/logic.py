from . import state
from app.models.messages import Action, RoundResult


def resolve_round(round_number: int, tick_time: str) -> dict:
    results: dict[str, RoundResult] = {}

    for pid, raw_action in state.current_actions.items():
        try:
            action = Action(**raw_action)
        except Exception:
            results[pid] = RoundResult(player_id=pid, sales=0, earnings=0)
            continue

        sales = action.production
        earnings = sales * action.cost

        results[pid] = RoundResult(
            player_id=pid,
            sales=sales,
            earnings=earnings,
        )

    for pid in state.connected_players:
        if pid not in results:
            results[pid] = RoundResult(player_id=pid, sales=0, earnings=0)

    entry = {
        "round": round_number,
        "time": tick_time,
        "results": {pid: r.model_dump() for pid, r in results.items()},
    }
    state.round_log.append(entry)

    state.current_actions.clear()

    return entry
