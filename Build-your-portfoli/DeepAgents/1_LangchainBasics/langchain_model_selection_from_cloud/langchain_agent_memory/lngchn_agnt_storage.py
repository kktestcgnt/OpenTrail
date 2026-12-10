from operator import contains

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_protocol import Checkpoint
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.runnables import RunnableConfig
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage,ToolMessage
import os

load_dotenv()

MODEL=os.getenv("MODEL")
MODEL_PROVIDER=os.getenv("MODEL_PROVIDER")

checkpointer=InMemorySaver()

config:RunnableConfig={"configurable":{"thread_id":"context1"}}
config2:RunnableConfig={"configurable":{"thread_id":"context2"}}

mem_agent=create_agent(
    f"{MODEL_PROVIDER}:{MODEL}",
    checkpointer=checkpointer
)
question=input("Enter your question : \n")
result=mem_agent.invoke({"messages":[HumanMessage(content=f"{question}")]},config=config)
# print(result)
print(result["messages"][-1].content)

mem_agen2=create_agent(
    f"{MODEL_PROVIDER}:{MODEL}",
    checkpointer=checkpointer
)

result2=mem_agen2.invoke({"messages":[HumanMessage(content="who am i")]},config=config)
# print(result2)
print(result2["messages"][-1].content)

mem_agent3=create_agent(
    f"{MODEL_PROVIDER}:{MODEL}",
    checkpointer=checkpointer   
)

result3=mem_agent3.invoke({"messages":[HumanMessage(content="who am i")]},config=config2)
# print(result3)
print(result3["messages"][-1].content)

