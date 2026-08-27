from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import asyncio
load_dotenv()


async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": [r"D:\AI Engineer\01_langchain\03_mcp_demo_langchain\mathserver.py"],
                "transport": "stdio"
             },

            "weather":{
                "url": "http://localhost:8000/mcp",
                "transport": "streamable_http",
            }
        }
    )

    tools = await client.get_tools()
    model = init_chat_model("groq:llama-3.3-70b-versatile")
    agent = create_agent(model,tools)


    math_response = await agent.ainvoke({
        "messages": [{
            "role":"user",
            "content":"multiply 8 and 12 and 10?"
        }]
    })

    print("Math Response: ",math_response["messages"][-1].content)


    weather_response = await agent.ainvoke({
        "messages":[{
            "role":"user",
            "content":"what is weather in Bengalore?"
        }]
    })

    print("Weather Response: ",weather_response['messages'][-1].content)

asyncio.run(main())