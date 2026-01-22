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
        return mock_response(), "No API Key provided - Mock Mode"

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
        return response.text, prompt
    
    except Exception as e:
        print(f"[ERROR] AI Connection failed: {e}")
        # Need to reconstruct prompt or pass generic specific failure message if prompt building failed before try block (unlikely here) 
        # But prompt is defined inside try block before this exception catching generally, 
        # unless client init fails. 
        # Safer to return "N/A" if prompt isn't defined yet, but here prompt is defined before network call.
        # However, if api_key check fails (lines 11-14), it returns early.
        return mock_response(), "AI Connection Error: " + str(e)

def mock_response():
    return (
        "AI COACH (OFFLINE MODE): Great job on the pass completion rate! "
        "Try to scan the field more before receiving the ball to improve forward play. "
        "Work on your defensive positioning to intercept more passes in the middle third."
    )