import os
import json
from urllib.request import urlopen
from urllib.error import URLError
from dotenv import load_dotenv


def check_configuration():
    load_dotenv()

    api_base = os.getenv("OLLAMA_API_BASE")
    model_name = os.getenv("MODEL_NAME")

    if not api_base:
        raise ValueError("OLLAMA_API_BASE is missing from .env.")

    if not model_name:
        raise ValueError("MODEL_NAME is missing from .env.")

    if not model_name.startswith("ollama_chat/"):
        raise ValueError("MODEL_NAME must start with ollama_chat/.")

    try:
        with urlopen(f"{api_base.rstrip('/')}/api/tags", timeout=5) as response:
            data = json.load(response)

    except (URLError, TimeoutError) as e:
        raise ConnectionError(
            "Cannot connect to Ollama. Make sure it is running."
        ) from e

    model = model_name.split("/", 1)[1]

    if ":" not in model:
        model += ":latest"

    available_models = [item["name"] for item in data.get("models", [])]

    if model not in available_models:
        raise ValueError(
            f"Model '{model}' is not available. " f"Run: ollama pull {model}"
        )
