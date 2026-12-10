from langchain.chat_models import init_chat_model
from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
import os
from langchain_core.messages import (SystemMessage,HumanMessage,AIMessage,ToolMessage)

load_dotenv()

MODEL_PROVIDER = os.getenv("MODEL_PROVIDER")
MODEL=os.getenv("MODEL")

@tool
def sum(a: int, b: int) -> int:
    """Returns the sum of two numbers."""
    return a + b

@tool
def sub(a: int, b: int) -> int:
    """Returns the difference between two numbers (a - b)."""
    return a - b

@tool
def mul(a: int, b: int) -> int:
    """Returns the product of two numbers."""
    return a * b

@tool
def div(a: float, b: float) -> float:
    """Returns the quotient of two numbers (a / b).

    Raises:
        ZeroDivisionError: If the second number is zero.
    """
    return a / b

arthamatic_operations_tools = [sum, sub, mul, div]  

math_agent = create_agent(
    f"{MODEL_PROVIDER}:{MODEL}",
    tools=arthamatic_operations_tools,
    system_prompt="You're a helpful assistant that can perform basic arithmetic operations. " \
    "You can use the following tools: sum, sub, mul, div. Please provide the operation you " \
    "want to perform along with the required numbers."
)

question=input("Enter your question: ")

result=math_agent.invoke(
    {
    "messages": [HumanMessage(content=question)]
    }
)
print(result)
print(250 * "*")
print(result["messages"][-1].content)

