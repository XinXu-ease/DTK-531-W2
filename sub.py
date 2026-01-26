# subscriber.py
import os
import paho.mqtt.client as mqtt
import time
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
# LLM 
TOKEN = os.getenv("LITELLM_TOKEN")
BASE_URL = "https://litellm.oit.duke.edu/v1"
MODEL = "GPT 4.1 Mini"

if not TOKEN:
    raise RuntimeError("Missing LITELLM_TOKEN. Put it in .env and ensure .env is not committed.")

llm_client = OpenAI(api_key=TOKEN, base_url=BASE_URL)

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Successfully connected to broker")
        # Subscribe to topic
        client.subscribe("pythontest/sensors/xin/mysensor")
    else:
        print(f"Connection failed with code {rc}")

def on_message(client, userdata, msg): #msg is an object with topic and payload attributes
    payload_text = msg.payload.decode()
    prompt = f"Generate an analysis of this sensor data:\n{payload_text}"
    resp = llm_client.responses.create(
        model=MODEL,
        input=prompt
    )
    print(f"Topic: {msg.topic}, Message: {payload_text}")
    print(f"Response from LLM: {resp.output_text}")

# Create subscriber client
subscriber = mqtt.Client()
subscriber.on_connect = on_connect
subscriber.on_message = on_message


# Connect to public broker
print("Connecting to broker...")
subscriber.connect("test.mosquitto.org", 1883, 60) # "test.mosquitto.org"is a public test bocker

# Start the subscriber loop
subscriber.loop_start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Stopping subscriber...")
    subscriber.loop_stop()
    subscriber.disconnect()
