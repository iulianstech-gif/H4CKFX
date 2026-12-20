"""Command-line entry point for H4CKFX."""

import argparse
import os
import sys


BANNER = r"""
 _   _  ___   ____ _  ___  __
| | | |/ _ \ / ___| |/ / |/ /
| |_| | | | | |   | ' /| ' /
|  _  | |_| | |___| . \| . \
|_| |_|\___/ \____|_|\_\|_|\_\
"""

TOOLS = (
    ("-n", "nmap"),
    ("-m", "masscan"),
    ("-j", "john"),
    ("-h", "hashcat"),
)

BLUE = "\033[94m"
RESET = "\033[0m"


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="H4CKFX",
        description="Show the H4CKFX terminal splash screen.",
        add_help=False,
    )
    parser.add_argument("--help", action="help", help="show this help message and exit")
    parser.add_argument(
        "--no-color", action="store_true", help="disable colored output"
    )
    args = parser.parse_args()

    use_color = sys.stdout.isatty() and not args.no_color and "NO_COLOR" not in os.environ
    content = BANNER + "\n  TOOL SHORTCUTS\n"
    content += "".join(f"    {flag:<3} {name}\n" for flag, name in TOOLS)
    content += "\n  Use security tools only on systems you own or are authorized to test.\n"

    if use_color:
        content = f"{BLUE}{content}{RESET}"
    sys.stdout.write(content)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
