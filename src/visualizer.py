import matplotlib.pyplot as plt
import numpy as np
from mplsoccer import Pitch
from matplotlib.lines import Line2D

def create_heatmap(df, output_path="heatmap.png"):
    print("[INFO] Generating Heatmap with Scatter...")
    # Use a modern dark theme pitch
    pitch = Pitch(pitch_type='statsbomb', pitch_color='#0e1117', line_color='#c7d5cc')
    fig, ax = pitch.draw(figsize=(10, 7))
    
    valid_coords = df[['X', 'Y']].dropna()
    
    # Professional style: KDE with shade, lower alpha overlay, 'magma' colormap looks premium
    # mplsoccer automatically handles clipping to pitch boundaries
    kde = pitch.kdeplot(
        valid_coords['X'], 
        valid_coords['Y'], 
        ax=ax, 
        cmap='magma', 
        fill=True, 
        levels=100,
        thresh=0.05,
        alpha=0.7
    )

    # Overlay Scatter Plot for precise touch rendering
    pitch.scatter(
        valid_coords['X'],
        valid_coords['Y'],
        ax=ax,
        c='white',
        edgecolors='#0e1117',
        s=40,
        alpha=0.5,
        zorder=2,
        label='Touch Events'
    )
    
    # Add a title with a modern font style
    plt.title("Player Heatmap | Intensity Zone", fontsize=18, color='#c7d5cc', pad=20, fontweight='bold')
    
    # Set figure background to match pitch for clean look
    fig.set_facecolor('#0e1117')
    
    plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor=fig.get_facecolor())
    plt.close()
    print(f"[INFO] Heatmap saved to {output_path}")

def create_passmap(df, output_path="passmap.png"):
    print("[INFO] Generating Enhanced Pass Map...")
    pitch = Pitch(pitch_type='statsbomb', pitch_color='#0e1117', line_color='#c7d5cc')
    fig, ax = pitch.draw(figsize=(10, 7))
    
    passes = df[df['Event'] == 'Pass'].copy()
    
    # Calculate Pass Length for dynamic width
    passes['Length'] = np.sqrt((passes['End_X'] - passes['X'])**2 + (passes['End_Y'] - passes['Y'])**2)
    
    # Iterate to draw individual arrows with dynamic styling
    for _, row in passes.iterrows():
        x, y, end_x, end_y = row['X'], row['Y'], row['End_X'], row['End_Y']
        outcome = row['Outcome']
        length = row['Length']
        
        # Determine Color: Gold for Final Third Entries (X < 80 -> End_X >= 80)
        # Final Third in StatsBomb (120 length) starts at x=80
        is_final_third_entry = (x < 80) and (end_x >= 80)
        
        if outcome == 'Success':
            if is_final_third_entry:
                color = '#FFD700' # Gold
                zorder = 4
            else:
                color = '#00ff00' # Green
                zorder = 3
        else:
            color = '#ff0038' # Red
            zorder = 2
            
        # Determine Width based on length (longer = slightly thicker)
        # Base width 2, adds up to 2.5 extra based on length/40
        width = 2 + (length / 30.0)
        
        pitch.arrows(
            x, y, end_x, end_y, 
            width=width, headwidth=width*2.2, 
            color=color, ax=ax, alpha=0.85, zorder=zorder
        )

    # Custom Legend
    legend_elements = [
        Line2D([0], [0], color='#00ff00', lw=2, label='Success'),
        Line2D([0], [0], color='#FFD700', lw=2, label='Final Third Entry'),
        Line2D([0], [0], color='#ff0038', lw=2, label='Failed')
    ]
    
    legend = ax.legend(
        handles=legend_elements,
        facecolor='#0e1117', 
        edgecolor='#c7d5cc', 
        labelcolor='#c7d5cc', 
        loc='upper left'
    )
    
    plt.title("Pass Network Distribution | Dynamic Width", fontsize=18, color='#c7d5cc', pad=20, fontweight='bold')
    fig.set_facecolor('#0e1117')
    
    plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor=fig.get_facecolor())
    plt.close()
    print(f"[INFO] Pass Map saved to {output_path}")