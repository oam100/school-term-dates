#!/usr/bin/env python3
"""Alexa reminder to change the toothbrush head.

Scheduled every 3 months (17:00 on the 1st-5th of Jan/Apr/Jul/Oct) by the jobs cron
container on the Pi, not by GitHub Actions. Needs $NOTIFYME_ACCESS_CODE
unless --dry-run is given.
"""

import argparse
import sys

from notify_alexa import notify

MESSAGE = "Time to change your toothbrush head."
TITLE = "Toothbrush"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true", help="print the message instead of sending it")
    args = parser.parse_args(argv)
    return notify(MESSAGE, TITLE, args.dry_run)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
