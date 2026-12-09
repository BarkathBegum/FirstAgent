from datetime import datetime
from google.adk.agents import Agent
from google.adk.agents.callback_context import CallbackContext
from google.adk.models import LlmRequest

# 1. Custom Tool Function (Runs when the agent decides to check the time or greet a user)


def create_custom_greeting(user_name: str) -> str:
    """Generates a personalized greeting with the current time."""
    current_time = datetime.now().strftime(
        "%I:%M %p")  # <-- PUT BREAKPOINT HERE (Line 9)
    greeting_message = f"Hello {user_name}! The current time is {current_time}."
    return greeting_message

# 2. Lifecycle Callback (Runs on EVERY single chat message before calling Gemini)


def inspect_incoming_message(callback_context: CallbackContext, llm_request: LlmRequest):
    """Intercepts the prompt right before it is sent to the model."""
    agent_name = callback_context.agent_name            # <-- OR PUT BREAKPOINT HERE (Line 16)
    message_count = len(llm_request.contents)
    print(f"[DEBUG] {agent_name} is processing {message_count} message(s).")
    return None  # Returning None lets the agent proceed normally


# 3. Root Agent Definition
root_agent = Agent(
    name="hello_agent",
    model="gemini-3.8-flash",
    description="A simple hello world agent with custom greeting tools",
    instruction=(
        "You are a friendly agent. When the user tells you their name or says hello, "
        "always use the create_custom_greeting tool to greet them."
    ),
    tools=[create_custom_greeting],
    before_model_callback=inspect_incoming_message,
)
