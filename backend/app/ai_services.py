import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3"

def generate_response(prompt):

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": True
    }

    response = requests.post(OLLAMA_URL,json = payload,stream=True)

    


    try:
        for line in response.iter_lines():

            if line:
                data = json.loads(line.decode("utf-8"))

                token = data.get("response", "")
                
                yield token

                
    except Exception as e:
        return f"AI error: {str(e)}"
