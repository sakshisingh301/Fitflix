from strands import Agent, tool
from strands_tools import calculator # Import the calculator tool
import argparse
import json
from strands.models import BedrockModel
from dotenv import load_dotenv
load_dotenv()

from .tools.create_prompt_for_video_tool import generate_personalized_workout_plan



class StrandsAgentBedrock:

    def __init__(self):
        model_id = "anthropic.claude-3-sonnet-20240229-v1:0"
        model = BedrockModel(model_id=model_id)
        self.agent = Agent(
            model=model,
            tools=[generate_personalized_workout_plan],
            system_prompt="You are a personal trainer AI. "
        "Generate structured workout plans based on the user's input and the user's data."
        )
    def ask(self, prompt: str) -> str:
        """Ask the agent a question and return its reply text."""
        response = self.agent(prompt)
        return response.message["content"][0]["text"]

    
    
    


