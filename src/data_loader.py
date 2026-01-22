import pandas as pd
import numpy as np
import os

def create_mock_data(filename="match_data.csv"):
    """
    Generates a mock CSV file with realistic soccer data for a midfielder.
    StatsBomb Coordinates: X (0-120), Y (0-80).
    """
    columns = ['Time', 'Event', 'X', 'Y', 'End_X', 'End_Y', 'Outcome']
    data = [
        # Time, Event, X, Y, End_X, End_Y, Outcome
        [5, 'Pass', 40, 40, 60, 20, 'Success'],   
        [8, 'Pass', 50, 30, 70, 70, 'Success'],   
        [12, 'Tackle', 30, 40, np.nan, np.nan, 'Success'], 
        [15, 'Pass', 60, 40, 100, 40, 'Fail'],    
        [22, 'Pass', 45, 10, 55, 20, 'Success'],  
        [28, 'Dribble', 50, 40, 65, 45, 'Success'], 
        [29, 'Pass', 65, 45, 90, 50, 'Success'],  
        [33, 'Tackle', 35, 60, np.nan, np.nan, 'Fail'], 
        [41, 'Pass', 55, 50, 85, 10, 'Success'],  
        [45, 'Shot', 105, 40, 120, 38, 'Saved'],  
        [52, 'Pass', 30, 20, 40, 30, 'Success'],  
        [55, 'Pass', 60, 60, 65, 75, 'Fail'],     
        [60, 'Interception', 40, 50, np.nan, np.nan, 'Success'], 
        [62, 'Pass', 40, 50, 70, 40, 'Success'],  
        [68, 'Pass', 80, 10, 75, 20, 'Success'],  
        [75, 'Tackle', 25, 35, np.nan, np.nan, 'Success'], 
        [78, 'Pass', 30, 35, 90, 70, 'Fail'],     
        [82, 'Pass', 50, 50, 55, 45, 'Success'],  
        [85, 'Dribble', 70, 20, 80, 10, 'Fail'],  
        [89, 'Pass', 60, 40, 110, 40, 'Success'], 
    ]
    df = pd.DataFrame(data, columns=columns)
    df.to_csv(filename, index=False)
    print(f"[INFO] Mock data created successfully: {filename}")
    return df

def load_data(filename="match_data.csv"):
    if not os.path.exists(filename):
        print(f"[WARN] {filename} not found. Generating new mock data...")
        return create_mock_data(filename)
    return pd.read_csv(filename)