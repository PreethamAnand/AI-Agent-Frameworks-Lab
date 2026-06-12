import os
import uuid
from dotenv import load_dotenv
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langgraph.checkpoint.memory import InMemorySaver
from langchain.tools import tool

load_dotenv()

@tool
def dummy_tool(query: str) -> str:
    """A dummy tool."""
    return "Dummy response"

def main():
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You remember user interactions."),
        ("placeholder", "{chat_history}"),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])
    print("Agent with memory initialized.")

if __name__ == "__main__":
    main()
