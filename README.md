# 🎓 DSA Tutor Agent (ADK + Gradio)

An **interactive Data Structures & Algorithms tutor** built with **Google Agent Development Kit (ADK)** and a **Gradio** chat interface. The agent teaches step-by-step, uses tools autonomously, and handles any student question.

---

## 🚀 Features

- **Interactive 8-Step Tutoring** — Problem Understanding → Concept Explanation → Approach → Hints → Code → Walkthrough → Complexity → Practice
- **8 ADK Tools** — The agent autonomously calls specialized tools during tutoring
- **Handles Any Question** — DSA, LeetCode, Python, CS concepts, career advice
- **Professional UI** — Dark-themed Gradio chat with robot teacher avatar
- **Error Recovery** — Gracefully handles Groq API `tool_use_failed` errors

---

## 🔧 ADK Agent Tools

| # | Tool | Purpose |
|---|------|---------|
| 1 | `explain_dsa_concept` | Explains DSA concepts (arrays, trees, graphs, DP, heaps, tries, etc.) |
| 2 | `analyze_complexity` | Analyzes time/space complexity of algorithms |
| 3 | `get_leetcode_hints` | Progressive hints for LeetCode problems (3 levels) |
| 4 | `generate_test_cases` | Generates sample inputs/outputs for testing |
| 5 | `suggest_similar_problems` | Recommends related practice problems |
| 6 | `answer_general_question` | Handles random CS, career, and general questions |
| 7 | `compare_approaches` | Compares two algorithmic strategies |
| 8 | `explain_python_concept` | Explains Python-specific features (lambda, decorators, etc.) |

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Agent Framework** | Google ADK (Agent Development Kit) |
| **LLM** | Groq `llama-3.3-70b-versatile` via LiteLLM |
| **Frontend** | Gradio 6 |
| **Session Management** | ADK `Runner` + `InMemorySessionService` |

---

## 📐 Architecture

```
┌─────────────────────┐
│   Gradio Chat UI    │  ← Professional dark theme + avatars
│   (app.py)          │
└────────┬────────────┘
         │
┌────────▼────────────┐
│  Session Manager    │  ← ADK Runner + InMemorySessionService
│  (session_manager)  │     Retry logic + error recovery
└────────┬────────────┘
         │
┌────────▼────────────┐
│   ADK Root Agent    │  ← Google ADK Agent with instructions
│   (dsa_tutor)       │     Step-by-step interactive tutoring
└────────┬────────────┘
         │
    ┌────┴────┐
    │ 8 Tools │  ← Autonomous tool calling by the agent
    └─────────┘
```

---

## 📂 Project Structure

```
dsa_tutor_gradio/
├── tools/
│   ├── __init__.py
│   └── dsa_tools.py          # 8 ADK tools
├── assets/                    # Auto-generated avatar SVGs
├── agent_definition.py        # ADK Agent (root agent + instructions)
├── session_manager.py         # ADK Runner + Sessions + Error Recovery
├── app.py                     # Gradio Chat UI
├── requirements.txt
├── .env                       # API keys (gitignored)
├── .gitignore
└── README.md
```

---

## ⚡ How to Run

### 1. Clone & Setup
```bash
git clone https://github.com/devanshudhoble/dsa_Tutor_gradio.git
cd dsa_Tutor_gradio
python -m venv venv
# Windows
.\venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure API Keys
Create a `.env` file:
```ini
GROQ_API_KEY=your_groq_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
```

### 3. Run
```bash
python app.py
```
Open **http://localhost:7860**

---

## 🤖 How the Agent Works

1. **Student asks a question** → Gradio sends it to the ADK `Runner`
2. **ADK Runner** executes the `dsa_tutor` agent with session context
3. **Agent decides** which tool(s) to call based on the question
4. **Tools return structured data** → Agent formats a student-friendly response
5. **Step-by-step flow** — Agent stops after each step and waits for student input

### Example Interaction:
```
Student: "Help me solve Two Sum"
Agent:   [Step 1] Explains the problem → asks "Do you understand?"
Student: "Yes"
Agent:   [Step 2] Calls explain_dsa_concept("hash table") → explains concept
Student: "Makes sense, what's the approach?"
Agent:   [Step 3] Walks through the approach with a dry run
...continues through all steps...
```

---

## ✅ Requirements Covered

| Requirement | Status | How |
|-------------|--------|-----|
| Call the ADK agent | ✅ | `Runner.run_async()` in `session_manager.py` |
| Use tools as needed | ✅ | 8 tools called autonomously by the agent |
| Interactive step-by-step | ✅ | Agent instructions enforce one step at a time |
| Handle random questions | ✅ | `answer_general_question`, `explain_python_concept` tools |

---

*Built by Devanshu Dhoble · Powered by Google ADK & Groq*
