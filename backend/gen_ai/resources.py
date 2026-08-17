from flask_restful import  Resource
from flask import  request
import google.generativeai as genai
from youtube_transcript_api import YouTubeTranscriptApi
import os
from dotenv import load_dotenv
from backend.utils import get_video_id
from googleapiclient.discovery import build
import json

load_dotenv()
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

youtube_api_key = os.environ.get("YOUTUBE_API_KEY")
youtube = build('youtube', 'v3', developerKey=youtube_api_key)

class GenerateLessonSummary(Resource):
    def post(self):
        data= request.get_json()
        lesson_link = data['lesson_link']
        if not lesson_link:
            return {'message': 'No lesson link'}, 400

        try:
            video_id = get_video_id(lesson_link)
            if not video_id:
                return {'message': 'Could not get the video id - please check the link'}, 400

            youtube_api = YouTubeTranscriptApi()
            transcript_obj = youtube_api.fetch(video_id=video_id)
            transcript_list = transcript_obj.snippets
            full_transcript = "".join(element.text for element in transcript_list)
        except Exception as e:
            return {'error': str(e)}, 400
        if not full_transcript:
            return {'message': 'There is no transcript available for this video'}, 400

        prompt = f"""
            Provide a concise, easy to read summary of the following text in within 250 words
            {full_transcript}
        """

        try:
            response = model.generate_content(prompt)
            generated_summary = response.text.strip()

            if generated_summary:
                return {"summary":generated_summary},200
            else:
                return {'message': 'Failed to get the summary notes.'}, 400
        except Exception as e:
            return {'error': f"error occurred while generating notes {str(e)}"}, 400


class RecommendYoutube(Resource):
    def post(self):
        data= request.get_json()
        user_mood = data["mood"]
        if not user_mood:
            return {'message': "User's mood was not included in the body" }, 400
        response_type_prompt =f"""
                        Generate 3 distinct and relevant search queries for YouTube to find videos that would be helpful for this user
                        and related to the content given above. And do not provide videos that may have 18+ content.
                        
                        Provide the queries as a JSON array of strings. Do not include any other text.
                        For example: ["motivational video for students", "mindfulness exercise", "funny videos to cheer you up"]"""
        if user_mood.lower() == "happy":
            prompt = f"""user is happy. Recommend a joyful video, maybe a joyful song, science facts and the video duration
                        should not exceed 5 minutes.
                        """+response_type_prompt
        elif user_mood.lower() == "sad":
            prompt = f"""
                        user is sad. Recommend a motivational speech, some fun facts or fun science, funny comedy videos
                    And the video should not exceed 10 minutes.
                    """+response_type_prompt
        elif user_mood.lower() == "tired":
            prompt = f"""
                        user is tired. Recommend videos to energize them like make them dance or quizzes or math problems or 
                        riddles or a meditation video.          
                """+response_type_prompt
        else:
            prompt = f"""
                        user is feeling {user_mood}. Recommend videos for that mood.
                    """

        try:
            response = model.generate_content(prompt)
            ai_response_text=response.text.strip()
            try:
                ai_response_text = ai_response_text[7:-3].strip()
                search_queries = json.loads(ai_response_text)
            except json.JSONDecodeError as e:
                return {"error": f"The AI provided an invalid response format. Please try again. {str(e)}"}, 500
        except Exception as e:
            raise e

        recommended_videos = []
        for query in search_queries:
            search_request = youtube.search().list(
                q=query,
                part="snippet",
                type="video",
                maxResults=1,
            )
            search_response = search_request.execute()
            for item in search_response['items']:
                video_id = item['id']['videoId']
                recommended_videos.append({
                    "title": item['snippet']['title'],
                    "thumbnail": item['snippet']['thumbnails']['high']['url'],
                    "video_url": f"https://www.youtube.com/watch?v={video_id}"
                })
        return {'recommendations':recommended_videos},200