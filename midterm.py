# Sports list with category
sports = [
    ("Basketball", "Team"),
    ("Volleyball", "Team"),
    ("Badminton", "Individual"),
    ("Chess", "Individual"),
    ("Table Tennis", "Individual")
]

# 1. Ask for section and coordinator
section_name = input("Enter class section name: ")
coordinator_name = input("Enter sports coordinator's name: ")

# 2. Display sports list
print("\nSports Events List:")
for i in range(len(sports)):
    print(f"{i+1}. {sports[i][0]} ({sports[i][1]})")

total_points = 0
games = []  # store game records

# 3. Accept 4 game entries
for game in range(1, 5):
    print(f"\nGame Entry #{game}")
    sport_num = int(input("Enter sport number (1-5) or 0 to skip: "))

    if sport_num == 0:
        print("Game skipped.")
        continue

    # 4. Validate sport number
    if 1 <= sport_num <= 5:
        opponent = input("Enter opposing section name: ")
        result = input("Enter result (W for win, L for loss): ").upper()

        # 5. Assign points
        if result == "W":
            points = 3
        elif result == "L":
            points = 0
        else:
            print("Invalid result. Treated as loss.")
            result = "L"
            points = 0

        total_points += points

        # Save game record
        sport_name, category = sports[sport_num - 1]
        games.append((sport_name, category, opponent, result, points))

    else:
        print("Invalid sport number. Entry ignored.")

# 6. Compute total points already done

# 7. Determine standing
if total_points >= 9:
    standing = "GOLD CONTENDER"
elif total_points >= 6:
    standing = "SILVER PUSH"
else:
    standing = "KEEP FIGHTING!"

# 8. Print formatted game results board
print("\n===== GAME RESULTS BOARD =====")
print(f"Section: {section_name}")
print(f"Coordinator: {coordinator_name}")
print("\nLogged Games:")

if len(games) == 0:
    print("No games recorded.")
else:
    for i in range(len(games)):
        sport, category, opponent, result, points = games[i]
        print(f"{i+1}. {sport} ({category}) vs {opponent} | Result: {result} | Points: {points}")

print("\nTotal Points:", total_points)
print("Section Standing:", standing)
print("================================")
