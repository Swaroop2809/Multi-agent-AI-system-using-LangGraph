# 🤖 Multi-Agent AI System with LangGraph + Gemini

> A sophisticated multi-agent AI system that orchestrates three specialized AI agents to process queries through planning, research, and synthesis stages.

Built by **Swaroop Harsh** using LangGraph and Google's Gemini AI.

---

## ✨ Features

- **Three-Agent Workflow**: Planner → Researcher → Final Answer Generator
- **Stateful Execution**: Agents share information through a managed state
- **Powered by Gemini 2.5 Flash**: Fast and efficient AI responses
- **Interactive CLI**: Simple command-line interface for queries

---

## 🏗️ How It Works

```
User Query → Planner Agent → Research Agent → Final Agent → Answer
```

### The Three Agents

| Agent | Role | Function |
|-------|------|----------|
| **🧠 Planner** | Strategic Thinking | Breaks down queries into actionable steps |
| **📚 Researcher** | Information Gathering | Collects and analyzes information based on the plan |
| **✅ Final** | Synthesis | Combines research into a clear, concise answer |

### State Management

All agents communicate through a shared state:

```python
class AgentState(TypedDict):
    query: str          # User's question
    plan: str           # Planner's breakdown
    research: str       # Research findings
    final_answer: str   # Final response
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Google AI API Key ([Get one here](https://makersuite.google.com/app/apikey))

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd Langgraph
```

2. **Create virtual environment**
```bash
python -m venv .venv
```

3. **Activate virtual environment**
```bash
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

4. **Install dependencies**
```bash
pip install langchain-google-genai langgraph python-dotenv
```

5. **Configure API key**

Create a `.env` file:
```env
GOOGLE_API_KEY="your-api-key-here"
```

### Run the Application

```bash
python test.py
```

---

## 💬 Example Usage

```
🤖 Multi-Agent AI System (LangGraph + Gemini)
Type 'exit' or 'quit' to stop.

You: What is artificial intelligence?

PLAN:
1. Define artificial intelligence
2. Explain key concepts
3. Provide real-world examples

RESEARCH:
Artificial intelligence (AI) refers to computer systems that can perform tasks
typically requiring human intelligence...

FINAL ANSWER:
Artificial intelligence is the simulation of human intelligence by machines,
enabling them to learn, reason, and solve problems autonomously.

------------------------------------------------------------
```

---

## 🛠️ Tech Stack

- **LangGraph** - Multi-agent workflow orchestration
- **Google Gemini 2.5 Flash** - Large language model
- **LangChain** - LLM integration framework
- **Python 3.11+** - Core language
- **python-dotenv** - Environment management

---

## 📂 Project Structure

```
Langgraph/
├── test.py          # Main application
├── .env             # API keys (create this)
├── README.md        # Documentation
└── .venv/           # Virtual environment
```

---

## ⚙️ Customization

### Change AI Model

```python
llm = ChatGoogleGenerativeAI(
    model="models/gemini-2.5-pro",  # Use more powerful model
    google_api_key=GOOGLE_API_KEY,
    temperature=0.7  # Adjust creativity (0.0-1.0)
)
```

### Add New Agent

```python
def validator_agent(state: AgentState):
    # Your custom logic
    return state

workflow.add_node("validator", validator_agent)
workflow.add_edge("final", "validator")
```

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| `GOOGLE_API_KEY not found` | Check `.env` file exists with correct key |
| `Model not found` | Verify model name is `models/gemini-2.5-flash` |
| Import errors | Run `pip install --upgrade langchain-google-genai langgraph` |

---

## 📚 Learn More

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Google AI Studio](https://ai.google.dev/)
- [LangChain Docs](https://python.langchain.com/)

---

## 🔐 Security

- Never commit `.env` file to version control
- Add `.env` to `.gitignore`
- Keep your API keys private

---

## 📝 License

MIT License - Feel free to use this project for learning and development.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

---

## 👨‍💻 Author

**Swaroop Harsh**

If you found this project helpful, please give it a ⭐!

---

**Built with ❤️ using LangGraph and Google Gemini AI**
