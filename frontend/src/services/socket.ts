let socket: WebSocket;

export const connectSocket = () => {

  socket = new WebSocket(
    "ws://localhost:5000"
  );

  socket.onopen = () => {
    console.log("Connected");
  };

  socket.onclose = () => {
    console.log("Disconnected");
  };

  socket.onerror = (err) => {
    console.log(`Disconnected: ${err}`);
  };

};

export const sendAudio = (
  audio: ArrayBuffer
) => {

  if (
    socket.readyState ===
    WebSocket.OPEN
  ) {

    socket.send(audio);

  }
};