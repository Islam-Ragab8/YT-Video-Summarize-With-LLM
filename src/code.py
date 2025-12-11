from helpers.config import API_KEY
import google.generativeai as genai
genai.configure(api_key=API_KEY)
from youtube_transcript_api import YouTubeTranscriptApi


prompt="""
You are a helpful assistant that summarizes YouTube videos based on their transcripts.
Given the transcript of a YouTube video, provide a concise summary highlighting the main points discussed in the video."""

## Function to extract transcript from YouTube video
def extract_transcript(video_id_url: str) -> str:
    try:
       vedio_id=video_id_url.split("=")[1]

       transcript_list = YouTubeTranscriptApi.get_transcript(vedio_id)

       transcript_text = " ".join([entry['text'] for entry in transcript_list])

       return transcript_text

    except Exception as e:
        return f"Error retrieving transcript: {str(e)}"

## Function to generate response using Gemini Pro model
def generate_gemini_response(prompt: str,transcript_text: str) :
    response = genai.generate_text(
        model="gemini-pro",
        prompt=prompt,
        max_output_tokens=300,
        temperature=0.2,
        context=transcript_text
    )
    return response.text