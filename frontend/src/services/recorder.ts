import { sendAudio } from "./socket";

let recorder: MediaRecorder;

export const startRecording = async () => {

  const stream =
    await navigator.mediaDevices.getUserMedia({
      audio: true
    });

  recorder = new MediaRecorder(stream);

  recorder.ondataavailable = async (event) => {

    const buffer =
      await event.data.arrayBuffer();

    console.log(
      "Sending:",
      buffer.byteLength,
      "bytes"
    );

    sendAudio(buffer);
  };

  recorder.start(500);

  console.log("Recording Started");
};

export const stopRecording = () => {

  if (
    recorder &&
    recorder.state !== "inactive"
  ) {
    recorder.stop();
  }

  console.log("Recording Stopped");
};