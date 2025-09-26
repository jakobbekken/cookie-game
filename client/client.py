import asyncio
import websockets
import json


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


asyncio.run(play_game("alice"))
