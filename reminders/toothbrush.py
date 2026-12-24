#!/usr/bin/env python3
"""Alexa reminder to change the toothbrush head.

Scheduled every 3 months by the jobs cron container on the Pi, not by GitHub
Actions: 17:00 on the 1st of Jan/Apr/Jul/Oct, then with --repeat at 17:00 on
the 2nd-5th as a follow-up reminder. Needs $NOTIFYME_ACCESS_CODE
unless --dry-run is given.
"""

import argparse
import sys

from notify_alexa import notify

MESSAGE = "Time to change your toothbrush head."
REPEAT_MESSAGE = "Reminder: you still need to change your toothbrush head."
TITLE = "Toothbrush"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repeat", action="store_true", help="send the follow-up reminder instead of the first one")
    parser.add_argument("--dry-run", action="store_true", help="print the message instead of sending it")
    args = parser.parse_args(argv)
    return notify(REPEAT_MESSAGE if args.repeat else MESSAGE, TITLE, args.dry_run)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
