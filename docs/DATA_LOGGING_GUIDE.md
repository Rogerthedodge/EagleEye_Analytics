# eagleeye_analytics Data Logging Guide

This guide explains how to manually tag match events from video footage into the `match_data.csv` format required by the analytics engine.

## 1. CSV File Structure

Open `match_data.csv` in Excel or Google Sheets. The file **must** have these exact headers:

| Column | Description | Mandatory? |
| :--- | :--- | :--- |
| **Time** | Minute of the match (e.g., `12`, `45`). | Yes |
| **Event** | Type of action. Common values: `Pass`, `Shot`, `Tackle`, `Dribble`, `Interception`, `Clearance`. | Yes |
| **X** | Start X coordinate (0-120). Position along the length of the field. | Yes |
| **Y** | Start Y coordinate (0-80). Position along the width of the field. | Yes |
| **End_X** | End X coordinate. Where the ball/action finished. | For Passes/Shots/Dribbles |
| **End_Y** | End Y coordinate. Where the ball/action finished. | For Passes/Shots/Dribbles |
| **Outcome** | Result of the action. Must be `Success` or `Fail` (or specific like `Saved`, `Goal`). | Yes |

---

## 2. Understanding the Coordinate System (StatsBomb Format)

We use a standard **120 x 80** coordinate system.
*   **Attack Direction:** always **Left to Right**.
*   **Origin (0,0):** Top-Left Corner (Defensive Corner Flag).

### Visual Grid

**X-Axis (Length): 0 to 120**
*   **0**: Own Goal Line
*   **18**: Own Penalty Box Line
*   **60**: Half-way Line
*   **102**: Opponent Penalty Box Line
*   **120**: Opponent Goal Line

**Y-Axis (Width): 0 to 80**
*   **0**: Left Touchline (Looking from behind own goal)
*   **40**: Center of the Pitch (The center spot)
*   **80**: Right Touchline

### Quick Reference Table regarding position
| Position on Pitch | X Estimate | Y Estimate |
| :--- | :--- | :--- |
| Own Goalkeeper | 5 | 40 |
| Right Back (Defending) | 20 | 70 |
| Center Circle | 60 | 40 |
| Right Winger (Attacking) | 100 | 70 |
| Penalty Spot (Opponent) | 108 | 40 |

---

## 3. How to Log Data (Step-by-Step)

1.  **Open your video** and your CSV editor side-by-side.
2.  **Watch closely for "Roger".** Only log events where he is involved.
3.  **When he does an action (e.g., makes a pass):**
    *   **Pause** the video.
    *   **Time:** Check the clock (e.g., `14` mins).
    *   **Event:** Write `Pass`.
    *   **X, Y:** Look at where his feet are.
        *   Is he near the half-way line? -> X = `60`.
        *   Is he in the center? -> Y = `40`.
    *   **End_X, End_Y:** Look where the ball goes next.
        *   Did he pass it forward to the striker? -> End_X = `90`.
        *   Did it go slightly left? -> End_Y = `30`.
    *   **Outcome:** Did the teammate receive it? -> `Success`. Did an opponent intercept? -> `Fail`.

## 4. Examples

### Scenario A: Successful Forward Pass
*Roger receives the ball in the center circle and passes it to the right winger.*
```csv
Time,Event,X,Y,End_X,End_Y,Outcome
23,Pass,60,40,90,70,Success
```

### Scenario B: Defensive Tackle
*Roger runs back to his own penalty box and tackles an opponent.*
*Note: For tackles, End_X/End_Y are not strictly needed, you can leave blank or use same as Start.*
```csv
Time,Event,X,Y,End_X,End_Y,Outcome
35,Tackle,15,30,,,Success
```

### Scenario C: Shot on Goal
*Roger shoots from outside the box (25 yards out) towards the center of goal, but it goes over.*
```csv
Time,Event,X,Y,End_X,End_Y,Outcome
67,Shot,95,40,120,40,Fail
```

## 5. Pro Tips for Efficiency
*   Don't worry about being 100% perfect with coordinates. An estimate is fine.
*   **Focus on Passes:** These generate the most interesting maps.
*   **Outcome Matters:** Ensure you type `Success` (Capital S) exactly, as the code looks for this specific word to color the arrows green.
