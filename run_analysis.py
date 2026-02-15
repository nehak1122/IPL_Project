# IPL Analysis Execution Script
# This script runs the IPL analysis and generates all visualizations

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

# Settings
warnings.filterwarnings('ignore')
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

print("=" * 80)
print("IPL INSIGHT EXTRACTOR - Analysis Execution")
print("=" * 80)
print()

# Load datasets
print("[1/8] Loading datasets...")
matches = pd.read_csv('matches.csv', encoding='utf-8')
deliveries = pd.read_csv('deliveries.csv', encoding='utf-8')
print(f"✓ Loaded {len(matches)} matches and {len(deliveries):,} deliveries")

# Merge datasets
print("\n[2/8] Merging datasets...")
merged_data = deliveries.merge(matches, left_on='match_id', right_on='id', how='left')
print(f"✓ Merged dataset: {len(merged_data):,} rows")

# Calculate top scorers
print("\n[3/8] Calculating top run scorers...")
top_scorers = deliveries.groupby('batsman')['batsman_runs'].sum().sort_values(ascending=False).head(15)
print(f"✓ Top scorer: {top_scorers.index[0]} with {int(top_scorers.iloc[0])} runs")

# Calculate strike rates
print("\n[4/8] Calculating strike rates...")
batsman_stats = deliveries.groupby('batsman').agg({
    'batsman_runs': 'sum',
    'ball': 'count'
}).rename(columns={'batsman_runs': 'total_runs', 'ball': 'balls_faced'})

batsman_stats = batsman_stats[batsman_stats['total_runs'] >= 500]
batsman_stats['strike_rate'] = (batsman_stats['total_runs'] / batsman_stats['balls_faced']) * 100
best_strike_rates = batsman_stats.sort_values('strike_rate', ascending=False).head(15)
print(f"✓ Best strike rate: {best_strike_rates.index[0]} with {best_strike_rates.iloc[0]['strike_rate']:.2f}")

# Team statistics
print("\n[5/8] Calculating team statistics...")
teams = pd.concat([matches['team1'], matches['team2']]).unique()
team_stats = []
for team in teams:
    matches_played = len(matches[(matches['team1'] == team) | (matches['team2'] == team)])
    matches_won = len(matches[matches['winner'] == team])
    win_percentage = (matches_won / matches_played * 100) if matches_played > 0 else 0
    
    team_stats.append({
        'Team': team,
        'Matches_Played': matches_played,
        'Matches_Won': matches_won,
        'Win_Percentage': round(win_percentage, 2)
    })

team_performance = pd.DataFrame(team_stats).sort_values('Win_Percentage', ascending=False)
team_perf_filtered = team_performance[team_performance['Matches_Played'] >= 10]
print(f"✓ Analyzed {len(teams)} teams")

# Season statistics
print("\n[6/8] Analyzing seasonal trends...")
season_stats = merged_data.groupby('Season').agg({
    'match_id': 'nunique',
    'total_runs': 'sum'
}).rename(columns={'match_id': 'Total_Matches', 'total_runs': 'Total_Runs_Overall'})
print(f"✓ Analyzed {len(season_stats)} seasons")

# Generate visualizations
print("\n[7/8] Generating visualizations...")

# Visualization 1: Top Batsmen
plt.figure(figsize=(14, 7))
bars = plt.barh(range(len(top_scorers)), top_scorers.values, color='#2E86AB')
plt.yticks(range(len(top_scorers)), top_scorers.index)
plt.xlabel('Total Runs', fontsize=12, fontweight='bold')
plt.ylabel('Batsman', fontsize=12, fontweight='bold')
plt.title('Top 15 Run Scorers in IPL History', fontsize=14, fontweight='bold', pad=20)
plt.gca().invert_yaxis()
for i, (bar, value) in enumerate(zip(bars, top_scorers.values)):
    plt.text(value + 50, i, f'{int(value)}', va='center', fontweight='bold')
