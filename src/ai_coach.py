import os
from google import genai
from dotenv import load_dotenv

# Load environment variables explicitly from .env.local
load_dotenv('.env.local')

def get_tactical_analysis(stats_dict, player_name="Player"):
    print("[INFO] Contacting AI Coach...")
    api_key = os.getenv('GOOGLE_API_KEY')

    if not api_key:
        print("[WARN] GOOGLE_API_KEY not found. Using Mock AI Response.")
        return mock_response()

    try:
        # Initialize the new SDK client
        client = genai.Client(api_key=api_key)

        prompt = (
            "Act as a professional soccer coach. "
            f"Based on these stats for a high school midfielder named {player_name}: {stats_dict}, "
            "provide 3 sentences of constructive tactical feedback. "
            "Focus on passing efficiency and defensive contribution."
        )

        # Generate content using the new method signature
        response = client.models.generate_content(
            model='gemini-3-flash-preview',
            contents=prompt
        )
        return response.text
    
    except Exception as e:
        print(f"[ERROR] AI Connection failed: {e}")
        return mock_response()

def mock_response():
    return (
        "AI COACH (OFFLINE MODE): Great job on the pass completion rate! "
        "Try to scan the field more before receiving the ball to improve forward play. "
        "Work on your defensive positioning to intercept more passes in the middle third."
    )