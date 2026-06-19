from fastapi import FastAPI, HTTPException
from data_model import get_team_stats, get_all_teams

# Initialize the API
app = FastAPI(
    title="Premier League Analytics API",
    description="An API serving offensive efficiency metrics for Premier League teams.",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Premier League Analytics API. Go to /docs to test the endpoints."}

@app.get("/teams")
def list_teams():
    """Retrieve a list of all available teams."""
    teams = get_all_teams()
    return {"teams": teams}

@app.get("/team-stats/{team_name}")
def team_stats(team_name: str):
    """
    Retrieve xG, Goals, and Efficiency for a specific team.
    Example URL path: /team-stats/Arsenal
    """
    stats = get_team_stats(team_name)
    
    # If the team isn't found, return a standard 404 Error
    if stats is None:
        raise HTTPException(status_code=404, detail=f"Data for team '{team_name}' not found.")
        
    return stats