plt.tight_layout()
plt.savefig('top_batsmen_runs.png', dpi=300, bbox_inches='tight')
plt.close()
print("  ✓ Created: top_batsmen_runs.png")

# Visualization 2: Strike Rates
plt.figure(figsize=(14, 7))
bars = plt.barh(range(len(best_strike_rates)), best_strike_rates['strike_rate'].values, color='#A23B72')
plt.yticks(range(len(best_strike_rates)), best_strike_rates.index)
plt.xlabel('Strike Rate', fontsize=12, fontweight='bold')
plt.ylabel('Batsman', fontsize=12, fontweight='bold')
plt.title('Top 15 Strike Rates in IPL (Min 500 runs)', fontsize=14, fontweight='bold', pad=20)
plt.gca().invert_yaxis()
for i, (bar, value) in enumerate(zip(bars, best_strike_rates['strike_rate'].values)):
    plt.text(value + 1, i, f'{value:.2f}', va='center', fontweight='bold')
plt.tight_layout()
plt.savefig('best_strike_rates.png', dpi=300, bbox_inches='tight')
plt.close()
print("  ✓ Created: best_strike_rates.png")

# Visualization 3: Team Win Percentage
plt.figure(figsize=(14, 8))
bars = plt.bar(range(len(team_perf_filtered)), team_perf_filtered['Win_Percentage'].values, color='#F18F01')
plt.xticks(range(len(team_perf_filtered)), team_perf_filtered['Team'].values, rotation=45, ha='right')
plt.ylabel('Win Percentage (%)', fontsize=12, fontweight='bold')
plt.xlabel('Team', fontsize=12, fontweight='bold')
plt.title('IPL Team Win Percentages (Min 10 matches)', fontsize=14, fontweight='bold', pad=20)
for i, (bar, value) in enumerate(zip(bars, team_perf_filtered['Win_Percentage'].values)):
    plt.text(i, value + 1, f'{value:.1f}%', ha='center', fontweight='bold')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('team_win_percentage.png', dpi=300, bbox_inches='tight')
plt.close()
print("  ✓ Created: team_win_percentage.png")

# Visualization 4: Season Trends
plt.figure(figsize=(14, 7))
plt.plot(season_stats.index, season_stats['Total_Runs_Overall'], marker='o', linewidth=2, markersize=8, color='#06A77D')
plt.xlabel('Season', fontsize=12, fontweight='bold')
plt.ylabel('Total Runs', fontsize=12, fontweight='bold')
plt.title('Season-wise Total Runs Trend in IPL', fontsize=14, fontweight='bold', pad=20)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3)
for x, y in zip(season_stats.index, season_stats['Total_Runs_Overall']):
    plt.text(x, y + 500, f'{int(y):,}', ha='center', fontsize=8)
plt.tight_layout()
plt.savefig('season_trends.png', dpi=300, bbox_inches='tight')
plt.close()
print("  ✓ Created: season_trends.png")

# Visualization 5: Player Comparison
top_10_batsmen = top_scorers.head(10).index.tolist()
comparison_data = batsman_stats.loc[top_10_batsmen].copy()
comparison_data['average'] = (comparison_data['total_runs'] / merged_data[merged_data['batsman'].isin(top_10_batsmen)].groupby('batsman')['match_id'].nunique()).round(2)

fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle('Top 10 Batsmen - Multi-Metric Comparison', fontsize=16, fontweight='bold', y=1.02)

axes[0].barh(range(len(comparison_data)), comparison_data['total_runs'].values, color='#2E86AB')
axes[0].set_yticks(range(len(comparison_data)))
axes[0].set_yticklabels(comparison_data.index)
axes[0].set_xlabel('Total Runs', fontweight='bold')
axes[0].set_title('Total Runs', fontweight='bold')
axes[0].invert_yaxis()

axes[1].barh(range(len(comparison_data)), comparison_data['strike_rate'].values, color='#A23B72')
axes[1].set_yticks(range(len(comparison_data)))
axes[1].set_yticklabels([])
axes[1].set_xlabel('Strike Rate', fontweight='bold')
axes[1].set_title('Strike Rate', fontweight='bold')
axes[1].invert_yaxis()

