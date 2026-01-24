import os
from google import genai
from dotenv import load_dotenv

# Load environment variables explicitly from .env.local
load_dotenv('.env.local')

def get_tactical_analysis(stats_dict=None, raw_data=None, player_name="Player"):
    """
    Get tactical analysis from AI coach.
    
    Args:
        stats_dict: Dictionary containing aggregated statistics (optional, fallback)
        raw_data: List of raw event data dictionaries (preferred for detailed analysis)
        player_name: Name of the player
    """
    print("[INFO] Contacting AI Coach...")
    api_key = os.getenv('GOOGLE_API_KEY')

    if not api_key:
        print("[WARN] GOOGLE_API_KEY not found. Using Mock AI Response.")
        return mock_response(), "No API Key provided - Mock Mode"

    try:
        # Initialize the new SDK client
        client = genai.Client(api_key=api_key)

        prompt = (
                "Act as a professional soccer coach analyzing match data.\n\n"
                f"Player: {player_name} (High School Midfielder)\n\n"
                "FIELD COORDINATES:\n"
                "- X-axis: 0 (own goal) to 120 (opponent goal)\n"
                "- Y-axis: 0 (left sideline) to 80 (right sideline)\n"
                "- Center of field: X=60, Y=40\n\n"
                f"RAW MATCH DATA:\n{raw_data}\n\n"
                "Provide 4-5 sentences of constructive feedback."
        )

        # Generate content using the new method signature
        response = client.models.generate_content(
            model='gemini-3-flash-preview',
            contents=prompt
        )
        return response.text, prompt
    
    except Exception as e:
        print(f"[ERROR] AI Connection failed: {e}")
        return mock_response(), "AI Connection Error: " + str(e)

def mock_response():
    return (
        "AI COACH (OFFLINE MODE): Great job on the pass completion rate! "
        "Try to scan the field more before receiving the ball to improve forward play. "
        "Work on your defensive positioning to intercept more passes in the middle third."
    )