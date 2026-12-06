from langchain_core.messages import HumanMessage
from chatbot_langgraph import chatbot

# complete pipeline
thread_id = '1'
while True:
    print("-"*10, "AI CHATBOT", "-"*10)
    user = input("User: ")

    config = {'configurable': {'thread_id': thread_id}}
    response = chatbot.invoke({'messages': [HumanMessage(content=user)]}, config=config)
    print("Bot:", response['messages'][-1].content)

    if user.lower().strip() in ['exit', 'quit', 'stop']:
      break