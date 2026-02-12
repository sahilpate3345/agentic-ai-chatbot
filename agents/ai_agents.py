from langgraph.prebuilt import create_react_agent
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from agenticai_chatbot.agents.llm_provider import get_llm
from agenticai_chatbot.agents.tools import get_tools


def get_response_from_ai_agent(llm_id, query, allow_search, system_prompt, provider):
    # Get LLM
    llm = get_llm(provider, llm_id)

    # Get tools
    tools = get_tools(allow_search)

    # Create agent
    agent = create_react_agent(
        model=llm,
        tools=tools
    )

    # Build conversational state
    state = {
        "messages": [
            SystemMessage(content=system_prompt),
            HumanMessage(content=query[-1] if isinstance(query, list) else query)
        ]
    }

    # Invoke agent
    response = agent.invoke(state)

    # Extract AI response
    messages = response.get("messages", [])
    ai_messages = [msg.content for msg in messages if isinstance(msg, AIMessage)]

    return ai_messages[-1] if ai_messages else "No response from AI."
