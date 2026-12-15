from langchain.agents.middleware import wrap_tool_call


@wrap_tool_call
async def log_tool_calls(request, handler):
    name = request.tool_call["name"]
    print(f"Calling {name}")
    return await handler(request)
