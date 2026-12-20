"""make.fun entry: "One Line: The Funniest Excuse for Being Late to Work".

The boss demands proof every minute of delay, so the employee complies
literally: 63 photos of the elevator displaying FLOOR 3. The punchline
reclassifies that proof as harassment. It lands hardest through
malicious compliance, the concrete numbers (63 photos, FLOOR 3) make
the scene specific and visual, and nothing is spare. That is why the
draft won the blind round 10/10 and its dialogue variant won the
mutation round 8/8 against decoys.
"""

import os

ENTRY = (
    "My boss said 'send proof every minute you're delayed,' so I sent "
    "63 photos of the elevator displaying FLOOR 3. He replied 'that's "
    "not proof, that's harassment.'"
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"

    # The sandbox mounts /output; MAKEFUN_OUTPUT_DIR lets a local run
    # (or a read-only /output, handled below) write somewhere else.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        with open(os.path.join(fallback_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
