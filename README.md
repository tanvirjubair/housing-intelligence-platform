# Chongqing Housing Intelligence Platform

## Urban Second-hand Housing Data Scraping, Price Factor Analysis & Listing Classification System

**Final Year Project — Computer Science**
**Author:** Jubair Tanvir Mahamud (柯文) | **Student ID:** 2362720029

---

## Quick Start

```bash
# 1. Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Mac/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Copy environment config
cp .env.example .env

# 4. Generate analysis outputs (if not already present)
python analysis/descriptive_stats.py
python analysis/correlation_analysis.py
python analysis/regression_analysis.py
python analysis/factor_analysis.py
python analysis/cluster_analysis.py
python analysis/discriminant_analysis.py
python analysis/charts.py

# 5. Initialize database
python database/db_init.py

# 6. Run the web application
python run.py

# Open http://127.0.0.1:5000 in your browser
```

---

## Project Structure

```
├── scraper/          # Web scraping module (Lianjia crawling)
├── analysis/         # 6 statistical/ML analysis modules
├── database/         # SQLAlchemy ORM models & DB initialization
├── webapp/           # Flask web application
│   ├── routes/       # 5 blueprints (home, listings, analysis, api, auth)
│   ├── templates/    # 22 Jinja2 HTML templates
│   └── static/       # CSS, JS, charts, images
├── charts/           # 10 pyecharts interactive HTML charts
├── data/             # Raw & cleaned CSV datasets
├── outputs/          # JSON analysis results
└── report/           # Documentation
```

---

## Key Features

- **Web Scraping:** 3,482 verified listings from Lianjia Chongqing (20+ fields each)
- **Data Cleaning:** 6-step pipeline (missing values → duplicates → outliers → format → text → derived)
- **Statistical Analysis:** Descriptive statistics, correlation analysis, ANOVA
- **Multiple Regression:** OLS hedonic pricing model (R² = 67.5%, F = 238.47)
- **PCA:** 19 → 11 components (89.2% variance)
- **KMeans Clustering:** 7 market segments (validated by DBSCAN)
- **AI Price Prediction:** Explainable feature contribution breakdown
- **Interactive Market Map:** 7-layer ECharts choropleth with district intelligence
- **Bilingual Support:** EN/中文 (300+ translations, custom i18n engine)
- **Dark Mode:** CSS custom properties, localStorage persistence
- **User System:** Registration, login, favorites, search history
- **Responsive Design:** 3 breakpoints (1024px, 768px, 480px)

---

## Technology Stack

| Layer | Technologies |
|-------|-------------|
| Language | Python 3.11 |
| Scraping | requests, BeautifulSoup4, lxml |
| Data | pandas, numpy |
| Database | SQLite + SQLAlchemy ORM |
| ML/Stats | scikit-learn, statsmodels, scipy, factor-analyzer |
| Charts | pyecharts, ECharts 5.4 |
| Web | Flask 3.0, Jinja2, Gunicorn |
| Frontend | HTML5, CSS3, Vanilla JS, Bootstrap Icons |

---

## Dataset

- **Source:** Lianjia Chongqing (cq.lianjia.com)
- **Records:** 3,482 verified second-hand housing listings
- **Fields:** 19 columns (price, area, layout, orientation, decoration, floor, age, subway, etc.)
- **Coverage:** 12 districts across Chongqing
- **Date:** June 2026

---

## License

This project is for academic research purposes only. Data sourced from Lianjia (链家/贝壳找房).
