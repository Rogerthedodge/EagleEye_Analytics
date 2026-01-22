# Version 1

Feat: Implement EagleEye Analytics - A Modular Soccer Analysis Engine

This project implements a complete, modular Python library (`EagleEye_Analytics`) for generating professional soccer match reports from StatsBomb-style event data.

**Key Features Implemented:**

1.  **Modular Architecture (`src/`):**
    *   `data_loader.py`: Generates mock midfielder data or loads standard CSVs.
    *   `visualizer.py`: Creates professional `mplsoccer` visualizations.
        *   *Heatmap*: Dark themed, `magma` colormap, clipped KDE, touch-event scatter overlay.
        *   *Pass Map*: Dynamic arrow width based on length. Highlights "Final Third Entries" in Gold, Success in Green, Failures in Red.
    *   `ai_coach.py`: Integrates `google-genai` (Gemini 3 Flash) to generate tactical feedback based on calculated stats. Returns both response and raw prompt for auditing.
    *   `pdf_reporter.py`: Compiles a PDF report with stats, charts, AI feedback, and a dynamic profile picture.

2.  **Workflow & Organization:**
    *   **Input Management (`input/`)**: Automatically checks for `match_data.csv` and `profile.jpg`.
    *   **Output Management (`output/`)**: Saves generated `Match_Report.pdf`, chart images, and an `ai_prompt_record.txt` log.
    *   **User Interaction**: Dynamic CLI prompts for player name (defaults to "Player" for generic use).

3.  **Documentation:**
    *   `docs/DATA_LOGGING_GUIDE.md`: Comprehensive guide on how to manually tag video events into the compatible CSV format.

**Tech Stack:**
*   Python 3.12+
*   `mplsoccer` 
*   `matplotlib`
*   `pandas`
*   `reportlab`
*   `google-genai`
*   `python-dotenv`


