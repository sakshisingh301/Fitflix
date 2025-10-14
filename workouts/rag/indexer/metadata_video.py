import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', '..'))

import json

def get_video_metadata():
    
    # Correct path: go up 2 levels from rag/indexer/ to reach workouts/, then into utils/
    json_file_path = os.path.join(os.path.dirname(__file__), '..', '..', 'utils', 'workouts-list_workout_videos.json')
    
    with open(json_file_path, 'r') as f:
        video_data_s3 = json.load(f)
    
    # Define metadata mapping for each exercise
    exercise_metadata = {
        "barbell bicep curl": {
            "difficulty_level": "beginner",
            "equipment_required": ["barbell"],
            "muscle_groups": ["biceps"]
        },
        "chest fly": {
            "difficulty_level": "intermediate", 
            "equipment_required": ["dumbbell", "bench"],
            "muscle_groups": ["chest", "shoulders"]
        },
        "pushups": {
            "difficulty_level": "beginner",
            "equipment_required": ["bodyweight"],
            "muscle_groups": ["chest", "triceps", "shoulders", "core"]
        },
        "russian twist": {
            "difficulty_level": "intermediate",
            "equipment_required": ["bodyweight", "medicine ball"],
            "muscle_groups": ["obliques", "core"]
        },
        "shoulder press": {
            "difficulty_level": "beginner",
            "equipment_required": ["dumbbell"],
            "muscle_groups": ["shoulders", "triceps"]
        }
    }
    
    # Enhance the video data with additional metadata
    enhanced_data = {"workout": []}
    
    for exercise in video_data_s3["workout"]:
        exercise_name = exercise["exercise_name"]
        enhanced_videos = []
        
        for video in exercise["videos"]:
            # Get metadata for this exercise
            metadata = exercise_metadata.get(exercise_name, {
                "difficulty_level": "unknown",
                "equipment_required": ["unknown"],
                "muscle_groups": ["unknown"]
            })
            
            # Create enhanced video entry
            enhanced_video = {
                "video_id": video["video_id"],
                "video_path": video["video_path"],
                "difficulty_level": metadata["difficulty_level"],
                "equipment_required": metadata["equipment_required"],
                "muscle_groups": metadata["muscle_groups"],
                "reps": video["reps"]
            }
            enhanced_videos.append(enhanced_video)
        
        enhanced_exercise = {
            "exercise_name": exercise_name,
            "videos": enhanced_videos
        }
        enhanced_data["workout"].append(enhanced_exercise)
    
    return enhanced_data

#