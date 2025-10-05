from strands import Agent, tool
from strands_tools import calculator # Import the calculator tool
import argparse
import json
from strands.models import BedrockModel
from dotenv import load_dotenv
load_dotenv()

# Create a custom tool 
@tool
def weather():
    """ Get weather """ # Dummy implementation
    return "sunny"


class StrandsAgentBedrock:

    def __init__(self):
        model_id = "anthropic.claude-3-sonnet-20240229-v1:0"
        model = BedrockModel(model_id=model_id)
        self.agent = Agent(
            model=model,
            tools=[calculator, weather],
            system_prompt="You're a helpful assistant. You can do simple math calculation, and tell the weather."
        )
    def ask(self, prompt: str) -> str:
        """Ask the agent a question and return its reply text."""
        response = self.agent(prompt)
        return response.message["content"][0]["text"]

    
    
    