axes[2].barh(range(len(comparison_data)), comparison_data['average'].values, color='#F18F01')
axes[2].set_yticks(range(len(comparison_data)))
axes[2].set_yticklabels([])
axes[2].set_xlabel('Average per Match', fontweight='bold')
axes[2].set_title('Average per Match', fontweight='bold')
axes[2].invert_yaxis()

plt.tight_layout()
plt.savefig('player_comparison.png', dpi=300, bbox_inches='tight')
plt.close()
print("  ✓ Created: player_comparison.png")

# Generate summary report
print("\n[8/8] Generating summary report...")
report = []
report.append("=" * 80)
report.append("IPL INSIGHT EXTRACTOR - COMPREHENSIVE ANALYSIS REPORT")
report.append("=" * 80)
report.append("")

report.append("1. DATASET OVERVIEW")
report.append("-" * 80)
report.append(f"Total Matches Analyzed: {len(matches)}")
report.append(f"Total Deliveries Analyzed: {len(deliveries):,}")
report.append(f"Seasons Covered: {', '.join(sorted(matches['Season'].unique()))}")
report.append(f"Total Teams: {len(teams)}")
report.append("")

report.append("2. TOP 10 RUN SCORERS")
report.append("-" * 80)
for rank, (batsman, runs) in enumerate(top_scorers.head(10).items(), 1):
    report.append(f"{rank:2d}. {batsman:30s} - {int(runs):5d} runs")
report.append("")

report.append("3. TOP 10 STRIKE RATES (Min 500 runs)")
report.append("-" * 80)
for rank, (batsman, row) in enumerate(best_strike_rates.head(10).iterrows(), 1):
    report.append(f"{rank:2d}. {batsman:30s} - SR: {row['strike_rate']:6.2f} ({int(row['total_runs'])} runs, {int(row['balls_faced'])} balls)")
report.append("")

report.append("4. TEAM WIN PERCENTAGES")
report.append("-" * 80)
for idx, row in team_perf_filtered.head(10).iterrows():
    report.append(f"{row['Team']:35s} - {row['Win_Percentage']:5.2f}% ({row['Matches_Won']}/{row['Matches_Played']} matches)")
report.append("")

report.append("5. KEY SEASONAL INSIGHTS")
report.append("-" * 80)
highest_run_season = season_stats['Total_Runs_Overall'].idxmax()
most_matches_season = season_stats['Total_Matches'].idxmax()
report.append(f"Highest Scoring Season: {highest_run_season} ({int(season_stats.loc[highest_run_season, 'Total_Runs_Overall']):,} runs)")
report.append(f"Most Matches in Season: {most_matches_season} ({int(season_stats.loc[most_matches_season, 'Total_Matches'])} matches)")
report.append("")

report.append("6. GENERATED VISUALIZATIONS")
report.append("-" * 80)
report.append("✓ top_batsmen_runs.png - Top 15 run scorers bar chart")
report.append("✓ best_strike_rates.png - Top 15 strike rates bar chart")
report.append("✓ team_win_percentage.png - Team win percentages")
report.append("✓ season_trends.png - Season-wise run trends")
report.append("✓ player_comparison.png - Multi-metric player comparison")
report.append("")

report.append("=" * 80)
report.append("END OF REPORT")
report.append("=" * 80)

with open('ipl_insights_summary.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(report))

print("  ✓ Created: ipl_insights_summary.txt")

print("\n" + "=" * 80)
print("✓ ANALYSIS COMPLETE!")
print("=" * 80)
print("\nGenerated Files:")
print("  1. top_batsmen_runs.png")
print("  2. best_strike_rates.png")
print("  3. team_win_percentage.png")
print("  4. season_trends.png")
print("  5. player_comparison.png")
print("  6. ipl_insights_summary.txt")
print("  7. ipl_analysis.ipynb (notebook)")
