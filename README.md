# DTK-531-W2

**Project Description**

This project demonstrates a minimal end-to-end pipeline that connects remote data streams to local and connect a LLM to analyse.
Using MQTT, a publisher script simulates sensor data and sends it to a public broker. A subscriber script listens to the data, processes the received payload, and forwards it to an LLM for simple analysis. 

The goal of this project is to validate:

Remote message communication using MQTT

Integration of an LLM API to process incoming data

A working data flow from sensor data → message broker → LLM → console output

**Setup & Installation**

1. Clone the repository
git clone <your-github-repo-url>
cd <your-repo-folder>

2. Create and activate a virtual environment (Virtualenv)
python -m venv venv

Windows (PowerShell):

venv\Scripts\Activate.ps1

3. Install dependencies
pip install paho-mqtt openai python-dotenv


4. Environment variables

Create a .env file in the project root:

LITELLM_TOKEN=YOUR_TOKEN_HERE

**Example Usage**

1. Run the MQTT Subscriber 

Open a terminal, activate the virtual environment, and run:

python sub.py


You should see:

Connecting to broker...
Successfully connected to broker
Subscribed to: pythontest/sensors/xin/mysensor


The subscriber will now wait for incoming MQTT messages and process them with the LLM.

2. Run the MQTT Publisher

Open a second terminal (same project directory, virtual environment activated) and run:

python pub.py


The publisher sends simulated sensor data (temperature, humidity, timestamp) at regular intervals.

3. Expected Output

In the subscriber terminal, you should see output similar to:

Topic: pythontest/sensors/xin/mysensor
Message: {"temperature": 24.5, "humidity": 48.4, "timestamp": "..."}
Response from LLM:
<LLM-generated analysis of the sensor data>
