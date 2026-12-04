from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

print(f"api_key :{os.getenv('GOOGLE_API_KEY')}")
load_dotenv()
print(f"api_key :{os.getenv('GOOGLE_API_KEY')}")
Obj=ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")
result=Obj.invoke("Who is Telangana's chief minister? and little about him in 100 words.")
print(result.text)