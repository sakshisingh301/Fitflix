import boto3
import json
import os
import re

def get_workout_videos_json(bucket_name: str, save_to_file: bool = True):
    """
    Fetches workout videos from an S3 bucket and organizes them into JSON grouped by exercise name.
    Expects filenames like 'barbell_biceps_curl_3_reps.mp4'.

    Args:
        bucket_name (str): Your S3 bucket name (e.g. 'workouts_list').
        save_to_file (bool): Whether to save output JSON to a file. Default = True.

    Returns:
        dict: Structured JSON with exercises, videos, and reps.
    """
    s3 = boto3.client("s3")
    paginator = s3.get_paginator("list_objects_v2")

    workout_data = {}

    print(f"Scanning bucket '{bucket_name}' for workout videos")

    for page in paginator.paginate(Bucket=bucket_name):
        for obj in page.get("Contents", []):
            key = obj["Key"]

            # Skip folders and non-video files
            if key.endswith("/") or not key.lower().endswith((".mp4", ".mov", ".avi", ".mkv", ".webm")):
                continue

            filename = os.path.basename(key)
            name_without_ext = os.path.splitext(filename)[0]  # remove .mp4

            # Match filenames like: barbell_biceps_curl_3_reps
            match = re.match(r"(.+?)_([0-9]+)_reps", name_without_ext)
            if not match:
                print(f"Skipping file (unexpected format): {filename}")
                continue

            exercise_name_raw, reps_str = match.groups()
            exercise_name = exercise_name_raw.replace("_", " ").strip()
            reps = int(reps_str)

            # Create metadata with S3 URI
            video_entry = {
                "video_id": name_without_ext,
                "video_path": f"s3://{bucket_name}/{key}",
                "reps": reps
            }

            # Group by exercise name
            workout_data.setdefault(exercise_name, []).append(video_entry)

    # Convert to final JSON structure
    final_output = {
        "workout": [
            {"exercise_name": name, "videos": videos}
            for name, videos in workout_data.items()
        ]
    }

    # Save to JSON file if requested
    if save_to_file:
        file_name = f"{bucket_name}_workout_videos.json"
        with open(file_name, "w") as f:
            json.dump(final_output, f, indent=2)
        print(f"JSON saved to {file_name}")

    print(f"Found {len(final_output['workout'])} exercises in total.")
    return final_output


# Example usage
if __name__ == "__main__":
    data = get_workout_videos_json(bucket_name="workouts-list")
    print(json.dumps(data, indent=2))
