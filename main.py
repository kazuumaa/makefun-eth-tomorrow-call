"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the single sharpest call on ETH for the next trading day to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt), enforcing the
bounty gate: UTF-8 text of 1-240 characters, not only whitespace.

The call, invented for Dec 10, 2026: ETH is trading near $1,433 after
bouncing about 15% off the weekend low of $1,247, and the Federal
Reserve announces its rate decision on Dec 9. The call is long: the
Fed decision sparks a risk-on bid that carries ETH back above $1,500
tomorrow. The invalidation level is $1,407, the Dec 8 session low:
losing it kills the bounce thesis, so it genuinely proves the call
wrong if reached. One direction, one checkable catalyst, one exact
price, two sentences.
"""

import os

# The call: direction (rallies / long), one specific checkable catalyst
# (the Fed's Dec 9 rate decision), one exact invalidation price ($1,407).
CALL = (
    "ETH rallies tomorrow as the Fed's rate decision sparks a risk-on "
    "bid, pushing ETH back above $1,500. "
    "Call dead if ETH trades below $1,407."
)

MIN_LEN = 1
MAX_LEN = 240


def build_call() -> str:
    call = CALL.strip()
    if not (MIN_LEN <= len(call) <= MAX_LEN):
        raise ValueError(
            f"call is {len(call)} characters, must be {MIN_LEN}-{MAX_LEN}"
        )
    if not call.strip():
        raise ValueError("call must not be only whitespace")
    sentences = [s for s in call.split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError("call must be one or two sentences")
    if "$1,407" not in call:
        raise ValueError("call must name the exact invalidation price")
    return call


def main() -> None:
    call = build_call()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(call)
    # Round-trip check: what landed on disk must be exactly the gated call.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != call:
        raise ValueError("round-trip mismatch: file differs from the call")
    print(f"wrote {len(call)} characters to {out_path}")


if __name__ == "__main__":
    main()
