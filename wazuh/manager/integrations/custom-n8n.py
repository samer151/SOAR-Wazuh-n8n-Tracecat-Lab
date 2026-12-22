#!/usr/bin/env python3
"""Forward Wazuh alerts to the n8n SOAR webhook."""

import json
import os
import sys
from datetime import datetime

import requests

WAZUH_PATH = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
LOG_FILE = os.path.join(WAZUH_PATH, "logs", "integrations.log")


def log(message):
    with open(LOG_FILE, "a") as output:
        output.write(
            f"{datetime.now().isoformat(timespec='seconds')} "
            f"custom-n8n: {message}\n"
        )


def main(args):
    if len(args) < 4:
        log("ERROR: expected alert_file, api_key, hook_url")
        return 2

    alert_file, _api_key, hook_url = args[1:4]

    try:
        with open(alert_file, "r") as source:
            alert = json.load(source)

        response = requests.post(
            hook_url,
            json=alert,
            headers={"Content-Type": "application/json"},
            timeout=15,
        )

        log(
            f"alert_id={alert.get('id', 'unknown')} "
            f"rule_id={alert.get('rule', {}).get('id', 'unknown')} "
            f"HTTP={response.status_code}"
        )

        response.raise_for_status()
        return 0

    except requests.RequestException as error:
        log(f"ERROR: webhook request failed: {error}")
        return 1
    except (OSError, ValueError, TypeError) as error:
        log(f"ERROR: could not process alert: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
