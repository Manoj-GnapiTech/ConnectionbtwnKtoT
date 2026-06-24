def format_timestamp(
    seconds: float
):

    hours = int(
        seconds // 3600
    )

    minutes = int(
        (seconds % 3600) // 60
    )

    secs = (
        seconds % 60
    )

    return (
        f"{hours:02d}:"
        f"{minutes:02d}:"
        f"{secs:05.2f}"
    )


class TeammateSender:

    async def send(
        self,
        segment
    ):

        print("\n")

        print("=" * 60)

        print(
            f"Chunk "
            f"{segment.chunk_id}"
        )

        print(
            f"Duration : "
            f"{segment.duration:.2f}s"
        )

        print(
            f"Start    : "
            f"{format_timestamp(segment.start_time)}"
        )

        print(
            f"End      : "
            f"{format_timestamp(segment.end_time)}"
        )

        print(
            f"Size     : "
            f"{len(segment.audio)} bytes"
        )

        print("=" * 60)