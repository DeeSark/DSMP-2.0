import numpy as np
import pandas as pd


matches = pd.read_csv('./data/ipl.csv')
print(matches.head())

# creating teams API function that returns a list of teams played in IPL
def teamsAPI():
    teams = matches['Team1'].unique()
    teams_dict = {
        'teams': list(teams)
    }
    return teams_dict

# print(teamsAPI())

# creating teamvsteam API function that returns total matches played between two teams, team1 and team2's match details
def teamvsteamAPI(team1, team2):
    valid_teams = matches['Team1'].unique()
    
    if team1 in valid_teams and team2 in valid_teams:
        temp_df = matches[(matches['Team1'] == team1) & (matches['Team2'] == team2) | (matches['Team1'] == team2) & (matches['Team2'] == team1)]
        team1_wins = temp_df[temp_df['WinningTeam'] == team1].shape[0]
        team2_wins = temp_df[temp_df['WinningTeam'] == team2].shape[0]
        return {
            'total_matches': temp_df.shape[0],
            team1: team1_wins,
            team2: team2_wins,
            'draw' : temp_df.shape[0] - (team1_wins + team2_wins)
        }
    else:
        return{
            'error': 'Invalid Team Name'
        }