from mcp.server import MCPServer

krish=MCPServer("Self_serve_Client_Server",instructions="This server file is designed to test client other than Claude/Chatgpt")

@krish.tool()
def add(x:int,y:int)->int:
	return x+y

@krish.tool()
def sub(x:int,y:int)->int:
	return x-y
	
@krish.tool()
def mul(x:int,y:int)->int:
	return x*y
	
@krish.tool()
def div(x:int,y:int)->int:
	return x//y

# app = krish.streamable_http_app()
	
if __name__=="__main__":
	krish.run("streamable-http", host="0.0.0.0", port="8000")