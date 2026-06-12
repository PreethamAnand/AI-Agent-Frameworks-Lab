import os
from dotenv import load_dotenv

load_dotenv()

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

def main():
    print("Initializing DeepAgent with Weather Tool...")

if __name__ == "__main__":
    main()
