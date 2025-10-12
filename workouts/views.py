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
    full_prompt = f"""
    Please generate a personalized workout plan based on the following information:
    User Request: {user_prompt}
    Age: {age}
    Gender: {gender}
    Height: {height} cm
    Weight: {weight} kg
    BMI: {bmi}
    Fitness Level: {fitness_level}
    Primary Goal: {primary_goal}
    Equipment Access: {equipment_access}
    Workout Preference: {workout_preference}
    Workout Duration: {workout_duration} minutes
    Workout Intensity: {workout_intensity}
    """
    print("Full prompt to the agent for workout plan :", full_prompt)
    




    
    answer = agent.ask(full_prompt)

    print("Agent response:", answer)
    ##
#
    return Response({
        "status": "success",
        "message": "Data received successfully",
        "received_data": answer
    })



# Create your views here.
