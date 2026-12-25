"""The alarm clock explains itself."""

import os

TEXT = (
    "I did ring. You promoted me to soundtrack, danced through three "
    "snoozes in your dream, and then asked for an encore."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
