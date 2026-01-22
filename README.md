# EagleEye Analytics 🦅⚽

EagleEye Analytics is a professional-grade Python library for analyzing soccer match performance. It transforms raw StatsBomb-style event data into comprehensive PDF match reports, featuring tactical heatmaps, pass network visualizations, and AI-powered coaching feedback.

## ✨ Features

*   **Professional Visualizations**:
    *   **Heatmaps**: Dark-themed density plots with scatter overlays for precise touch locations.
    *   **Pass Maps**: Dynamic arrow widths based on pass length, with color-coding for Success (Green), Failure (Red), and **Final Third Entries (Gold)**.
*   **AI Coach Integration**: Leverages Google's **Gemini 3 Flash** model to provide personalized tactical advice based on match stats.
*   **PDF Reporting**: Generates a polished PDF including profile picture, key stats, and all visual insights.
*   **Modular Design**: Structured for reuse and extensibility.

## 🚀 Quick Start

### 1. Prerequisites
*   Python 3.10+ installed.
*   A Google Cloud API Key (for Gemini AI). [Get one here](https://aistudio.google.com/app/apikey).

### 2. Installation

Clone the repository and verify you are in the project folder:

```bash
cd EagleEye_Analytics
```

**Setup Virtual Environment:**

1.  Create a virtual environment:
    ```bash
    python -m venv venv
    source venv/bin/activate  # Windows: venv\Scripts\activate
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### 3. Configuration

1.  Create a `.env.local` file in the root directory (if not exists).
2.  Add your Google API Key:
    ```env
    GOOGLE_API_KEY=your_actual_api_key_here
    ```

### 4. Running the Analysis

Run the main script:
```bash
python main.py
```

*   **Interactive Mode**: You will be prompted to enter the Player Name (e.g., "Roger").
*   **Data Generation**:
    *   If no data exists, the system automatically creates a **mock `match_data.csv`** in the `input/` folder.
    *   It also looks for a `profile.jpg` in `input/` to add to the report.

### 5. Check Results

Go to the `output/` folder to find:
*   `[Player_Name]_Match_Report.pdf`
*   `heatmap.png` & `passmap.png`
*   `ai_prompt_record.txt` (Log of what was sent to the AI)

---

## 📂 Data Preparation

To analyze your own matches, edit the file `input/match_data.csv`.

**Format:**
StatsBomb Coordinates (X: 0-120, Y: 0-80).

| Column | Example | Description |
| :--- | :--- | :--- |
| `Time` | `12` | Minute of the event |
| `Event` | `Pass` | Type (Pass, Tackle, Shot, etc.) |
| `X`, `Y` | `60, 40` | Start location |
| `End_X`, `End_Y` | `90, 70` | End location (for passes) |
| `Outcome` | `Success` | Must be 'Success' or 'Fail' |

👉 **Read the full guide:** [docs/DATA_LOGGING_GUIDE.md](docs/DATA_LOGGING_GUIDE.md)

---

## 🛠 Project Structure

```
EagleEye_Analytics/
├── src/                # Core logic
│   ├── ai_coach.py     # Gemini AI integration
│   ├── visualizer.py   # mplsoccer plotting
│   ├── pdf_reporter.py # PDF generation
│   └── data_loader.py  # Data handling
├── input/              # Input files (CSV, Profile Pic)
├── output/             # Generated Reports & Images
├── docs/               # Guides & Documentation
├── main.py             # Entry point
└── requirements.txt    # Dependencies
```
