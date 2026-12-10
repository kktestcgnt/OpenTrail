from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage,ToolMessage
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core import runnables
from dotenv import load_dotenv
from langchain_core.runnables import RunnableConfig
import os

load_dotenv()

MODEL_PROVIDER=os.getenv("MODEL_PROVIDER")
MODEL=os.getenv("MODEL")

checkpointer=InMemorySaver()
config:RunnableConfig={"configurable":{"thread_id":"context_1"}}

scroll_agent=create_agent(
    f"{MODEL_PROVIDER}:{MODEL}",
    checkpointer=checkpointer
)

for chunk in scroll_agent.stream({"messages":[HumanMessage(content="tell me about all NEWTONS LAWS and where " \
"they will be applited in day" \
"today life with simple examples")]},config=config):
    print(chunk)

