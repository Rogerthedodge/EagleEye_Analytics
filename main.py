import os
import pandas as pd
import sys

# Add src to path so we can import modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

import data_loader
import visualizer
import ai_coach
import pdf_reporter

def main():
    print("=== EagleEye Analytics Started ===")
    
    # Define Paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.path.join(base_dir, 'input')
    output_dir = os.path.join(base_dir, 'output')
    
    # Ensure directories exist
    os.makedirs(input_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)
    
    csv_path = os.path.join(input_dir, "match_data.csv")
    profile_path = os.path.join(input_dir, "profile.jpg")
    
    heatmap_path = os.path.join(output_dir, "heatmap.png")
    passmap_path = os.path.join(output_dir, "passmap.png")
    
    # 1. User Configuration
    # We use a default if running non-interactively, or ask user
    # For automation safety, we'll check if we are in an interactive TTY, else default
    if sys.stdin and sys.stdin.isatty():
        player_name = input("Enter Player Name [Default: Player]: ").strip()
    else:
        player_name = "Player"
        
    if not player_name:
        player_name = "Player"
        
    pdf_filename = f"{player_name.replace(' ', '_')}_Match_Report.pdf"
    pdf_path = os.path.join(output_dir, pdf_filename)

    # 2. Check for Data or Create Mock
    if not os.path.exists(csv_path):
        print(f"[INFO] '{csv_path}' not found. Generating mock data template...")
        data_loader.create_mock_data(csv_path)
        print(f"[INFO] Mock data saved to 'input/match_data.csv'.\n       You can edit this CSV to input real match data.")
    else:
        print(f"[INFO] Found existing data: {csv_path}")

    # 3. Load Data
    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        print(f"[ERROR] Failed to read CSV: {e}")
        return
    
    # Display format guidance for the user
    print(f"[INFO] Loaded {len(df)} rows.")

    # 4. Calculate Stats
    total_passes = len(df[df['Event'] == 'Pass'])
    succ_passes = len(df[(df['Event'] == 'Pass') & (df['Outcome'] == 'Success')])
    pass_acc = round((succ_passes / total_passes * 100), 1) if total_passes > 0 else 0
    total_tackles = len(df[df['Event'] == 'Tackle'])
    succ_tackles = len(df[(df['Event'] == 'Tackle') & (df['Outcome'] == 'Success')])
    
    stats = {
        "Total Actions": len(df),
        "Total Passes": total_passes,
        "Pass Accuracy": f"{pass_acc}%",
        "Tackles Won": f"{succ_tackles} / {total_tackles}"
    }
    print(f"[INFO] Stats Calculated: {stats}")

    # 5. Generate Visualizations
    visualizer.create_heatmap(df, heatmap_path)
    visualizer.create_passmap(df, passmap_path)

    # 6. Get AI Feedback
    # Pass player name to AI for personalized sounding feedback
    ai_feedback = ai_coach.get_tactical_analysis(stats, player_name=player_name)
    print(f"\n[AI COACH SAYS]:\n{ai_feedback}\n")

    # 7. Build PDF Report
    # Pass profile path (if exists) and player name
    current_profile = profile_path if os.path.exists(profile_path) else None
    
    pdf_reporter.create_report(
        stats=stats, 
        heatmap_path=heatmap_path, 
        passmap_path=passmap_path, 
        ai_text=ai_feedback, 
        profile_img=current_profile,
        player_name=player_name,
        output_filename=pdf_path
    )

    print(f"=== EagleEye Analytics Complete ===")
    print(f"[OUTPUT] Report saved to: {pdf_path}")

if __name__ == "__main__":
    main()