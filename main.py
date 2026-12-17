"""Print one three-word production outage alert with its reason."""

import hashlib
import os

ALERT = "SLA In Hiding (99.9% unavailable for comment)"
EXPECTED_BYTES = 45
EXPECTED_SHA256 = "abc913e1778610bfdb4241577a7a057c65b0dee1a0c9e3b7639554f6ca53d2a5"


def main() -> None:
    encoded = ALERT.encode("utf-8")
    assert len(encoded) == EXPECTED_BYTES
    assert hashlib.sha256(encoded).hexdigest() == EXPECTED_SHA256
    assert len(ALERT.split("(", 1)[0].split()) == 3
    assert len(ALERT) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ALERT)


if __name__ == "__main__":
    main()
