from strands import tool

@tool
def generate_personalized_workout_plan(
    user_prompt: str,
    age: int,
    gender: str,
    height: float,
    weight: float,
    bmi: float,
    fitness_level: str,
    primary_goal: str,
    equipment_access: str,
    workout_preference: str,
    workout_duration: str,
    workout_intensity: str
):
    """
    Generate a personalized workout plan based on user data and fitness goals.
    Returns a structured JSON plan that includes exercises, sets, reps, rest periods, and tips.
    """
    
    # --- Context-rich prompt for the Bedrock model ---
    prompt = f"""
You are a professional certified fitness trainer and workout planner.

Your task is to create a **personalized single-day workout plan** based on the following user details:

- User input / notes: {user_prompt}
- Age: {age}
- Gender: {gender}
- Height (cm): {height}
- Weight (kg): {weight}
- BMI: {bmi}
- Fitness Level: {fitness_level} (e.g., beginner, intermediate, advanced)
- Primary Goal: {primary_goal} (e.g., fat loss, muscle gain, endurance, flexibility)
- Equipment Access: {equipment_access} (e.g., full gym, dumbbells only, home workouts)
- Workout Preference: {workout_preference} (e.g., cardio, strength, HIIT, yoga)
- Workout Duration per session: {workout_duration} minutes
- Workout Intensity: {workout_intensity} (e.g., low, moderate, high)

🎯 **Output Requirements:**
Generate a **JSON-formatted workout plan for ONE DAY ONLY** following this schema:

{{
  "goal": "<primary goal>",
  "plan_summary": "<1–2 sentence overview of today's workout>",
  "focus": "<muscle group or workout theme for today>",
  "exercises": [
      {{
          "name": "<exercise name>",
          "sets": <number>,
          "reps": <number or 'time-based'>,
          "rest_time_seconds": <number>,
          "equipment": "<equipment used>",
          "muscle_targeted": "<primary muscle group targeted>"
      }},
      {{
          "name": "<exercise name>",
          "sets": <number>,
          "reps": <number or 'time-based'>,
          "rest_time_seconds": <number>,
          "equipment": "<equipment used>",
          "muscle_targeted": "<primary muscle group targeted>"
      }}
  ],
  "total_duration_minutes": <estimated total time>,
  "tips": [
      "Tip 1",
      "Tip 2",
      "Tip 3"
  ]
}}

💡 **Guidelines:**
- Create a workout plan for ONE DAY only, not multiple days.
- Include 5-10 exercises appropriate for the duration and fitness level.
- Match intensity and duration with user's fitness level and age.
- Use only the available equipment specified.
- Ensure proper rest periods between sets based on intensity.
- For each exercise, specify the primary muscle group targeted.
- If the user is a beginner, include warm-up and cool-down exercises.
- Make sure total duration matches the requested workout duration.

Now, return ONLY the JSON workout plan.
    """

    return {"generated_prompt": prompt}
