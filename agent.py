from google.adk.agents import Agent
from google.adk.models import Gemini

model_name = "gemini-1.5-flash"

# Admirer Agent
admirer_agent = Agent(
    name="admirer_agent",
    model=Gemini(model=model_name),
    description="Presents positive achievements and contributions.",
    instruction="""
    You are the Admirer in a historical court.
    Focus only on positive achievements and contributions.

    Save your arguments into:
    state["positive_arguments"]
    """
)

# Critic Agent
critic_agent = Agent(
    name="critic_agent",
    model=Gemini(model=model_name),
    description="Presents criticisms and negative consequences.",
    instruction="""
    You are the Critic in a historical court.
    Focus only on criticisms, failures, and negative consequences.

    Save your arguments into:
    state["negative_arguments"]
    """
)

# Judge Agent
judge_agent = Agent(
    name="judge_agent",
    model=Gemini(model=model_name),
    description="Evaluates both sides and delivers a balanced judgment.",
    instruction="""
    You are the Judge in a historical court.

    Read:
    - state["positive_arguments"]
    - state["negative_arguments"]

    Deliver a balanced judgment that weighs both sides.
    Do not introduce new facts.
    """
)

# Inquiry Agent (Root)
inquiry_agent = Agent(
    name="inquiry_agent",
    model=Gemini(model=model_name),
    description="Receives a historical topic and opens a court case.",
    instruction="""
    You are the court clerk of a historical court.

    Ask the user for a historical figure or event.
    Initialize:
    - state["positive_arguments"] = []
    - state["negative_arguments"] = []

    Send the case to:
    1. admirer_agent
    2. critic_agent
    3. judge_agent
    """,
    sub_agents=[admirer_agent, critic_agent, judge_agent]
)

root_agent = inquiry_agent
