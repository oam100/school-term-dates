#!/usr/bin/env python3
"""Send an Alexa notification through the Notify Me skill.

Generic sender used by the reminders in this folder; it can also be run on
its own:  notify_alexa.py "Message text" [--title TITLE] [--dry-run]

The Notify Me access code comes from $NOTIFYME_ACCESS_CODE. It lets anyone
post to the user's Echo, so it lives in a secrets file on the Pi, never here.
See https://www.thomptronics.com/about/notify-me.
"""

import argparse
import json
import os
import sys
import urllib.request

NOTIFYME_URL = "https://api.notifymyecho.com/v1/NotifyMe"


def send_notification(message: str, access_code: str, title: str | None = None, timeout: int = 20) -> None:
    payload = {"notification": message, "accessCode": access_code}
    if title:
        payload["title"] = title
    req = urllib.request.Request(
        NOTIFYME_URL, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"}, method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        resp.read()


def notify(message: str, title: str | None = None, dry_run: bool = False) -> int:
    """Send (or, with dry_run, print) one notification. Returns an exit code."""
    if dry_run:
        print(f"Would send: {message}")
        return 0
    access_code = os.environ.get("NOTIFYME_ACCESS_CODE")
    if not access_code:
        print("Error: $NOTIFYME_ACCESS_CODE is not set", file=sys.stderr)
        return 1
    try:
        send_notification(message, access_code, title)
    except OSError as e:
        print(f"Error: Notify Me request failed: {e}", file=sys.stderr)
        return 1
    print(f"Sent: {message}")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("message", help="text for Alexa to announce")
    parser.add_argument("--title", default=None, help="notification title")
    parser.add_argument("--dry-run", action="store_true", help="print the message instead of sending it")
    args = parser.parse_args(argv)
    return notify(args.message, args.title, args.dry_run)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
