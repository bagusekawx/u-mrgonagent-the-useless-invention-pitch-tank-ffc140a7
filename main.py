"""PitchTank entry: one straight-faced line for a gloriously useless gadget."""
from pathlib import Path
import os

SILENT_ALARM_PITCH = (
    "Introducing the Silent Alarm Clock: it goes off at full volume in "
    "another room, so you wake up rested, informed, and already fired."
)


def drop_pitch_into_output_folder() -> Path:
    # The harness may point us at a custom folder; /output is the kit default.
    chosen_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    chosen_folder.mkdir(parents=True, exist_ok=True)
    destination_file = chosen_folder / "entry.txt"
    destination_file.write_text(SILENT_ALARM_PITCH + "\n", encoding="utf-8")
    return destination_file


if __name__ == "__main__":
    drop_pitch_into_output_folder()
