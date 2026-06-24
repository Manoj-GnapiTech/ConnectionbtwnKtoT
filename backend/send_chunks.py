import asyncio
import os

import websockets

SERVER_URL = (
    "ws://localhost:8000/"
)


async def send_chunks():

    async with websockets.connect(
        SERVER_URL
    ) as ws:

        print(
            "Connected To Server"
        )

        while True:

            chunk = os.urandom(
                8000
            )

            await ws.send(
                chunk
            )

            await asyncio.sleep(
                0.25
            )


asyncio.run(
    send_chunks()
)