from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv  
import os

load_dotenv()

model_pattern=f"{os.getenv('MODEL_PROVIDER')}:{os.getenv('MODEL')}"

u_model=init_chat_model(model_pattern)

prompt_msg=ChatPromptTemplate.from_messages([
    ("system","you are experianced automation test scripts architect and developer for an web automation"),
    ("human","please convert the following web automation script from file :{file_name} to : {language}"
     "and converted file name should be : {converted_file_name} and add the necessary imports and "
     "dependencies for the converted script to work without any changes and add the smoke test tag to this testcase"
     "need the seperate setup and teardown methods for this testcase and the converted script should be in a ready to run format")
])

chain=prompt_msg|u_model
language=input("Enter the language (python-selenium/python-playwright): ")
converted_file_name=input("Enter the converted file name (e.g., 'login_test.py'): ")    
file_name=input("Enter the original file name (e.g., 'robotframework_test.robot'): ")

with open(file_name, "r", encoding="utf-8") as file:
    text_to_be_converted = file.read()

print("Krishna : \n", text_to_be_converted)

result=chain.invoke({
    "language":language,
    "converted_file_name":converted_file_name,
    "file_name":file_name
})

print(result.text)

with open(converted_file_name, "w", encoding="utf-8") as file:
    file.write(result.text)
