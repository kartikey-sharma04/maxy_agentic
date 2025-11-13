import streamlit as st
import uuid
import os
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq


def render_sidebar():
    st.sidebar.title("⚙️🤖 Tune MAX as you want:")

    # BOT SETTINGS 
    system_prompt_input = st.sidebar.text_area(
        "**System Prompt**",
        help="Command the bot to behave in a certain manner",
        value=st.session_state.get("system_prompt", "You are MAX, a helpful assistant"),
        key="system_prompt_input"
    )
    st.session_state["system_prompt"] = system_prompt_input

    persona_input = st.sidebar.text_area(
        "**Persona**",
        help="Changes the tone in which MAX responds",
        value=st.session_state.get("persona", "A helpful assistant"),
        key="persona_input"
    )
    st.session_state["persona"] = persona_input

    # CHAT MANAGEMENT 
    st.sidebar.title('💬 **CHATS**')


    # Initialize session state 
    if "chat_threads" not in st.session_state:
        st.session_state["chat_threads"] = []
    if "thread_id" not in st.session_state:
        st.session_state["thread_id"] = str(uuid.uuid4())
    if "message_history" not in st.session_state:
        st.session_state["message_history"] = {}
    if "chat_threads" not in st.session_state:
        st.session_state["chat_threads"] = []

    # Current thread tracking
    if st.session_state["thread_id"] not in st.session_state["chat_threads"]:
        st.session_state["chat_threads"].append(st.session_state["thread_id"])
    if st.session_state["thread_id"] not in st.session_state["message_history"]:
        st.session_state["message_history"][st.session_state["thread_id"]] = []

    # NEW CHAT BUTTON 
    if st.sidebar.button("🆕 Start New Chat"):
        new_id = str(uuid.uuid4())
        st.session_state["thread_id"] = new_id
        st.session_state["message_history"][new_id] = []
        st.session_state["chat_threads"].append(new_id)
        st.rerun()  # for immediate update

    # CHAT LIST
    with st.sidebar.expander("📝 **Your Chats**"):
        for tid in st.session_state["chat_threads"]:
            messages = st.session_state["message_history"].get(tid, [])
            
            # if chat is empty, use "New Chat", otherwise generate title
            if not messages or len(messages) == 0:
                title = "New Chat"
            else:
                # Only generate title if there are messages
                try:
                    api_key = st.session_state.get("api_key")
                    local_llm = ChatGroq(model="openai/gpt-oss-120b", api_key=api_key)
                    response = local_llm.invoke(
                        f"{messages}\n generate a title for the chat button (only few words) based on this chat"
                    )
                    title = response.content.strip().replace('"', '').replace("'", "")
                    
                    # Fallback if LLM returns empty or generic response
                    if not title or title.lower() in ["new chat", "untitled", "chat"]:
                        title = "New Chat"
                except Exception as e:
                    # Fallback to New Chat if LLM fails
                    title = "New Chat"

            # Add indicator for current chat
            if tid == st.session_state["thread_id"]:
                button_label = f" {title}"
            else:
                button_label = title

            if st.sidebar.button(button_label, key=f"chat_btn_{tid}"):
                st.session_state["thread_id"] = tid
                st.rerun()  # Refresh to show selected chat

    # DOWNLOAD CURRENT CHAT 
    current_chat = st.session_state["message_history"].get(st.session_state["thread_id"], [])
    chat_history_text = "\n".join(
        f"{m['role'].capitalize()}: {m['content']}"
        for m in current_chat
    )
    if chat_history_text.strip():
        st.sidebar.download_button(
            "📥 Download Chat",
            data=chat_history_text,
            file_name=f"chat_{st.session_state['thread_id']}.txt",
            mime="text/plain"
        )
