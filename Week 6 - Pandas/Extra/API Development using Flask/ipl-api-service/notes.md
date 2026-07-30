### What is an API?

- An API (Application Programming Interface) is a set of protocols and rules for building software applications. It is a way for different software components to communicate with each other.
- An API is a function that is exposed to the outside world. The only difference is that it is hosted on a different platform/server than ours.
- When we hit an API, these functions/APIs return **JSON** (JavaScript Object Notation) data as a response, instead of showing an HTML page.

### Project Description:

We are going to create multiple APIs based on the IPL dataset. It will then ask the user to pass some parameters for the specific API(s). Then, we will use those parameters to analyze the IPL data and return the results as JSON as an API.
This project will be created using **Flask**.

e.g.

1. An API to get overall statistics of a team in the IPL.

```json
Input:
   url = https://127.0.0.1:5000/teams?team=Chennai%20Super%20Kings
```

```json
Output:
   {
   "team": "Chennai Super Kings",
   "matches": 5,
   "wins": 4,
   "losses": 1,
   "win_percentage": 80.0
   }
```

Similarly other APIs can also be created. Like,

| API                                     | Description                                                         |
| --------------------------------------- | ------------------------------------------------------------------- |
| /teams?team={team_name}                 | Name of all the teams that played in IPL.                           |
| /players?player={name}                  | Name of all the players that played at least 1 match in IPL.        |
| /teamvsteam?team1={name1}&team2={name2} | Total matches played between two teams & their overall record.      |
| /team-record?team={name}                | Overall statistics of a team. Also, against all other teams.        |
| /batsman-record?batsman={name}          | Batting statistics of a batsman. Also, against all other IPL teams. |
| /bowler-record?bowler={name}            | Bowling statistics of a bowler. Also, against all other IPL teams.  |

### Project Structure:

- The project will be divided into multiple folders.
- The folder structure will be as follows:

```bash
./ipl-api-service/
├── app.py  # main file
├── ipl.py  # data analysis file
├── data/
│   ├── IPL.csv
├── static/
│   └── images
└── templates/
    └── index.html

```

- The **ipl\.py** file will provide the data analysis functions and will be imported in **app\.py**.
- The **app\.py** file will be the main file that will be used to create the APIs.
