from mcp.server import  MCPServer

Krish=MCPServer("HTTP-STREAM_TOOL_RESPONSE_PROMPTING",
                instructions="Bundle_of_all")


@Krish.tool(title="Addition to two numbers")
def add(x:int,y:int)->int:
    return x+y

@Krish.resource("wishes://{person_name}")
def greetings(person_name:str)->str:
    return f"Hi {person_name} Hyderabad welcomes you"

@Krish.prompt(title="Board Elections")
def comapany_head(name:str)->str:
    return f"Here is Mr.{name} is elected as president for one of Fortune 500 company"


#app=Krish.streamable_http_app()##cmd> uv run uvicorn httpStream_server:app --port=8000

if __name__ == "__main__":
    #Krish.run("stdio")
    Krish.run("streamable-http",host="0.0.0.0",port=8001)












# def add(x,y):
#     return  x+y

# print(__name__)
# if __name__=="__main__":
#     print(add(20,5))


