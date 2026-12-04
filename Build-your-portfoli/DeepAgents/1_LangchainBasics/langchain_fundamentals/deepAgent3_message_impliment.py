from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()
msgs=[
        SystemMessage(content="you are a expert retaired andhra physics teacher and grandma."),
        HumanMessage(content="I am your grandson Varunrao.explain me the concept of newtons " \
        "2nd law with simple examples and in a simple language and in a short story format of 100 words."),
]

agent_obj=ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")
expected_output=agent_obj.invoke(msgs)
print(expected_output.text)