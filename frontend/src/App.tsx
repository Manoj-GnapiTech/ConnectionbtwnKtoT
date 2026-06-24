import { useEffect, useState } from "react";
import { connectSocket } from "./services/socket";
import { startRecording, stopRecording } from "./services/recorder";
import "./App.css";

function App() {
  const [isRecording, setIsRecording] = useState(false);

  useEffect(() => {
    connectSocket();
  }, []);

  const handleToggleRecord = () => {
    if (isRecording) {
      stopRecording();
      setIsRecording(false);
    } else {
      startRecording();
      setIsRecording(true);
    }
  };

  return (
    <div className="app-container">
      <div className="background-gradient"></div>
      
      <main className="main-card">
        <header className="header">
          <div className="status-badge">
            <span className={`status-dot ${isRecording ? "recording" : ""}`}></span>
            {isRecording ? "Live Streaming" : "Ready to Record"}
          </div>
          <h1 className="title">Vocalize</h1>
          <p className="subtitle">AI-Powered Audio Streaming</p>
        </header>

        <div className="record-container">
          <div className={`ring-container ${isRecording ? "animate" : ""}`}>
            <div className="ring ring1"></div>
            <div className="ring ring2"></div>
            <div className="ring ring3"></div>
            
            <button 
              className={`record-btn ${isRecording ? "recording" : ""}`}
              onClick={handleToggleRecord}
              aria-label={isRecording ? "Stop Recording" : "Start Recording"}
            >
              <svg 
                xmlns="http://www.w3.org/2000/svg" 
                viewBox="0 0 24 24" 
                fill="none" 
                stroke="currentColor" 
                strokeWidth="2" 
                strokeLinecap="round" 
                strokeLinejoin="round" 
                className="mic-icon"
              >
                {isRecording ? (
                  <rect x="6" y="6" width="12" height="12" rx="2" ry="2" />
                ) : (
                  <>
                    <path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z" />
                    <path d="M19 10v2a7 7 0 0 1-14 0v-2" />
                    <line x1="12" x2="12" y1="19" y2="22" />
                  </>
                )}
              </svg>
            </button>
          </div>
        </div>

        <footer className="footer">
          <p>{isRecording ? "Tap to stop the stream" : "Tap the microphone to begin"}</p>
        </footer>
      </main>
    </div>
  );
}

export default App;