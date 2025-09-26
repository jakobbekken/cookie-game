import asyncio
import websockets
import json
import argparse


async def play_game(player_id: str):
    uri = f"ws://localhost:8000/ws/{player_id}"
    async with websockets.connect(uri) as websocket:
        print(f"Connected as {player_id}")

        while True:
            try:
                data = await websocket.recv()
                msg = json.loads(data)
                print("Server:", msg)

                if msg.get("status") == "round_start":
                    production = 4000
                    cost = 20

                    action = {"production": production, "cost": cost}
                    await websocket.send(json.dumps(action))
                    print(f"Sent action: {action}")

            except websockets.exceptions.ConnectionClosed:
                print("Connection closed")
                break


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("player_id")
    args = parser.parse_args()

    asyncio.run(play_game(args.player_id))