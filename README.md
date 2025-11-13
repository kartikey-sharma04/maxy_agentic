# 🤖 MAX — Agentic Chatbot  

An **agentic, streaming chatbot** built with **Streamlit, LangChain, and LangGraph**.  
Supports **persona + system prompt tuning**, **automatic tool routing for web search**, **multi-chat threads with auto-generated titles**, and a **clean live-response UI**.  



## ✨ Features  
  
- 🔀 **Agentic Routing** – Router decides when to invoke web search tools for up-to-date answers  
- ⚡ **Streaming Responses** – Token-by-token rendering for fast, natural feedback  
- 🗂️ **Multi-Chat Threads** – Create, switch, and download conversations  
- 🎭 **Persona & System Prompt Tuning** – Adjust bot behavior and tone live from the sidebar
- 📝 **Smart Chat Titles** – Each new chat button is automatically renamed using a **chat summary** (no more “Chat #1, Chat #2…”)  
- 🎨 **Clean UI/UX** – Subtle loader + only AI responses (tool payloads are hidden)  



## 🛠️ Tech Stack  

- 🖥️ **Streamlit** – UI & frontend  
- 🧩 **LangChain + LangGraph** – Agent orchestration & routing  
- ⚡ **Groq** (`langchain_groq`) – Fast LLM inference  
- 🌍 **Tavily Search** (`langchain_community.tools.TavilySearchResults`) – Web search integration  



## 📦 Requirements  

- 🐍 Python **3.13+**  
- 🔑 **Groq API key**  
- 🔑 **Tavily API key** (for web search)  



## 🚀 1) Setup  

Clone the repo:  
```bash
git clone <https://github.com/Divyanshrana01/MAX_Chatbot.git>
cd MAX_Chatbot
```

Create and populate a `.env` file at the project root:
```bash
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

Install dependencies (choose one):

Using uv (recommended):
```bash
uv sync
```

Using pip + venv:
```bash
python -m venv .venv
. .venv/Scripts/activate  # Windows
# source .venv/bin/activate  # macOS/Linux
pip install -U pip
pip install -e .
```

## ▶️ 2) Run
```bash
streamlit run app.py
```

Open the local URL shown by Streamlit.

## 💡 3) Usage
1. Set your desired values in the sidebar:
   - **System Prompt**: Core behavior instructions.
   - **Persona**: Tone and personality cues.
2. Start chatting in the input at the bottom.
3. The router will call web search when helpful.
4. Manage chats in the sidebar:
   - Start new chats
   - Switch between threads
   - Download current chat transcript

## 📂 Project Structure
```text
MAX_Chatbot/
  app.py                      # Streamlit entrypoint
  src/
    backend/
      chatbot.py              # LangGraph agent + router + tools
      default_system_prompt.py# Guardrails/system defaults
    frontend/
      header.py               # App header
      sidebar.py              # Persona/system prompt + chat management
      chat_ui.py              # Chat window with streaming
```

## 🧭 How It Works
- `chatbot.py` defines a LangGraph with two paths:
  - `chatbot_no_tools` for straight LLM answers
  - `chatbot_with_tools` for answers that use web search
- A router LLM decides which path to take for each user query.
- Each turn, the bot constructs a `SystemMessage` that merges:
  - Default guardrails (`default_system_prompt()`)
  - Your current System Prompt
  - Your Persona
- The UI streams only assistant messages and hides raw tool output.

## ⚙️ Configuration Tips
- If web search fails, verify `TAVILY_API_KEY` is set and valid.
- If the model fails to start, verify `GROQ_API_KEY` is set and your environment is activated.

## 🛠️ Troubleshooting
- “Tool outputs appear in chat”: This code suppresses raw tool messages. If you change the streaming logic, ensure only AI messages are rendered in `src/frontend/chat_ui.py`.
- “Router chooses the wrong path”: The router prompt expects exact tokens; we also normalize minor noise. Adjust the router prompt/logic in `src/backend/chatbot.py` if needed.
- Dependency issues: Ensure you’re on Python 3.13+ as specified in `pyproject.toml`.


## 📸 Demo Preview!


Welcome / auth screen (greeting card + API key input):
<img width="1919" height="924" alt="Screenshot 2025-08-20 173459" src="https://github.com/user-attachments/assets/3f029189-7e0d-4aa0-a1fe-7efc26360832" />


Chat view (sidebar with System Prompt & Persona, web-search result table):
<img width="1919" height="921" alt="Screenshot 2025-08-20 174113" src="https://github.com/user-attachments/assets/cc8179c0-48fe-449f-bd14-e2ac6b69ab7e" />



## 👨‍💻 Author
Built by Divyansh Rana — feel free to fork, contribute, or raise issues.
