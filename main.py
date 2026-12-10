from pathlib import Path

SPOKEN_LINE = '"I am not asleep, I am just resting my eyes,"'
SCENE_DESCRIPTION = (
    "she says from the sofa every night at 9:40, remote in hand, "
    "snoring through the news she insists she is watching."
)


def build_entry_text() -> str:
    return " ".join((SPOKEN_LINE, SCENE_DESCRIPTION))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
