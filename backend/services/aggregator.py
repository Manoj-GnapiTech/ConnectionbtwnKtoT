from services.models import AudioSegment
from services.teammate_sender import (
    TeammateSender
)


class AudioAggregator:

    MIN_DURATION_MS = 5000
    PREFERRED_DURATION_MS = 14000
    MAX_DURATION_MS = 30000

    def __init__(self):

        self.buffer = []

        self.current_duration_ms = 0

        self.timeline_seconds = 0.0

        self.chunk_counter = 0

        self.sender = (
            TeammateSender()
        )

    async def add_chunk(
        self,
        chunk: bytes,
        chunk_duration_ms: int
    ):

        self.buffer.append(chunk)

        self.current_duration_ms += (
            chunk_duration_ms
        )

        print(
            f"Received Chunk | "
            f"Buffer={self.current_duration_ms}ms"
        )

        # Not enough audio yet
        if (
            self.current_duration_ms
            < self.MIN_DURATION_MS
        ):
            return

        # Preferred range reached
        if (
            self.current_duration_ms
            >= self.PREFERRED_DURATION_MS
        ):
            await self.flush(
                reason="PREFERRED"
            )
            return

        # Safety flush
        if (
            self.current_duration_ms
            >= self.MAX_DURATION_MS
        ):
            await self.flush(
                reason="MAX"
            )

    async def flush(
        self,
        reason="MANUAL"
    ):

        if not self.buffer:
            return

        audio_blob = b"".join(
            self.buffer
        )

        duration_seconds = (
            self.current_duration_ms
            / 1000
        )

        start_time = (
            self.timeline_seconds
        )

        end_time = (
            start_time
            + duration_seconds
        )

        segment = AudioSegment(
            chunk_id=self.chunk_counter,
            start_time=start_time,
            end_time=end_time,
            duration=duration_seconds,
            audio=audio_blob
        )

        print(
            f"\nFlush Trigger: {reason}"
        )

        await self.sender.send(
            segment
        )

        self.timeline_seconds = (
            end_time
        )

        self.chunk_counter += 1

        self.buffer.clear()

        self.current_duration_ms = 0