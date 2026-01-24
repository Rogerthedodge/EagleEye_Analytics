import os
import pandas as pd
import sys
import argparse

# Add src to path so we can import modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

import data_loader
import visualizer
import ai_coach
import pdf_reporter

def main():
    print("=== EagleEye Analytics Started ===")
    
    # Parse Command Line Arguments
    parser = argparse.ArgumentParser(description="EagleEye Analytics: Generate Soccer Match Reports")
    parser.add_argument("filename", nargs="?", help="Name of the CSV file in input/ (e.g., game1.csv)")
    args = parser.parse_args()

    # Define Paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.path.join(base_dir, 'input')
    output_dir = os.path.join(base_dir, 'output')
    
    # Ensure directories exist
    os.makedirs(input_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)

    # 1. Select CSV File Logic
    target_filename = "match_data.csv" # Default
    available_csvs = [f for f in os.listdir(input_dir) if f.endswith('.csv')]

    if args.filename:
        # Case A: User specified a file in CLI (e.g., "python main.py game2.csv")
        target_filename = args.filename
        if not target_filename.endswith('.csv'):
            target_filename += '.csv'
    elif len(available_csvs) > 0 and sys.stdin and sys.stdin.isatty():
        # Case B: Interactive Mode - Let user choose from list
        print("\n[INPUT] Available Data Files:")
        for i, f in enumerate(available_csvs):
            print(f"  [{i+1}] {f}")
        print(f"  [Enter] Default/New: {target_filename}")
        
        choice = input("Select # to analyze: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(available_csvs):
            target_filename = available_csvs[int(choice)-1]
            print(f"[INFO] Selected: {target_filename}")

    csv_path = os.path.join(input_dir, target_filename)
    profile_path = os.path.join(input_dir, "profile.jpg")
    
    # 2. Check for Data or Create Mock
    if not os.path.exists(csv_path):
        if target_filename == "match_data.csv":
            print(f"[INFO] '{target_filename}' not found. Generating mock data template...")
            data_loader.create_mock_data(csv_path)
            print(f"[INFO] Mock data saved to 'input/{target_filename}'.")
        else:
            print(f"[ERROR] File '{target_filename}' not found in input/ directory.")
            print(f"       Did you mean one of these? {available_csvs}")
            return
    else:
        print(f"[INFO] Using data file: {csv_path}")

    # 3. User Configuration (Player Name)
    if sys.stdin and sys.stdin.isatty():
        default_name = "Player"
        input_name = input(f"Enter Player Name [Default: {default_name}]: ").strip()
        player_name = input_name if input_name else default_name
    else:
        player_name = "Player"

    # Construct Output Filenames based on CSV name
    # e.g. game1.csv -> Roger_game1_Report.pdf
    file_tag = os.path.splitext(target_filename)[0].replace(' ', '_')
    player_tag = player_name.replace(' ', '_')
    
    pdf_filename = f"{player_tag}_{file_tag}_Report.pdf"
    pdf_path = os.path.join(output_dir, pdf_filename)
    
    heatmap_path = os.path.join(output_dir, f"{file_tag}_heatmap.png")
    passmap_path = os.path.join(output_dir, f"{file_tag}_passmap.png")

    # 4. Load Data
    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        print(f"[ERROR] Failed to read CSV: {e}")
        return
    
    print(f"[INFO] Loaded {len(df)} rows.")

    # 5. Calculate Stats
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

    # 6. Generate Visualizations
    visualizer.create_heatmap(df, heatmap_path)
    visualizer.create_passmap(df, passmap_path)

    # 7. Get AI Feedback
    ai_feedback, ai_prompt = ai_coach.get_tactical_analysis(
        stats_dict=stats, 
        raw_data=df.to_dict('records'), 
        player_name=player_name
    )
    print(f"\n[AI COACH SAYS]:\n{ai_feedback}\n")
    
    # Save prompt record
    prompt_record_path = os.path.join(output_dir, "ai_prompt_record.txt")
    try:
        with open(prompt_record_path, "a", encoding="utf-8") as f: # Append mode for logs
            f.write(f"\n=== RECORD: {target_filename} ===\n")
            f.write(f"Player: {player_name}\n")
            f.write(f"Generated: {pd.Timestamp.now()}\n")
            f.write(f"--- Full Prompt ---\n{ai_prompt}\n")
            f.write(f"--- AI Response ---\n{ai_feedback}\n")
            f.write("-" * 40 + "\n")
    except Exception: pass

    # 8. Build PDF Report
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