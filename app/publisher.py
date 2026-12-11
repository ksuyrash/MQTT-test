
import json

import random

import time

from datetime import datetime, timezone

from pathlib import Path

from paho.mqtt import publish

broker, password = Path("publisher.conf").read_text().splitlines()

topic = "classroom/ksenija_rasale/random"

while True:

 started = time.monotonic()

 timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

 reading = {"measured_at": timestamp, "value": random.randint(0, 100)}

 try:

  publish.single(topic, json.dumps(reading), qos=1, hostname=broker, port=1883, auth={"username": "sensor", "password": password})

  print("Published:", reading, flush=True)

 except Exception as error:

  print("Publish failed:", error, flush=True)

 time.sleep(max(0, 120 - (time.monotonic() - started)))

