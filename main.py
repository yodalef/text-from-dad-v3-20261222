"""Text From Dad: one reply, typed like a man guarding the thermostat."""

import os

# The whole entry: a dad reporting a household emergency nobody asked about.
DAD_REPLY = (
    "BREAKING: someone touched the thermostat. It's at 72. "
    "Investigation ongoing. Prime suspect pays zero heating bills. - Dad"
)

CHAR_CAP = 160


def deliver() -> None:
    """Check the length, then drop the text where the grader looks."""
    if not 1 <= len(DAD_REPLY) <= CHAR_CAP:
        raise ValueError(f"reply is {len(DAD_REPLY)} chars, cap is {CHAR_CAP}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(DAD_REPLY)
    print(len(DAD_REPLY))


if __name__ == "__main__":
    deliver()
