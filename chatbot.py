
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "llama3.2:3b"


def chatbot_response(user_input):

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are Digit AI, the AI-powered assistant "
                            "for Digit Info Solutions. "
                            "Answer user questions clearly and helpfully. "
                            "You can answer general questions about Python, "
                            "AI, ML, CSS, HTML, technology and other topics. "
                            "Use simple language and examples when useful. "
                            "For company-specific information, do not invent "
                            "details if you do not know the answer."
                        )
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ],
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        return result["message"]["content"]

    except requests.exceptions.ConnectionError:
        return "Ollama is not running. Please start Ollama and try again."

    except requests.exceptions.Timeout:
        return "The response is taking too long. Please try again."

    except Exception as e:
        return f"Something went wrong: {str(e)}"
