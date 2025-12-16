from google.adk.agents import Agent
from google.adk.models import LiteLlm
from .prompt import SHORT_PRODUCER_DESCRIPTION, SHORTS_PRODUCER_PROMPT
from google.adk.tools.agent_tool import AgentTool
from .sub_agents.content_planner.agent import content_planner_agent

MODEL = LiteLlm(model="openai/gpt-4o")

shorts_producer_agent = Agent(
    name = "ShortsProducerAgent",
    model = MODEL,
    description = SHORT_PRODUCER_DESCRIPTION,
    instruction = SHORTS_PRODUCER_PROMPT,
    tools=[AgentTool(content_planner_agent)]
)

root_agent  = shorts_producer_agent
    