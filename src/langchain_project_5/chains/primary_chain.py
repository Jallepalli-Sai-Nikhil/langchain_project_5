from functools import lru_cache
from langchain.agents import create_agent
from langchain_project_5.llm import get_llm
from langchain_project_5.tools import get_tools

@lru_cache(maxsize=1)
def get_chain():
    # create_agent does parallel tool calling automatically
    return create_agent(
        get_llm(),
        tools=get_tools(),
        system_prompt="You are a helpful assistant. Use tools when needed. If user asks 2 things, call both tools in parallel."
    )