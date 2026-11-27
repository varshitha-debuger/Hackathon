
"""
Hackathon Team Formation and Ranking
------------------------------------
Analyses student team compositions, validates team sizes, aggregates
round-wise scores, and ranks valid teams using predefined tie-break rules.
"""

# Change these values to match the hackathon rules.
MIN_TEAM_SIZE = 2
MAX_TEAM_SIZE = 4

# Sample student data.
# Each student's score is recorded round-wise in the same order.
students = [
    {"student_id": "S101", "name": "Asha",   "team": "Team Alpha", "scores": [18, 20, 22]},
    {"student_id": "S102", "name": "Ravi",   "team": "Team Alpha", "scores": [20, 19, 21]},
    {"student_id": "S103", "name": "Meena",  "team": "Team Alpha", "scores": [17, 21, 20]},

    {"student_id": "S104", "name": "Arjun",  "team": "Team Beta",  "scores": [22, 18, 20]},
    {"student_id": "S105", "name": "Diya",   "team": "Team Beta",  "scores": [21, 20, 21]},

    {"student_id": "S106", "name": "Kiran",  "team": "Team Gamma", "scores": [19, 22, 22]},
    {"student_id": "S107", "name": "Neha",   "team": "Team Gamma", "scores": [20, 21, 21]},
    {"student_id": "S108", "name": "Manoj",  "team": "Team Gamma", "scores": [18, 20, 22]},
    {"student_id": "S109", "name": "Sara",   "team": "Team Gamma", "scores": [21, 19, 20]},
    {"student_id": "S110", "name": "Ishaan", "team": "Team Delta", "scores": [25, 24, 25]},
]


def validate_students(student_list):
    """Check student IDs, team names, and score entries."""
    seen_ids = set()
    errors = []
    round_count = None

    for student in student_list:
        student_id = student.get("student_id")
        team = student.get("team")
        scores = student.get("scores")

        if not student_id or student_id in seen_ids:
            errors.append("Missing or duplicate student ID: " + str(student_id))
        else:
            seen_ids.add(student_id)

        if not team:
            errors.append("Missing team for student: " + str(student_id))

        if not isinstance(scores, list) or len(scores) == 0:
            errors.append("Scores must be a non-empty list for: " + str(student_id))
            continue

        if round_count is None:
            round_count = len(scores)
        elif len(scores) != round_count:
            errors.append("Inconsistent number of rounds for: " + str(student_id))

        for score in scores:
            if not isinstance(score, (int, float)) or score < 0:
                errors.append("Invalid score for student: " + str(student_id))

    return errors, round_count


def form_teams(student_list):
    """Group students by their assigned team."""
    teams = {}

    for student in student_list:
        team_name = student["team"]
        if team_name not in teams:
            teams[team_name] = []
        teams[team_name].append(student)

    return teams


def analyse_teams(teams, round_count):
    """Validate team sizes and calculate team round-wise totals."""
    valid_results = []
    invalid_teams = []

    for team_name, members in teams.items():
        team_size = len(members)

        if team_size < MIN_TEAM_SIZE or team_size > MAX_TEAM_SIZE:
            invalid_teams.append((team_name, team_size))
            continue

        round_totals = [0] * round_count

        for member in members:
            for round_index in range(round_count):
                round_totals[round_index] += member["scores"][round_index]

        valid_results.append({
