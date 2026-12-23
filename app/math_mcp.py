from mcp.server.mcpserver import MCPServer

mcp = MCPServer("Math")

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together. Use for Addition op"""
    return a + b

@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together. Use for Multiplication op"""
    return a * b

@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide two numbers. Use for Divide op. If 2nd number is zero, return alert"""
    if b == 0:
        return 0
        print("Cant divide on zero")
    return a / b

@mcp.tool()
def substract(a: float, b: float) -> float:
    """Substract two numbers. Use for Substraction op"""
    return a - b

if __name__ == "__main__":
    mcp.run(transport="stdio")