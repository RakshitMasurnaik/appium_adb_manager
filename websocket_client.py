import asyncio
import threading
import websockets

class WebSocketClient:
    def __init__(self, uri, logger=None):
        self.uri = uri
        self.logger = logger or print  # fallback to print if logger is not passed

    def start(self):
        thread = threading.Thread(target=self._run_client, daemon=True)
        thread.start()

    def _run_client(self):
        asyncio.run(self._connect())

    async def _connect(self):
        try:
            async with websockets.connect(self.uri) as websocket:
                self.logger("[WS] Connected to server.")
                await websocket.send("Client connected")

                while True:
                    message = await websocket.recv()
                    self.logger(f"[WS] Message received: {message}")
        except Exception as e:
            self.logger(f"[WS ERROR] {e}")
