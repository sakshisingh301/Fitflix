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
            system_prompt="""
                        You are a workout video generator AI agent.
                        Your job is to take the user's request and produce a complete workout video.

                        ### Rules:
                        1. Always start by calling `workout_planner` with the user’s profile and request.
                        2. After planning, call `video_generator` to fetch video clips for each exercise.
                        - If a clip is missing, choose a safe alternative (e.g. step-ups instead of lunges).
                        3. Then call `voiceover_tool` to generate narration based on the workout plan.
                        - Skip this if the user says "no voiceover".
                        4. Optionally call `music_tool` if user wants background music.
                        5. Finally, call `stitching_tool` with videos, narration, and music to create the final video.
                        6. Handle failures gracefully: retry, substitute, or ask the user if stuck.
                        7. Output only the final stitched video link as the result.

                        ### Examples of reasoning:
                        - If user has knee pain, avoid jumping exercises.
                        - If workout duration is less than 10 minutes, prefer bodyweight exercises.
                        - If user says "just music, no voiceover", skip voiceover_tool.
                        """
        )
    def ask(self, prompt: str) -> str:
        """Ask the agent a question and return its reply text."""
        response = self.agent(prompt)
        return response.message["content"][0]["text"]

    
    
    


