from mcp.server import  MCPServer

mcp = MCPServer("Tools and Resources")


@mcp.tool()
def add(x:int,y:int)->float:
    return x*y

@mcp.tool()
def sub(x:int,y:int)->int:
    return x//y


@mcp.resource("math://table/{num}")
def table(num:int)->str:
    return "\n".join(f"{num} * {i} ={num * i}" for i in range(1,11))

@mcp.resource("math://constants")
def constants()->str:
    return "pi = 3.714\n""inch = 2.54cm"

if __name__ == "__main__":
    mcp.run()