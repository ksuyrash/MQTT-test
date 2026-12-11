
import json

import os

from datetime import datetime

import mysql.connector

import paho.mqtt.client as mqtt

TOPIC = "classroom/ksenija_rasale/random"

def on_connect(client, userdata, flags, reason_code, properties):

 if reason_code.is_failure:

  print("MQTT connection failed:", reason_code, flush=True)

  return

 client.subscribe(TOPIC, qos=1)

 print("Subscribed to", TOPIC, flush=True)

def on_message(client, userdata, message):

 try:

  reading = json.loads(message.payload)

  timestamp = datetime.strptime(reading["measured_at"], "%Y-%m-%d %H:%M:%S")

  value = reading["value"]

  if type(value) is not int or not 0 <= value <= 100:

   raise ValueError("Expected a number from 0 to 100")

 except (ValueError, KeyError, TypeError) as error:

  print("Invalid message:", error, flush=True)

  return

 with mysql.connector.connect(host="mysql", database="iot", user="collector", password=os.environ["DB_PASSWORD"]) as connection:

  with connection.cursor() as cursor:

   cursor.execute("INSERT INTO measurements (measured_at, random_value) VALUES (%s, %s) ON DUPLICATE KEY UPDATE random_value = %s", (timestamp, value, value))

  connection.commit()

 print("Stored:", timestamp, value, flush=True)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="ksenija-collector", clean_session=False)

client.username_pw_set("sensor", os.environ["MQTT_PASSWORD"])

client.on_connect = on_connect

client.on_message = on_message

client.connect_async("mosquitto", 1883)

client.loop_forever(retry_first_connection=True)

