# List of players: (player_id, name, (position, goals))
team = [
    (1, "Alice", ("Striker", 15)),
    (2, "Bob", ("Defender", 5)),
    (3, "Charlie", ("Striker", 12)),
    (4, "David", ("Midfielder", 8)),
    (5, "Eve", ("Goalkeeper", 0)),
]

# 1. Display players with more than 10 goals
print("Players with more than 10 goals:")
for player_id, name, (position, goals) in team:
    if goals > 10:
        print(f"{name} ({position}) - Goals: {goals}")

# 2. Count how many strikers are in the team
striker_count = sum(1 for _, _, (position, _) in team if position == "Striker")
print(f"\nNumber of strikers: {striker_count}")

# 3. Use tuple packing and unpacking to build team summary
positions = [position for _, _, (position, _) in team]
total_goals = sum(goals for _, _, (_, goals) in team)
team_summary = (len(team), positions, total_goals)  # pack into tuple

num_players, all_positions, goals_scored = team_summary  # unpack
print(f"\nTeam Summary:\nTotal Players: {num_players}")
print(f"Positions: {all_positions}")
print(f"Total Goals Scored: {goals_scored}")
