from flask import Flask,request,jsonify
import ipl

app = Flask(__name__)

# define the home page
@app.route("/")
def home():
    return "Hello, World!"

#API:1 teams API (all the teams who played at least one match in IPL)
@app.route("/api/teams")
def teamsAPI():
    teams = ipl.teamsAPI()
    return jsonify(teams)

#API:2 teamvsteam API (total matches played between two teams, team1 and team2's match details)
@app.route("/api/teamvsteam")
def teamvsteamAPI():
    team1 = request.args.get('team1')       #NOTE: we are using 'get' method because we want to use query parameters to pass and receive team1 and team2 values
    team2 = request.args.get('team2')       #e.g. http://127.0.0.1:5000/api/teamvsteam?team1=Sunrisers%20Hyderabad&team2=Mumbai%20Indians
    teamvsteam = ipl.teamvsteamAPI(team1, team2)
    return jsonify(teamvsteam)





app.run(debug=True)