from rest_framework.response import Response
from rest_framework.decorators import api_view
from workouts.agent.strands_agent import StrandsAgentBedrock


@api_view(["POST"])
def generate_video(request):
    ##call strand_agent.py(passing system prompt, calling tools)
    ##save response to DB
    agent = StrandsAgentBedrock()
    data = request.data 
    user_prompt = data.get("user_prompt")
    age = data.get("age")
    gender = data.get("gender")
    height = data.get("height")
    weight = data.get("weight")
    bmi = data.get("bmi")
    fitness_level=data.get("fitness_level")
    primary_goal=data.get("primary_goal")
    equipment_access=data.get("equipment_access")
    workout_preference = data.get("workout_preference")
    workout_duration = data.get("workout_duration")
    workout_intensity = data.get("workout_intensity")
    
    answer = agent.ask(user_prompt)

    print("Agent response:", answer)
    ##
#
    return Response({
        "status": "success",
        "message": "Data received successfully",
        "received_data": data
    })



# Create your views here.
