from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def create_report(stats, heatmap_path, passmap_path, ai_text, profile_img=None, player_name="Player", output_filename="Match_Report.pdf"):
    print(f"[INFO] compiling PDF Report: {output_filename}...")
    c = canvas.Canvas(output_filename, pagesize=letter)
    width, height = letter

    # Title
    c.setFont("Helvetica-Bold", 24)
    c.drawString(50, height - 50, "EagleEye Analytics: Match Report")

    # Profile Image (Top Right)
    if profile_img and os.path.exists(profile_img):
        try:
            # Draw image ~ 80x80 pixels
            c.drawImage(profile_img, width - 140, height - 110, width=90, height=90, preserveAspectRatio=True, mask='auto')
        except Exception as e:
            print(f"[WARN] Failed to load profile image: {e}")

    c.setFont("Helvetica", 12)
    c.drawString(50, height - 70, f"Player: {player_name} | Position: Midfielder")
    c.line(50, height - 80, width - 50, height - 80)

    # Stats
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 110, "Key Performance Indicators:")
    c.setFont("Helvetica", 12)
    y_pos = height - 130
    for key, value in stats.items():
        c.drawString(70, y_pos, f"- {key}: {value}")
        y_pos -= 20

    # Images
    if heatmap_path:
        try:
            c.drawImage(heatmap_path, 50, height - 420, width=250, height=175)
            c.drawString(130, height - 435, "Heatmap")
        except Exception: pass
    if passmap_path:
        try:
            c.drawImage(passmap_path, 310, height - 420, width=250, height=175)
            c.drawString(400, height - 435, "Pass Map")
        except Exception: pass

    # AI Analysis
    text_start_y = height - 480
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, text_start_y, "AI Coach's Analysis:")
    c.setFont("Helvetica-Oblique", 11)
    text_object = c.beginText(50, text_start_y - 20)
    
    # Handle None or empty AI text
    if not ai_text:
        ai_text = "AI analysis unavailable."
        
    words = ai_text.split()
    line = ""
    for word in words:
        if c.stringWidth(line + word) < (width - 100):
            line += word + " "
        else:
            text_object.textLine(line)
            line = word + " "
    text_object.textLine(line)
    c.drawText(text_object)
    
    c.save()
    print(f"[SUCCESS] PDF generated: {output_filename}")