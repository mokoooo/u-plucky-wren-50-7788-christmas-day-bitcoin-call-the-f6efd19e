"""Christmas Day Bitcoin Call entry.

Writes a fixed, pre-written Bitcoin outlook to entry.txt in the output
directory. Standard library only. No network access, no reads outside
this repository, no randomness, no timestamps: running twice produces
byte-identical output.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades near $46,900 on Dec 7 after a washout: it closed near "
    "$58,900 on Dec 3, then $52,800 on Dec 4 and $45,400 on Dec 5, breaking "
    "below $42,000 \u2014 its lowest since January 2024 and about 63% below "
    "the $126,080 all-time high. The trigger was quantum-computing fear, "
    "which Yahoo Finance called a 'crisis of confidence' on Dec 4. Panic "
    "fed outflows: US spot ETFs lost $715.61M on Dec 3, the largest since "
    "May, after $314.4M Dec 1. Kalshi puts $45,000\u2013$50,000 most likely "
    "for year-end; with no fresh shock, selling should fade into "
    "Christmas. Call: "
    "$48,000 on Christmas Day (December 25), range $42,000\u2013$54,000, "
    "confidence 55%. Assumption: quantum fear stays a narrative, not a "
    "proven break. Wrong if a credible quantum breakthrough or another "
    "$700M-plus ETF outflow day hits before Dec 25."
)


def _output_dir() -> str:
    requested = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(requested, exist_ok=True)
        probe = os.path.join(requested, ".write_test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return requested
    except OSError:
        fallback = "./output"
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main() -> None:
    out_dir = _output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT)
    # The grader reads outputs as a different user than the entry process,
    # so the output must be world-readable regardless of the umask.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
