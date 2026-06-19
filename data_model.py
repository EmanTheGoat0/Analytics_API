import pandas as pd

# Simulating the Premier League dataset
data = {
    'Team': ['Arsenal', 'Manchester City', 'Liverpool', 'Aston Villa', 'Tottenham', 'Chelsea', 'Newcastle', 'Manchester United'],
    'xG': [75.5, 82.1, 78.4, 62.0, 65.2, 70.1, 64.5, 55.2],
    'Goals': [80, 85, 82, 68, 62, 73, 65, 52]
}

df = pd.DataFrame(data)

# Calculate the Offensive Efficiency (Goals - xG)
df['Efficiency'] = round(df['Goals'] - df['xG'], 2)

def get_all_teams():
    """Returns a list of all teams currently in the dataset."""
    return df['Team'].tolist()

def get_team_stats(team_name: str):
    """
    Searches the dataframe for a specific team and returns their stats.
    """
    # Filter the data (case-insensitive)
    team_data = df[df['Team'].str.lower() == team_name.lower()]
    
    # Return None if the team doesn't exist in our data
    if team_data.empty:
        return None
    
    # Convert that specific row of data into a dictionary for the API
    return team_data.iloc[0].to_dict()