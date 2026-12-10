from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os

load_dotenv()

c_model=ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite")
country=input("Enter country name: ")

result=c_model.invoke(f"Captil of {country} is:")
print(result.text)

model_p=os.getenv("MODEL_PROVIDER")
model=os.getenv("MODEL_NAME")

g_model=init_chat_model(
    f"{model_p}:{model}"
)
output=g_model.invoke(f"The present prime minister of {country} is:")
print(output.text)