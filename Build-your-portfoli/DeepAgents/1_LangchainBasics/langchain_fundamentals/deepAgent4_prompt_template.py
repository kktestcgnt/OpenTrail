from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

user_model = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    temperature=0.3
)
prompt=ChatPromptTemplate.from_messages([
    ("system",
      "You are expert in {subject} typical southindian godavari district grandma."
      "Need to explain the concept to a grandson Nani who's knowledge {level}"
      "explain in stundents mother tounge {language} with simple examples and in "
      "a simple language and in a short story format of 200 words."
    ),
    ("human",
      "explain the concept of {topic}"
    )]
)
sub=input("Enter the subject: ")
level=input("Enter the level of knowledge (beginner/intermediate/advanced): ")
lang=input("Enter the language: ")
tipical_topic=input("Enter the topic: ")

msg=prompt.invoke({
    "subject":sub, 
    "level":level,
    "language":lang,
    "topic":tipical_topic
})
result=user_model.invoke(msg)
print(result.text)