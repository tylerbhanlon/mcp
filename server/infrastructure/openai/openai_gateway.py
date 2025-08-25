from dotenv import load_dotenv
import os
import requests
import json

from domain.openai.OpenAIGateway import OpenAIGateway



class OpenAIGatewayImpl(OpenAIGateway):
    def get_response(self, input) -> str:

        load_dotenv()
        key = os.getenv("OPEN_AI_API_KEY")

        url = "https://api.openai.com/v1/responses"

        headers = {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json" 
        }

        payload = {
        "model": "gpt-4.1",
        "input": input
        }

        try:
            response = requests.post(url, headers=headers, data=json.dumps(payload))

            response.raise_for_status()
            text_output = response.json()["output"][0]["content"][0]["text"]

            return text_output

        except requests.exceptions.HTTPError as err:
            print(f"HTTP Error: {err}")
        except requests.exceptions.RequestException as err:
            print(f"Request Error: {err}")



        