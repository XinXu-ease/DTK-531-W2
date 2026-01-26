import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

token = os.getenv("LITELLM_TOKEN")

client = OpenAI(
    api_key=token,
    base_url="https://litellm.oit.duke.edu/v1"
)

resp = client.responses.create(
    model="GPT 4.1 Mini",  
    input="Explain MQTT in simple terms."
)

print(resp.output_text)
