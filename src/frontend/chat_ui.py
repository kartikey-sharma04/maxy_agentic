import streamlit as st
import uuid
from langchain_core.messages import HumanMessage, AIMessage
from src.backend.chatbot import chatbot

def render_Chat_UI():
    # Ensure required session keys exist even if sidebar hasn't run yet
    if "thread_id" not in st.session_state:
        st.session_state["thread_id"] = str(uuid.uuid4())
    if "message_history" not in st.session_state:
        st.session_state["message_history"] = {}
    if "chat_threads" not in st.session_state:
        st.session_state["chat_threads"] = [st.session_state["thread_id"]]

    thread_id = st.session_state["thread_id"]

    # Ensure chat history exists for this thread
    if thread_id not in st.session_state["message_history"]:
        st.session_state["message_history"][thread_id] = []

    #  Display previous messages 
    for message in st.session_state["message_history"][thread_id]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])  # use markdown for better rendering

    #  User input box 
    # Support manual input only
    user_input = st.chat_input("Type here...")
    if user_input:
        # Store + render user message
        st.session_state["message_history"][thread_id].append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        #  Call chatbot (streaming response) 
        config = {"configurable": {"thread_id": thread_id}}
        full_response = ""  # collect chunks

        with st.chat_message("assistant"):
            # Create the response container outside the loader so content is rendered separately
            response_container = st.empty()
            with st.status("Processing your query... Finding results...", expanded=False) as status:
                # Helper to normalize message content from LC to plain text
                def _to_text(content) -> str:
                    if isinstance(content, str):
                        return content
                    if isinstance(content, list):
                        parts = []
                        for item in content:
                            if isinstance(item, dict) and "text" in item:
                                parts.append(str(item.get("text", "")))
                            elif isinstance(item, str):
                                parts.append(item)
                        return "".join(parts)
                    return ""

                for chunk, _ in chatbot.stream(
                    {"messages": [HumanMessage(content=user_input)]},
                    config=config,
                    stream_mode="messages"
                ):
                    # Only render assistant messages and ignore tool/system messages
                    if isinstance(chunk, AIMessage) or getattr(chunk, "type", "") == "ai":
                        text_piece = _to_text(getattr(chunk, "content", ""))
                        # Filter out any router markers if they accidentally surface
                        if text_piece.strip() in {"Through Web Search...", "(Through Web Search...)"}:
                            continue
                        if text_piece:
                            full_response += text_piece
                            response_container.markdown(full_response)  # live update
                status.update(label="Done", state="complete", expanded=False)

            # Fallback: if nothing streamed, do a one-shot invoke
            if not full_response.strip():
                try:
                    final = chatbot.invoke(
                        {"messages": [HumanMessage(content=user_input)]},
                        config=config,
                    )
                    final_text = ""
                    if hasattr(final, "content"):
                        final_text = _to_text(final.content).strip()
                    if final_text:
                        full_response = final_text
                        response_container.markdown(full_response)
                except Exception:
                    pass

        #  Save AI reply 
        st.session_state["message_history"][thread_id].append(
            {"role": "assistant", "content": full_response}
        )
