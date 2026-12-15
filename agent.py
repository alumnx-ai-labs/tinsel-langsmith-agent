from managed_deepagents import define_deep_agent

from middleware.audit import log_tool_calls
from tools.store import (
    check_inventory,
    issue_refund,
    list_return_requests,
    lookup_order,
)

agent = define_deep_agent(
    name="tinsel",
    model="google_genai:gemini-3.1-flash-lite",
    tools=[lookup_order, check_inventory, issue_refund, list_return_requests],
    middleware=[log_tool_calls],
)
