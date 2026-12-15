
import requests
import json
from config import OLLAMA_BASE_URL, OLLAMA_MODEL


def ask_ollama(messages):

    url = f"{OLLAMA_BASE_URL}/api/chat"

    payload = {
        "model": OLLAMA_MODEL,
        "messages": messages,
        "stream": True,
        "think": False,
        "options": {
            "temperature": 0.3,
            "num_predict": 700
        }
    }

    try:
        response = requests.post(
            url,
            json=payload,
            stream=True,
            timeout=600
        )

        response.raise_for_status()

        full_response = ""
        inside_think = False

        print("\n")

        for line in response.iter_lines():

            if not line:
                continue

            data = json.loads(line)

            message = data.get("message", {})

            # Ignore separate thinking field
            if message.get("thinking"):
                continue

            content = message.get("content", "")

            if content:
                full_response += content

            if data.get("done"):
                break

        # Remove any remaining thinking tags
        import re

        answer = re.sub(
            r"<think>.*?</think>",
            "",
            full_response,
            flags=re.DOTALL
        ).strip()

        answer = answer.replace("<think>", "")
        answer = answer.replace("</think>", "")

        # Display clean answer
        print(answer)

        return answer

    except requests.exceptions.ConnectionError:
        print("Error: Ollama is not running.")
        return None

    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
        return None

    except Exception as e:
        print(f"Error: {e}")
        return None
