from dataclasses import dataclass


@dataclass
class AudioSegment:
    chunk_id: int
    start_time: float
    end_time: float
    duration: float
    audio: bytes