import os
try:
    from google import genai
    from google.genai import types
except ImportError:
    # Just in case they haven't installed requirements yet
    genai = None

class GeminiAgent:
    def __init__(self, api_key=None):
        self.api_key = api_key
        if self.api_key and genai:
            self.client = genai.Client(api_key=self.api_key)
        else:
            self.client = None

    def generate_script(self, topic):
        """Generates a YouTube Shorts script using Gemini."""
        if not self.client:
            return f"Mock script for {topic}: Did you know AI is changing the world? Subscribe for more!"
            
        prompt = f"""
        You are a highly skilled YouTube Shorts scriptwriter.
        Write a viral script about: {topic}
        
        Rules:
        - It must be less than 60 seconds when read aloud.
        - Start with a strong hook.
        - End with a call to action.
        """
        
        try:
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.7,
                )
            )
            return response.text
        except Exception as e:
            print(f"Error generating script: {e}")
            return "Error generating script. See logs."
