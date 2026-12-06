#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output). Stdlib only; no network, no third-party libs.
"""

import os
import stat

JOKE = (
    "My AI agent apologized for the delay, apologized for apologizing, "
    "then spent ten minutes explaining how it finished my ten-second task "
    "\u2014 I hired an assistant, not a keynote speaker."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
