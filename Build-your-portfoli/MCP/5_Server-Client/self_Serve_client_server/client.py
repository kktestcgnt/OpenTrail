from mcp import Client
import asyncio
from typing import Any

tools_dict: dict[str, Any] = {}
# async def main()->None:
# 	async with Client("http://localhost:8000/mcp") as client:
# 		result = await client.list_tools()
# 		print(f"Result : \n{result}\n")
# 		for each in result.tools:
# 			# print(each)
# 			# print(125*"-")
# 			tools_dict[each.name] = each.input_schema
# 	for key, value in tools_dict.items():
# 		print(f"Tool Name : {key}\nInput Schema : {value}\n")

async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        result = await client.list_tools()

        for tool in result.tools:
            tools_dict[tool.name] = tool.input_schema

        while True:
            print("Tools available")
            for name in tools_dict:
                print(f"name: {name}")
            choice = input("Enter the tool name: ")
            if choice in tools_dict:
                a = int(input('enter the value of X: '))
                b = int(input('enter the value of Y: '))
                tool_call_result = await client.call_tool(choice, {'x': a, 'y': b})
                print(tool_call_result)
                print(f"result = {tool_call_result.structured_content['result']}")

            choice = input("Enter q to quit anything else to continue: ")
            if choice.strip().lower() == 'q':
                break


if __name__ == "__main__":
    asyncio.run(main())
