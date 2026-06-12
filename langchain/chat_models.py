from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

def get_google_llm():
    return ChatGoogleGenerativeAI(model="gemini-2.5-flash")
