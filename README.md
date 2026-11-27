# Hackathon

Hackathon Team Formation and Ranking
1. Problem Statement
Analyse student scores and team compositions for a hackathon. The program groups
students into teams, validates team sizes, calculates each team's total score
for every round, and produces a ranked list of valid teams. Ties are resolved
using predefined rules.

2. Objectives
Group students according to their assigned team.
Check whether each team meets the permitted team-size range.
Validate student IDs and round-wise score data.
Calculate team totals for each round and the overall total.
Rank valid teams and resolve tied scores consistently.
3. Assumptions
Each student belongs to exactly one team.
Every student has a unique student ID.
Every student has a score for the same number of rounds.
Scores are non-negative numbers.
The permitted team size is 2 to 4 students, inclusive. Change
MIN_TEAM_SIZE and MAX_TEAM_SIZE in main.py if required.
Teams outside the permitted size are reported and excluded from ranking.
A team's round score is the sum of its members' scores in that round.
4. Tie-Breaking Rules
Teams are ranked in this order:

Higher overall score.
If tied, higher score in the final round.
If still tied, higher score in the first round.
If still tied, team name in alphabetical order (A-Z).
These rules are implemented in rank_teams().

5. Algorithm
Start the program.
Read the student records.
Validate student IDs, team names, score lists, round counts, and scores.
If validation errors exist, display them and stop.
Group students by team name.
Check the size of each team.
Report teams outside the allowed size and exclude them from ranking.
For every valid team, add members' scores round by round.
Calculate each valid team's overall score.
Sort teams using the tie-breaking rules.
Display team members, round totals, overall totals, and ranking.
Stop.
6. Flowchart
The following Mermaid flowchart can be viewed on GitHub when Mermaid rendering
is supported.

7. Pseudocode
START
    SET minimum_team_size = 2
    SET maximum_team_size = 4

    READ student records
    VALIDATE student IDs and score data

    IF validation errors exist THEN
        DISPLAY errors
        STOP
    END IF

    GROUP students by team

    FOR each team
        IF team size is outside allowed range THEN
            REPORT invalid team
        ELSE
            SET each round total to 0
            FOR each student in team
                ADD student's score to the matching round total
            END FOR
            CALCULATE overall total
            SAVE team result
        END IF
    END FOR

    SORT valid teams by:
        overall total descending,
        final-round total descending,
        first-round total descending,
        team name ascending

    DISPLAY ranking and invalid teams
STOP
8. Python Source Code
The complete program is in main.py. It uses basic Python concepts:
lists, dictionaries, loops, conditional statements, functions, sorting, and
input-data validation.

9. How to Run
Install Python 3.

Download or clone this project.

Open a terminal in the project folder.

Run:

python main.py
To use your own data, edit the students list near the top of main.py.
Each record must contain student_id, name, team, and a scores list.

10. Sample Test Cases
Test	Input condition	Expected result
1	Team has 2 members	Team size is valid
2	Team has 4 members	Team size is valid
3	Team has 1 member	Team is reported invalid and not ranked
4	Team has 5 members	Team is reported invalid and not ranked
5	Two teams have equal overall totals	Final-round score is compared
6	Overall and final-round totals are tied	First-round score is compared
7	All score tie-breakers are equal	Team name is sorted alphabetically
8	Duplicate student ID	Validation error is displayed
9	Negative or non-numeric score	Validation error is displayed
10	Students have different numbers of rounds	Validation error is displayed
11. Sample Output
With the sample data supplied in main.py, the output is:

HACKATHON TEAM FORMATION AND RANKING
================================================

Teams with invalid sizes (not ranked):
- Team Delta: 1 member(s); allowed size is 2 to 4

FINAL RANKING
------------------------------------------------
1. Team Gamma
   Members (4): Kiran, Neha, Manoj, Sara
   Round 1: 78, Round 2: 82, Round 3: 85
   Overall Total: 245
2. Team Alpha
   Members (3): Asha, Ravi, Meena
   Round 1: 55, Round 2: 60, Round 3: 63
   Overall Total: 178
3. Team Beta
   Members (2): Arjun, Diya
   Round 1: 43, Round 2: 38, Round 3: 41
   Overall Total: 122
12. Conclusion
The program successfully organises students into teams, checks team-size
constraints, calculates round-wise and overall scores, and ranks eligible
teams. Its tie-breaking rules ensure that teams with equal overall scores are
ordered consistently. Invalid team compositions and incorrect score data are
reported clearly.

