# IPL Insight Extractor

Comprehensive data analysis project for Indian Premier League (IPL) cricket statistics.

## Overview

This project analyzes IPL match data and ball-by-ball deliveries to extract insights about player performance, team statistics, and seasonal trends across 12 IPL seasons (2008-2019).

## Features

- **Player Statistics**: Top run scorers, best strike rates, player comparisons
- **Team Analysis**: Win percentages, head-to-head records
- **Seasonal Trends**: Performance metrics across different IPL seasons
- **Visualizations**: Professional charts and graphs (PNG format, 300 DPI)
- **Summary Reports**: Exportable text summaries of key insights

## Datasets

- `matches.csv` - Match-level data (756 matches)
- `deliveries.csv` - Ball-by-ball data (179,078 deliveries)

## Key Findings

### Top Run Scorers
1. V Kohli - 5,434 runs
2. SK Raina - 5,415 runs
3. RG Sharma - 4,914 runs

### Best Strike Rates (Min 500 runs)
1. AD Russell - 179.95
2. SP Narine - 166.94
3. RR Pant - 162.32

### Team Performance
- Chennai Super Kings - 60.98% win rate
- Mumbai Indians - 58.29% win rate
- Sunrisers Hyderabad - 53.70% win rate

## Usage

### Using Jupyter Notebook

```bash
jupyter notebook ipl_analysis.ipynb
```

### Using Python Script

```bash
python run_analysis.py
```

## Generated Outputs

- `top_batsmen_runs.png` - Top 15 run scorers
- `best_strike_rates.png` - Best strike rates
- `team_win_percentage.png` - Team performance comparison
- `season_trends.png` - Seasonal trends
- `player_comparison.png` - Multi-metric player analysis
- `ipl_insights_summary.txt` - Comprehensive text report

## Requirements

- Python 3.x
- pandas
- numpy
- matplotlib
- seaborn
- jupyter

Install dependencies:
```bash
pip install pandas numpy matplotlib seaborn jupyter
```

## Project Structure

```
IPL Insight Extractor/
├── matches.csv                    # Match data
├── deliveries.csv                 # Ball-by-ball data
├── ipl_analysis.ipynb             # Main analysis notebook
├── run_analysis.py                # Standalone execution script
├── Software_doc.md                # Project documentation
├── README.md                      # This file
├── *.png                          # Generated visualizations
└── ipl_insights_summary.txt       # Summary report
```

## Author

Created by neha

## License

This project is for educational and analytical purposes.
