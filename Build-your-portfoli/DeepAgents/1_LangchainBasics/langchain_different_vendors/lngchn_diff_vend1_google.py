from tempfile import tempdir

from langchain_core.prompts  import ChatPromptTemplate
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

user_agent = init_chat_model(
    # model="gemini-3.5-flash-lite",
    # model_provider="google_genai",
    model="~recursive/flint-latest:free",
    model_provider="openrouter",
    configurable_fields="any",# This allows us to configure other params like temperature, max_tokens, etc at runtime.
    temperature=0.7
)

prompt=ChatPromptTemplate.from_messages([
   ("system","you are experianced automation test scripts developer for an web automation"),
    ("human","please develop the web automation script in language : {language}"
     "and framework :{framework} for an web automation for scenario : {scenario} "
     "and the url : {url},whos user :{user}"
     "and password : {password} and test case name :{testcase_name}"
     "the test script should be in working one ,directly if i paste to any of the IDE "
     "it should work without any changes and it should be in a ready to run format")
])  
language=input("Enter the language (python/java/c#): ")
framework=input("Enter the framework (selenium/playwright/robotframework): ")
scenario=input("Enter the scenario (e.g., 'Login', 'Search'): ")
url=input("Enter the URL: ")
user=input("Enter the username: ")
password=input("Enter the password: ")
testcase_name=input("Enter the test case name: ")

chain=prompt|user_agent
output=chain.invoke({
    "language":language,
    "framework":framework,
    "scenario":scenario,
    "url":url,
    "user":user,
    "password":password,
    "testcase_name":testcase_name
})

text=output.text
print(text)

with open("robotframework_test.robot", "w", encoding="utf-8") as file:
    file.write(text)


