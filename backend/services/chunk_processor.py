import random

from services.aggregator import (
    AudioAggregator
)

aggregator = AudioAggregator()


async def process_chunk(
    chunk: bytes
):

    duration_ms = random.randint(
        150,
        500
    )

    await aggregator.add_chunk(
        chunk,
        duration_ms
    )