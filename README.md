# AI Agent Frameworks Lab 🧪

![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![Framework](https://img.shields.io/badge/framework-LangChain%20%7C%20AutoGen%20%7C%20DeepAgents-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Build](https://img.shields.io/badge/build-passing-brightgreen.svg)

## 📖 Project Overview
The **AI Agent Frameworks Lab** is a specialized repository designed for the empirical study and implementation of various autonomous agent architectures. It provides a standardized environment to test and compare different frameworks (LangChain, AutoGen, DeepAgents) on their tool-calling precision, memory retention, and orchestration logic.

## 🚀 Problem Statement
As LLM applications transition from single-turn prompts to autonomous agents, developers face a fragmented ecosystem of frameworks. This repository solves the complexity of framework selection by providing production-grade, modular implementations that allow engineers to benchmark performance and developer ergonomics across the leading agentic libraries.

## ✨ Features
- **LangChain Core Implementation**: Tool-calling agents with `InMemorySaver` for thread-safe state management.
- **AutoGen Multi-Agent Chat**: Implementation of conversational patterns where agents collaborate autonomously.
- **DeepAgents Lightweight Wrapper**: Integration with OpenRouter for high-performance model switching.
- **Common Utility Layer**: Unified configuration management for API endpoints and model parameters.

## 📂 Folder Structure
```text
AI-Agent-Frameworks-Lab/
├── autogen/
│   ├── direct_model_call.py   # Baseline model interactions
│   ├── multi_agent_chat.py    # Collaboration logic
│   └── common.py              # Configuration helpers
├── langchain/
│   ├── basic_agent.py         # Standard ReAct pattern
│   ├── memory_agent.py        # Persistence implementations
│   ├── tool_calling.py        # Custom tool definitions
│   └── chat_models.py         # Factory for model instantiation
├── deep_agents/
│   ├── weather_agent.py       # Practical tool usage
│   ├── research_agent.py      # Multi-step reasoning
│   └── openrouter_agent.py    # Vendor-agnostic LLM access
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 🛠️ Technologies Used
- **Languages**: Python 3.11+
- **Frameworks**: LangChain, LangGraph, AutoGen, DeepAgents.
- **Models**: GPT-4o, Gemini 2.0 Flash, OpenRouter API.

## 🔧 Installation Steps
1. **Clone the Repo**:
   ```bash
   git clone https://github.com/user/AI-Agent-Frameworks-Lab.git
   cd AI-Agent-Frameworks-Lab
   ```
2. **Setup Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # Windows: venv\Scripts\activate
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Environment Variables**:
   ```bash
   cp .env.example .env
   # Add your OPENAI_API_KEY, GEMINI_API_KEY, etc.
   ```

## 📋 Example Usage
To run the LangChain ReAct agent:
```bash
python langchain/basic_agent.py
```

## 🏗️ Architecture Explanation
The repository follows a **Modular Provider Pattern**. Each framework (LangChain, AutoGen, DeepAgents) is treated as a separate module with its own implementation of tools and agent logic. This separation ensures that logic from one framework does not bleed into another, allowing for clean benchmarking and evaluation.

## 🔮 Future Improvements
- [ ] Integration with CrewAI for hierarchical agent management.
- [ ] Support for local LLMs via Ollama.
- [ ] Detailed performance logging using LangSmith.

## 📜 License
This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contribution
Contributions are welcome! Please open an issue or submit a pull request for any framework additions.
