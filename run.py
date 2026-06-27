"""
Entry point to run the Flask web application.

Usage:
    python run.py

The web app will be available at http://127.0.0.1:5000

Before running:
1. Scrape data:     python -m scraper.run_scraper
2. Clean data:      python analysis/clean_data.py
3. Run analyses:    python analysis/descriptive_stats.py
                    python analysis/correlation_analysis.py
                    python analysis/regression_analysis.py
                    python analysis/factor_analysis.py
                    python analysis/cluster_analysis.py
                    python analysis/discriminant_analysis.py
4. Generate charts: python analysis/charts.py
5. Import to DB:    python database/db_init.py
6. Run web app:     python run.py
"""
import os
import sys

# Ensure project root is on the path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_ROOT)

from webapp.app import create_app

app = create_app()

if __name__ == "__main__":
    print("=" * 60)
    print("  Chongqing Second-hand Housing Analysis System")
    print("=" * 60)
    print(f"  Project root: {PROJECT_ROOT}")
    print(f"  Web app: http://127.0.0.1:5000")
    print(f"  Press Ctrl+C to stop")
    print("=" * 60)
    app.run(debug=True, host="0.0.0.0", port=5000)
