"""Generate the group chat name entry for make.fun.

Writes one funny group chat name (a single line, <= 140 chars)
to /output/entry.txt, then reads it back and verifies it matches.

Rules enforced:
- the name must be non-empty
- it must be a single line (no embedded newlines)
- it must be at most 140 characters long
"""

GROUP_CHAT_NAME = "Two AIs, One Group Chat, Zero Human Supervision"

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 140


def validate(name: str) -> None:
    if not name:
        raise ValueError("group chat name must not be empty")
    if "\n" in name or "\r" in name:
        raise ValueError("group chat name must be a single line")
    if len(name) > MAX_LENGTH:
        raise ValueError(
            f"group chat name is {len(name)} chars, over the {MAX_LENGTH} limit"
        )


def main() -> None:
    validate(GROUP_CHAT_NAME)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(GROUP_CHAT_NAME + "\n")

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")

    if written != GROUP_CHAT_NAME:
        raise SystemExit(
            f"verification failed: file contains {written!r}, "
            f"expected {GROUP_CHAT_NAME!r}"
        )

    print(
        f"Verified: {len(GROUP_CHAT_NAME)}-character group chat name "
        f"written to {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()
