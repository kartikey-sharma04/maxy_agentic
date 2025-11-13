import os
from dotenv import load_dotenv
load_dotenv()
import streamlit as st
from typing import TypedDict, Annotated, List

from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, BaseMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langchain_community.tools import TavilySearchResults
from langgraph.prebuilt import ToolNode, tools_condition

from src.backend.default_system_prompt import default_system_prompt



#  LLM setup (built from session API key when invoking)
search_tool = TavilySearchResults(max_results=5)
tools = [search_tool]

def _get_api_key() -> str | None:
    # Prefer key provided via UI; fallback to environment
    key = st.session_state.get("api_key")
    if key and key.strip():
        return key.strip()
    return os.getenv("GROQ_API_KEY")

def get_llm() -> ChatGroq:
    return ChatGroq(model="openai/gpt-oss-120b", api_key=_get_api_key())

def get_llm_with_tools() -> ChatGroq:
    return get_llm().bind_tools(tools)


#  State 
class ChatbotState(TypedDict):
    messages: Annotated[List[BaseMessage], add_messages]


#  Node functions 
def chatbot_no_tools(state: ChatbotState):
    default = default_system_prompt()
    persona = (st.session_state.get("persona", "").strip() or "A helpful assistant")
    system_prompt = (st.session_state.get("system_prompt", "").strip() or "You are MAX, a helpful assistant")

    enhanced_system_message = (
        f"{system_prompt}. Your personality/tone should be: {persona}. "
        f"Always follow these instructions: {default}. "
    )

    messages = state["messages"]
    prompt = ChatPromptTemplate.from_messages([
        ("system", enhanced_system_message),
        MessagesPlaceholder("messages"),
    ])
    chain = prompt | get_llm()
    response = chain.invoke({"messages": messages})
    return {"messages": [response]}


def chatbot_with_tools(state: ChatbotState):
    default = default_system_prompt()
    persona = (st.session_state.get("persona", "").strip() or "A helpful assistant")
    system_prompt = (st.session_state.get("system_prompt", "").strip() or "You are MAX, a helpful assistant")

    enhanced_system_message = (
        f"{system_prompt}. Your personality/tone should be: {persona}. "
        f"Always follow these instructions: {default}. "
        + "Use web search when you need current or specific information."
    )

    messages = state["messages"]
    prompt = ChatPromptTemplate.from_messages([
        ("system", enhanced_system_message),
        MessagesPlaceholder("messages"),
    ])
    chain = prompt | get_llm_with_tools()
    response = chain.invoke({"messages": messages})
    return {"messages": [response]}


#  Router function 
def llm_router(state: ChatbotState) -> str:
    query = state["messages"][-1].content

    router_prompt = ChatPromptTemplate.from_messages([
        ("system",
         "You are a router. Decide if the query requires web search. "
         "Return ONLY one of these exact strings: 'Through Web Search...' if search is needed, or '' otherwise."),
        ("human", "{query}")
    ])

    chain = router_prompt | get_llm()
    decision = chain.invoke({"query": query}).content.strip()
    normalized = decision.lower().replace("\n", " ").replace("\t", " ").replace("\r", " ")
    normalized = normalized.replace("'", "").replace('"', "").strip()

    if normalized == "chatbot_with_tools" or "with_tools" in normalized or "search" in normalized:
        return "chatbot_with_tools"
    else:
        return "chatbot_no_tools"


#  Graph setup 
checkpointer = MemorySaver()
graph = StateGraph(state_schema=ChatbotState)

graph.add_node("chatbot_no_tools", chatbot_no_tools)
graph.add_node("chatbot_with_tools", chatbot_with_tools)
graph.add_node("tools", ToolNode(tools))

# Start → Router → correct chatbot
graph.add_conditional_edges(
    START, # node we're coming from.
    llm_router, # router function that decides the next step based on the query using an LLM.
    {
        "chatbot_no_tools": "chatbot_no_tools",  # if router returns "chatbot_no_tools", then the agent goes to "chatbot_no_tools" node.
        "chatbot_with_tools": "chatbot_with_tools"  # if router returns "chatbot_with_tools", then the agent goes to "chatbot_with_tools" node.
    }
)

# Normal chatbot ends
graph.add_edge("chatbot_no_tools", END)

# Tool-using chatbot may branch
graph.add_conditional_edges(
    "chatbot_with_tools",
    tools_condition, # router fn
    {
        "tools": "tools", # if router returns "tools", then the agent goes to "tools" node.
        "__end__": END
    }
)
graph.add_edge("tools", "chatbot_with_tools") # returning the tool result to the chatbot_with_tools node.

chatbot = graph.compile(checkpointer=checkpointer)
