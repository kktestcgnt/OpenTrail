from mcp.server import  MCPServer

mcp=MCPServer("hello-mcp")

@mcp.tool()
def add(a:int,b:int)->int:
    """
    Add two numbers.

    Args:
        a (int): Number 1.
        b (int): Number 2.

    Returns:
        int: Sum of two numbers.
    """
    return a+b

@mcp.tool()
def mul(a:int,b:int)->int:
    """
    mul two numbers.

    Args:
        a (int): Number 1.
        b (int): Number 2.

    Returns:
        int: Mul of two numbers.
    """
    return a*b

@mcp.tool()
def sub(a:int,b:int)->int:
    """
    substraction of two numbers.

    Args:
        a (int): Number 1.
        b (int): Number 2.

    Returns:
        int: difference of two numbers.
    """
    return a-b

@mcp.tool()
def div(a:int,b:int)->int:
    """
    division of two numbers.

    Args:
        a (int): Number 1.
        b (int): Number 2.

    Returns:
        int: div of two numbers.
    """
    return a//b

if __name__ == "__main__":
    mcp.run()