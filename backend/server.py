from fastapi import (
    FastAPI,
    WebSocket
)

from services.chunk_processor import (
    process_chunk
)

import uvicorn

app = FastAPI()


@app.websocket("/")
async def websocket_endpoint(
    websocket: WebSocket
):

    await websocket.accept()

    print(
        "Client Connected"
    )

    try:

        while True:

            data = (
                await websocket
                .receive_bytes()
            )

            await process_chunk(
                data
            )

    except Exception as e:

        print(
            f"Disconnected: {e}"
        )


if __name__ == "__main__":

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000
    )