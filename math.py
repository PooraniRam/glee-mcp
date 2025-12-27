from mcp.server.fastmcp import FastMCP

# Initialize the Fast MCP Server

mcp = FastMCP("glee-math")

# We have to create first tool in the mcp server

@mcp.tool()
def add( a: int, b: int) -> int :
    """
    Docstring for add
    
    :param a: Description
    :type a: int
    :param b: Description
    :type b: int
    :return: Description
    :rtype: int
    """
    return a+b

@mcp.tool()
def multiply (a:int , b: int) -> int:
    """
    Docstring for multiply
    
    :param a: Description
    :type a: int
    :param b: Description
    :type b: int
    :return: Description
    :rtype: int
    """
    return a*b


# The transport = "stdio" argument tells the server to:
# Use standard input/ output (stdin, stdout) to receive and response the tool function calls
if __name__== "__main__":
    mcp.run(transport="stdio")