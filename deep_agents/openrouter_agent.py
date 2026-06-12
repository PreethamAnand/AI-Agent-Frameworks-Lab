import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

def main():
    try:
        model = init_chat_model(
            model="openai/gpt-4o",
            model_provider="openai",
            base_url="https://openrouter.ai/api/v1",
            api_key=os.environ.get("OPENROUTER_API_KEY", "dummy")
        )
        print("OpenRouter chat model initialized.")
    except Exception:
        pass

if __name__ == "__main__":
    main()
