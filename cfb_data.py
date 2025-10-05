# 🏈 College Football Win Percentage Analyzer (User-Friendly Version)
# -------------------------------------------------------------------
# This script loads a college football box score CSV file and
# calculates team win/loss records and win percentages by season.
# It then visualizes top teams and trends for a specific team.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("📊 Welcome to the College Football Win Analyzer!")
print("-------------------------------------------------\n")

# --- 1. Ask user for file input ---
csv_file = input("Enter the name of your CSV file (e.g., cfb_box-scores_2002-2024.csv): ").strip()

# If the file doesn’t exist, ask again
while not os.path.exists(csv_file):
    print(f"❌ File '{csv_file}' not found. Please try again.")
    csv_file = input("Enter the name of your CSV file: ").strip()

# --- 2. Load the dataset ---
print("\n📂 Loading data...")
df = pd.read_csv(csv_file)
print(f"✅ Loaded {len(df):,} rows of game data.\n")

# --- 3. Process data: determine wins and losses for each team ---
print("⚙️  Processing wins and losses...")

results = []
for _, row in df.iterrows():
    if row["score_home"] > row["score_away"]:
        results.append({"Team": row["home"], "Season": row["season"], "Win": 1, "Loss": 0})
        results.append({"Team": row["away"], "Season": row["season"], "Win": 0, "Loss": 1})
    elif row["score_home"] < row["score_away"]:
        results.append({"Team": row["home"], "Season": row["season"], "Win": 0, "Loss": 1})
        results.append({"Team": row["away"], "Season": row["season"], "Win": 1, "Loss": 0})
    else:
        results.append({"Team": row["home"], "Season": row["season"], "Win": 0.5, "Loss": 0.5})
        results.append({"Team": row["away"], "Season": row["season"], "Win": 0.5, "Loss": 0.5})

team_results = pd.DataFrame(results)

# --- 4. Summarize data by team and season ---
team_stats = team_results.groupby(["Season", "Team"]).sum().reset_index()
team_stats["Win %"] = team_stats["Win"] / (team_stats["Win"] + team_stats["Loss"])
team_stats["Win %"] = team_stats["Win %"].fillna(0)

print("✅ Win/loss summary created.\n")

# --- 5. Ask for season input ---
available_seasons = sorted(team_stats["Season"].unique())
print(f"Available seasons: {available_seasons[0]} - {available_seasons[-1]}")

while True:
    try:
        season = int(input("Enter a season to analyze (e.g., 2023): "))
        if season in available_seasons:
            break
        else:
            print("❌ That season isn't in the data. Try again.")
    except ValueError:
        print("❌ Please enter a valid year (number).")

# --- 6. Top 10 teams for selected season ---
top_teams = (
    team_stats[team_stats["Season"] == season]
    .sort_values("Win %", ascending=False)
    .head(10)
)

print(f"\n🏆 Top 10 Teams by Win % ({season})")
print(top_teams[["Team", "Win", "Loss", "Win %"]].to_string(index=False))

# --- 7. Plot top 10 teams ---
plt.figure(figsize=(10,6))
sns.barplot(x="Win %", y="Team", data=top_teams, palette="coolwarm")
plt.title(f"Top 10 Teams by Win % ({season})", fontsize=14)
plt.xlabel("Win Percentage")
plt.ylabel("Team")
plt.tight_layout()
#plt.show()


# --- 8. Ask for team input for trend plot ---
team_name = input("\nEnter a team name to see its performance over time (e.g., Georgia): ").strip()

if team_name not in team_stats["Team"].values:
    print(f"❌ Team '{team_name}' not found in dataset.")
else:
    team_trend = team_stats[team_stats["Team"].str.lower() == team_name.lower()].sort_values("Season")
    if team_trend.empty:
        print(f"❌ No data found for team '{team_name}'.")
    else:
        print(f"\n📈 Showing {team_name}'s Win % trend over time...\n")
        plt.figure(figsize=(10,5))
        plt.plot(team_trend["Season"], team_trend["Win %"], marker="o", linewidth=2, color="blue")
        plt.title(f"{team_name} Win % Over Time", fontsize=14)
        plt.xlabel("Season")
        plt.ylabel("Win Percentage")
        plt.grid(True, linestyle="--", alpha=0.6)
        plt.tight_layout()
        plt.show()

# --- 9. Save processed data ---
save = input("\nWould you like to save the full processed data to a new CSV file? (y/n): ").strip().lower()
if save == "y":
    output_file = "cfb_team_win_stats.csv"
    team_stats.to_csv(output_file, index=False)
    print(f"💾 Data saved as '{output_file}'")
else:
    print("⚙️  Skipped saving file.")

print("\n✅ Done! Thanks for using the CFB Win Analyzer.")