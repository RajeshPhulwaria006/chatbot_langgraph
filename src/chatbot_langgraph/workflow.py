from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from typing import Annotated, TypedDict
from langchain_core.messages import BaseMessage, AIMessage, HumanMessage
from langgraph.checkpoint.memory import MemorySaver
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

class ChatState(TypedDict):
  messages: Annotated[list[BaseMessage], add_messages]

llm = ChatGroq(
  model='openai/gpt-oss-120b',
  temperature=0.7
)

# create node to chat with model
def chat_node(state: ChatState):
  query = state['messages']
  response = llm.invoke(query)
  return {'messages': [response]}

# create nodes and edges
checkpointer = MemorySaver()
graph = StateGraph(ChatState)

graph.add_node('chat_node', chat_node)
graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)

chatbot = graph.compile(checkpointer=checkpointer)