import asyncio
import websockets
import json

player_name = "player_1"


async def send_messages():
    uri = f"ws://localhost:8000/ws/{player_name}"
    async with websockets.connect(uri) as websocket:
        counter = 1
        while True:
            msg = {"message": f"Hello #{counter}"}
            await websocket.send(json.dumps(msg))
            reply = await websocket.recv()
            print("Server replied:", reply)
            counter += 1


asyncio.run(send_messages())
