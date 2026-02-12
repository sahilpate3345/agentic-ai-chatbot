# 🤖 AI Agent System (LangGraph + LangChain + Tavily + Groq + Gemini)

An intelligent **multi-tool AI agent** built with **LangChain** and **LangGraph** that can reason, search the web, call tools, and generate accurate responses using multiple LLM providers (**Groq + Gemini**).  
Designed with a modular architecture so it can be extended into production-level AI assistants, copilots, or automation agents.

---

## 🚀 Features

- 🔎 Real-time web search via **Tavily API**
- 🧠 Multi-model reasoning (**Groq + Gemini LLMs**)
- 🔗 Graph-based agent workflow using **LangGraph**
- 🛠 Tool-calling agent architecture
- ⚡ Fast inference using Groq
- 🧩 Modular + scalable design
- 🔄 Dynamic decision making (tool vs LLM)
- 🧱 Production-ready structure

---

## 🏗 System Architecture



User Input
↓
LangGraph Controller
↓
Reasoning Node
↓
Tool Decision
├── Web Search → Tavily
└── Direct Answer → LLM
↓
LLM Processing (Groq / Gemini)
↓
Final Response


---

## 🧰 Tech Stack

| Layer | Technology |
|------|-------------|
Framework | LangChain |
Orchestration | LangGraph |
Search | Tavily API |
LLMs | Groq + Gemini |
Language | Python |
Env Config | python-dotenv |

---

## 📦 Installation

```bash
git clone https://github.com/your-username/ai-agent.git
cd ai-agent
pip install -r requirements.txt

🔑 Environment Setup

Create .env file:

TAVILY_API_KEY=your_tavily_key
GROQ_API_KEY=your_groq_key
GEMINI_API_KEY=your_gemini_key

▶️ Run
python main.py
