"""
Generate all 6 professional report diagrams as high-resolution PNG files.
Blue analytics theme, academic formatting, 300 DPI.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Arc
import numpy as np
import os

OUTPUT_DIR = "report_assets/diagrams"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── Design Constants ──
BLUE_PRIMARY = '#2563EB'
BLUE_LIGHT  = '#3B82F6'
BLUE_DARK   = '#1D4ED8'
CYAN        = '#06B6D4'
PURPLE      = '#8B5CF6'
EMERALD     = '#10B981'
AMBER       = '#F59E0B'
SLATE       = '#64748B'
DANGER      = '#EF4444'
SUCCESS     = '#10B981'
WHITE       = '#FFFFFF'
BG          = '#FAFBFC'
TEXT_DARK   = '#1E293B'
TEXT_MUTED  = '#64748B'
BORDER      = '#CBD5E1'

DPI = 200
FONT_FAMILY = 'DejaVu Sans'

plt.rcParams.update({
    'font.family': FONT_FAMILY,
    'font.size': 9,
    'figure.facecolor': WHITE,
    'axes.facecolor': WHITE,
})

def save_figure(fig, name):
    path = os.path.join(OUTPUT_DIR, name)
    fig.savefig(path, dpi=DPI, bbox_inches='tight', facecolor=WHITE, edgecolor='none', pad_inches=0.3)
    plt.close(fig)
    print(f'  [OK] {path}')

def draw_box(ax, x, y, w, h, color=BLUE_PRIMARY, text='', subtext='', text_color=WHITE, fontsize=9, subfontsize=7):
    """Draw a rounded rectangle with text."""
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08",
                         facecolor=color, edgecolor='none', linewidth=0, zorder=2)
    ax.add_patch(box)
    if text:
        ax.text(x + w/2, y + h/2 + 0.03, text, ha='center', va='center',
                fontsize=fontsize, fontweight='bold', color=text_color, zorder=3)
    if subtext:
        ax.text(x + w/2, y + h/2 - 0.18, subtext, ha='center', va='center',
                fontsize=subfontsize, color=text_color, alpha=0.85, zorder=3)

def draw_arrow(ax, x1, y1, x2, y2, color=SLATE, lw=1.5):
    """Draw an arrow between two points."""
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', color=color, lw=lw,
                               connectionstyle='arc3,rad=0'), zorder=1)

def draw_label_box(ax, x, y, w, h, color, text, text_color=WHITE):
    """Draw a small label box."""
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05",
                         facecolor=color, edgecolor='none', linewidth=0, zorder=2)
    ax.add_patch(box)
    ax.text(x + w/2, y + h/2, text, ha='center', va='center',
            fontsize=7, fontweight='bold', color=text_color, zorder=3)

# ═══════════════════════════════════════════════════════════════
# FIGURE 3.1: Overall Project Workflow
# ═══════════════════════════════════════════════════════════════
def create_fig_3_1():
    fig, ax = plt.subplots(figsize=(6, 9))
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 9)
    ax.axis('off')
    ax.set_facecolor(WHITE)

    # Title
    ax.text(3, 8.6, 'Overall Project Workflow', ha='center', va='center',
            fontsize=14, fontweight='bold', color=TEXT_DARK)
    ax.text(3, 8.25, 'From Data Collection to Web Deployment', ha='center', va='center',
            fontsize=9, color=TEXT_MUTED)

    steps = [
        ('DATA COLLECTION', 'Web Scraping from Lianjia', BLUE_PRIMARY, '01'),
        ('DATA CLEANING', '6-Step Pipeline (3,482 records)', BLUE_LIGHT, '02'),
        ('DATA STORAGE', 'SQLite + SQLAlchemy ORM', CYAN, '03'),
        ('DATA ANALYSIS', '6 Statistical / ML Methods', PURPLE, '04'),
        ('VISUALIZATION', '10 pyecharts / ECharts Charts', EMERALD, '05'),
        ('WEB APPLICATION', 'Flask — 18 Routes, 5 Blueprints', AMBER, '06'),
        ('END USER ACCESS', 'Browser — Desktop & Mobile', SLATE, '07'),
    ]

    box_w, box_h = 3.2, 0.7
    start_y = 7.2

    for i, (title, sub, color, num) in enumerate(steps):
        y = start_y - i * 1.05
        x = 1.4
        draw_box(ax, x, y, box_w, box_h, color=color, text=title, subtext=sub)
        # Step number badge
        badge = FancyBboxPatch((x - 0.55, y + 0.15), 0.4, 0.4, boxstyle="round,pad=0.05",
                               facecolor=color, edgecolor='none', alpha=0.2, zorder=2)
        ax.add_patch(badge)
        ax.text(x - 0.35, y + 0.35, num, ha='center', va='center',
                fontsize=9, fontweight='bold', color=color, zorder=3)

        # Arrow to next
        if i < len(steps) - 1:
            draw_arrow(ax, 3, y - 0.05, 3, y - 0.95, color=SLATE)

    # Right side: key metrics
    metrics = [
        ('3,482', 'Records', BLUE_PRIMARY),
        ('100%', 'Completeness', EMERALD),
        ('5', 'DB Tables', CYAN),
        ('R²=67.5%', 'Regression', PURPLE),
        ('10', 'Charts', AMBER),
    ]
    for i, (val, label, color) in enumerate(metrics):
        my = 7.0 - i * 0.55
        ax.text(5.2, my, val, ha='center', va='center', fontsize=10,
                fontweight='bold', color=color)
        ax.text(5.2, my - 0.22, label, ha='center', va='center', fontsize=6, color=TEXT_MUTED)

    save_figure(fig, 'Figure_3.1_Project_Workflow.png')

# ═══════════════════════════════════════════════════════════════
# FIGURE 3.4: Data Analysis Methodology
# ═══════════════════════════════════════════════════════════════
def create_fig_3_4():
    fig, ax = plt.subplots(figsize=(10, 3.5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.5)
    ax.axis('off')

    ax.text(5, 3.3, 'Data Analysis Methodology — Sequential Statistical & ML Pipeline',
            ha='center', fontsize=12, fontweight='bold', color=TEXT_DARK)

    methods = [
        ('Descriptive\nStatistics', 'Mean, Median,\nStd, Skewness', BLUE_PRIMARY),
        ('Correlation\nAnalysis', 'Pearson/Spearman\n+ ANOVA', BLUE_LIGHT),
        ('Multiple\nRegression', 'OLS (statsmodels)\n+ sklearn LR', CYAN),
        ('Principal\nComponent Analysis', '19 → 11 components\n89.2% variance', PURPLE),
        ('KMeans\nClustering', 'k=7 clusters\n+ DBSCAN validate', EMERALD),
        ('Discriminant\nAnalysis', 'LDA + Random Forest\n97.6% accuracy', AMBER),
    ]

    for i, (title, sub, color) in enumerate(methods):
        x = 0.5 + i * 1.55
        y = 0.5
        draw_box(ax, x, y, 1.35, 1.5, color=color, text=title, subtext=sub, fontsize=9, subfontsize=7)
        if i < len(methods) - 1:
            draw_arrow(ax, x + 1.35, y + 0.75, x + 1.55, y + 0.75, color=color)

    # Output
    draw_box(ax, 0.5, 2.2, 9.0, 0.55, color=SLATE,
             text='OUTPUT: 6 JSON Files → outputs/ (501 KB total) → Consumed by Web Application & Charts',
             fontsize=8)

    save_figure(fig, 'Figure_3.4_Analysis_Methodology.png')

# ═══════════════════════════════════════════════════════════════
# FIGURE 3.5: Housing Price Prediction Workflow
# ═══════════════════════════════════════════════════════════════
def create_fig_3_5():
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')

    ax.text(5, 4.8, 'Housing Price Prediction Workflow', ha='center',
            fontsize=12, fontweight='bold', color=TEXT_DARK)
    ax.text(5, 4.5, 'Input Features → AI Valuation Report', ha='center',
            fontsize=9, color=TEXT_MUTED)

    # ── INPUT SECTION ──
    ax.text(1.5, 4.0, 'USER INPUT', ha='center', fontsize=9, fontweight='bold', color=TEXT_DARK)
    inputs = ['District', 'Floor Area\n(m²)', 'Building\nAge (yrs)', 'Decoration', 'Orientation', 'Floor\nLevel', 'Near\nSubway']
    input_colors = [BLUE_PRIMARY, BLUE_LIGHT, CYAN, PURPLE, EMERALD, AMBER, SLATE]
    for i, (inp, c) in enumerate(zip(inputs, input_colors)):
        x = 0.2 + i * 1.3
        draw_box(ax, x, 2.8, 1.1, 0.85, color=c, text=inp, fontsize=7)

    # ── ARROW ──
    draw_arrow(ax, 5, 2.7, 5, 2.1, color=SLATE, lw=2)

    # ── PROCESSING ──
    draw_box(ax, 0.5, 1.3, 9.0, 0.7, color=BLUE_PRIMARY,
             text='FEATURE PROCESSING: One-Hot Encoding (32 dims) + StandardScaler Normalization',
             fontsize=9)

    draw_arrow(ax, 5, 1.2, 5, 0.65, color=SLATE, lw=2)

    # ── MODEL ──
    draw_box(ax, 0.5, 0.05, 3.5, 0.5, color=PURPLE,
             text='TRAINED OLS REGRESSION MODEL\nR² = 67.5% | 32 Coefficients | p < 0.001', fontsize=7)

    # ── OUTPUT ──
    outputs = ['Predicted\nUnit Price', 'Total\nPrice', 'Confidence\nScore', 'Price\nRange', 'Quality\nScore', 'Feature\nContributions']
    out_colors = [BLUE_PRIMARY, BLUE_LIGHT, CYAN, PURPLE, EMERALD, AMBER]
    for i, (out, c) in enumerate(zip(outputs, out_colors)):
        x = 4.5 + i * 0.9
        draw_label_box(ax, x, 0.05, 0.8, 0.5, c, out)

    save_figure(fig, 'Figure_3.5_Prediction_Workflow.png')

# ═══════════════════════════════════════════════════════════════
# FIGURE 4.1: System Architecture (4-Layer)
# ═══════════════════════════════════════════════════════════════
def create_fig_4_1():
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')

    ax.text(5, 5.8, 'Four-Layer System Architecture', ha='center',
            fontsize=13, fontweight='bold', color=TEXT_DARK)

    layers = [
        ('PRESENTATION LAYER', 4.5, BLUE_PRIMARY,
         'HTML5 · CSS3 (3,203 lines) · Vanilla JavaScript · Jinja2 Templates (22 pages)\n'
         'Bootstrap Icons · Plus Jakarta Sans · Responsive Design (3 breakpoints) · Dark Mode'),
        ('APPLICATION LAYER', 3.3, BLUE_LIGHT,
         'Flask 3.0 Framework · Gunicorn WSGI · 5 Blueprints (18 Routes + 6 API Endpoints)\n'
         'Session Management · User Authentication · Context Processor (nav, user, lang)'),
        ('BUSINESS LOGIC LAYER', 2.1, CYAN,
         '6 Analysis Modules (scikit-learn + statsmodels) · Price Prediction Engine (OLS)\n'
         'Recommendation Engine (PCA Similarity) · Investment Scoring · Comparison · Affordability'),
        ('DATA LAYER', 0.9, PURPLE,
         'SQLite Database · SQLAlchemy ORM (5 Tables) · Raw CSV (837 KB) · Cleaned CSV (744 KB)\n'
         'JSON Analysis Outputs (501 KB) · Property Images (68 files) · Analysis Cache'),
    ]

    for title, y, color, detail in layers:
        # Layer box
        box = FancyBboxPatch((0.3, y), 9.4, 1.05, boxstyle="round,pad=0.1",
                             facecolor=color, edgecolor='none', alpha=0.12, zorder=1)
        ax.add_patch(box)
        # Left accent bar
        bar = Rectangle((0.3, y), 0.06, 1.05, facecolor=color, edgecolor='none', zorder=2)
        ax.add_patch(bar)
        # Title
        ax.text(0.6, y + 0.75, title, fontsize=11, fontweight='bold', color=color, va='center', zorder=3)
        # Detail
        ax.text(0.6, y + 0.35, detail, fontsize=7.5, color=TEXT_MUTED, va='center', zorder=3)

    # Connecting arrows on right side
    for y in [4.4, 3.2, 2.0]:
        ax.annotate('', xy=(9.7, y - 0.15), xytext=(9.7, y + 0.15),
                    arrowprops=dict(arrowstyle='->', color=SLATE, lw=1.5))

    # Tech stack badges at bottom
    badges = ['Python 3.11', 'pandas', 'scikit-learn', 'statsmodels', 'Flask', 'ECharts', 'SQLite']
    badge_colors = [BLUE_PRIMARY, BLUE_LIGHT, CYAN, PURPLE, EMERALD, AMBER, SLATE]
    for i, (b, c) in enumerate(zip(badges, badge_colors)):
        x = 0.6 + i * 1.35
        draw_label_box(ax, x, 0.1, 1.2, 0.35, c, b)

    save_figure(fig, 'Figure_4.1_System_Architecture.png')

# ═══════════════════════════════════════════════════════════════
# FIGURE 4.2: Website Functional Architecture
# ═══════════════════════════════════════════════════════════════
def create_fig_4_2():
    fig, ax = plt.subplots(figsize=(11, 7.5))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 7.5)
    ax.axis('off')

    ax.text(5.5, 7.3, 'Website Functional Module Architecture', ha='center',
            fontsize=13, fontweight='bold', color=TEXT_DARK)
    ax.text(5.5, 7.0, '18 Routes Across 5 Flask Blueprints', ha='center',
            fontsize=9, color=TEXT_MUTED)

    # Root
    draw_box(ax, 3.5, 6.2, 4.0, 0.55, color=BLUE_DARK,
             text='HOUSING INTELLIGENCE PLATFORM', fontsize=11)

    # 5 main modules
    modules = [
        ('DASHBOARD', 0.3, 5.0, 2.0, 1.5, BLUE_PRIMARY,
         'Homepage (/)\nHero Banner + Ticker\nAI Insights (6 cards)\nStat Cards (6 metrics)\nFeatured Properties'),
        ('LISTINGS', 2.5, 5.0, 2.0, 1.5, BLUE_LIGHT,
         'Listings (/listings)\nMulti-Criteria Filters\nCard Grid + Table View\nProperty Detail Page\nHero Slider + Gallery'),
        ('MARKET MAP', 4.7, 5.0, 2.0, 1.5, CYAN,
         'Market Map (/market-map)\n7-Layer Choropleth Map\nDistrict Intel Panel\nRadar Chart (6 dims)\nDistrict Rankings'),
        ('AI PREDICTION', 6.9, 5.0, 2.0, 1.5, PURPLE,
         'Prediction (/predict)\n7-Input Form\nOLS Regression Model\nExplainable AI (XAI)\nOvervaluation Detection'),
        ('ANALYSIS PAGES', 9.1, 5.0, 2.0, 1.5, EMERALD,
         '8 Analysis Pages\nFactors · Evaluation\nClassification · Charts\nRecommend · Compare\nInvest · Affordability'),
    ]

    for title, x, y, w, h, color, detail in modules:
        draw_box(ax, x, y, w, h, color=color, text=title, fontsize=10)
        for j, line in enumerate(detail.split('\n')):
            ax.text(x + w/2, y + h - 0.35 - j * 0.2, line, ha='center', fontsize=6.5,
                    color=WHITE, alpha=0.85, zorder=3)

    # Supporting modules row
    support = [
        ('Data Cleaning\n(/cleaning)', SLATE),
        ('Suggestions\n(/suggestions)', SLATE),
        ('Reports\n(/reports)', SLATE),
        ('User Auth\n(/auth)', SLATE),
        ('Bilingual EN/中文\n(300+ translations)', SLATE),
    ]
    for i, (label, color) in enumerate(support):
        x = 0.3 + i * 2.2
        draw_box(ax, x, 3.8, 1.9, 0.85, color=color, text=label, fontsize=8)

    # Connection lines from root to modules
    for x in [1.3, 3.5, 5.7, 7.9, 10.1]:
        ax.plot([5.5, x], [6.15, 5.65], color=SLATE, lw=1, alpha=0.5, zorder=0)

    save_figure(fig, 'Figure_4.2_Website_Architecture.png')

# ═══════════════════════════════════════════════════════════════
# FIGURE 4.3: Entity-Relationship Diagram
# ═══════════════════════════════════════════════════════════════
def create_fig_4_3():
    fig, ax = plt.subplots(figsize=(11, 7))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 7)
    ax.axis('off')

    ax.text(5.5, 6.8, 'Entity-Relationship Diagram — Database Schema', ha='center',
            fontsize=13, fontweight='bold', color=TEXT_DARK)
    ax.text(5.5, 6.5, 'SQLite Database: 5 Tables via SQLAlchemy ORM', ha='center',
            fontsize=9, color=TEXT_MUTED)

    def draw_entity(ax, x, y, w, h, name, color, columns):
        """Draw an entity box with columns."""
        # Header
        header = FancyBboxPatch((x, y + h - 0.35), w, 0.35, boxstyle="round,pad=0.04",
                                facecolor=color, edgecolor='none', zorder=2)
        ax.add_patch(header)
        ax.text(x + w/2, y + h - 0.175, name, ha='center', va='center',
                fontsize=8, fontweight='bold', color=WHITE, zorder=3)

        # Body
        body = FancyBboxPatch((x, y), w, h - 0.35, boxstyle="round,pad=0.04",
                              facecolor=WHITE, edgecolor=color, linewidth=1.5, zorder=1)
        ax.add_patch(body)

        # Columns
        for i, (col, col_type) in enumerate(columns):
            cy = y + h - 0.55 - i * 0.2
            ax.text(x + 0.1, cy, col, fontsize=6.5, color=TEXT_DARK, va='center', zorder=3)
            ax.text(x + w - 0.1, cy, col_type, fontsize=6, color=TEXT_MUTED, va='center', ha='right', zorder=3)
            if i > 0:
                ax.plot([x + 0.05, x + w - 0.05], [cy + 0.12, cy + 0.12],
                        color=BORDER, lw=0.5, zorder=1)

    # ── LISTINGS (center, largest) ──
    listing_cols = [
        ('PK id', 'INTEGER'),
        ('listing_id', 'VARCHAR(32) UNIQUE'),
        ('community_name', 'VARCHAR(128)'),
        ('district', 'VARCHAR(64)'),
        ('total_price', 'FLOAT'),
        ('unit_price', 'FLOAT'),
        ('floor_area', 'FLOAT'),
        ('layout', 'VARCHAR(32)'),
        ('bedrooms', 'INTEGER'),
        ('building_age', 'INTEGER'),
        ('near_subway', 'INTEGER'),
        ('... 10 more columns', ''),
    ]
    draw_entity(ax, 3.8, 1.5, 3.5, 3.0, 'listings (21 columns)', BLUE_PRIMARY, listing_cols)

    # ── USERS (top left) ──
    user_cols = [
        ('PK id', 'INTEGER'),
        ('username', 'VARCHAR(64) UNIQUE'),
        ('email', 'VARCHAR(128) UNIQUE'),
        ('password_hash', 'VARCHAR(256)'),
        ('created_at', 'DATETIME'),
    ]
    draw_entity(ax, 0.5, 4.2, 2.6, 1.4, 'users (5 columns)', CYAN, user_cols)

    # ── FAVORITES (bottom left) ──
    fav_cols = [
        ('PK id', 'INTEGER'),
        ('FK user_id', 'INTEGER'),
        ('listing_id', 'VARCHAR(32)'),
        ('community_name', 'VARCHAR(128)'),
        ('district', 'VARCHAR(64)'),
        ('total_price', 'FLOAT'),
        ('... 4 more columns', ''),
    ]
    draw_entity(ax, 0.5, 1.3, 2.6, 1.8, 'favorites (10 columns)', PURPLE, fav_cols)

    # ── SEARCH_HISTORY (top right) ──
    hist_cols = [
        ('PK id', 'INTEGER'),
        ('FK user_id', 'INTEGER'),
        ('search_type', 'VARCHAR(32)'),
        ('params_json', 'TEXT'),
        ('results_count', 'INTEGER'),
        ('created_at', 'DATETIME'),
    ]
    draw_entity(ax, 8.0, 4.2, 2.6, 1.6, 'search_history (6 cols)', EMERALD, hist_cols)

    # ── ANALYSIS_CACHE (bottom right) ──
    cache_cols = [
        ('PK id', 'INTEGER'),
        ('analysis_type', 'VARCHAR(64)'),
        ('result_data', 'TEXT (JSON)'),
        ('created_at', 'DATETIME'),
    ]
    draw_entity(ax, 8.0, 1.8, 2.6, 1.2, 'analysis_cache (4 cols)', AMBER, cache_cols)

    # ── RELATIONSHIP LINES ──
    # User → Favorite (1:N)
    ax.annotate('', xy=(0.5, 2.8), xytext=(1.8, 4.2),
                arrowprops=dict(arrowstyle='-', color=SLATE, lw=1.5, connectionstyle='arc3,rad=0.2'))
    ax.text(0.3, 3.5, '1:N', fontsize=8, fontweight='bold', color=TEXT_MUTED, rotation=90, va='center')

    # User → SearchHistory (1:N)
    ax.annotate('', xy=(9.0, 4.2), xytext=(3.1, 4.2),
                arrowprops=dict(arrowstyle='-', color=SLATE, lw=1.5))
    ax.text(6.0, 4.35, '1:N', fontsize=8, fontweight='bold', color=TEXT_MUTED, ha='center')

    # Legend
    ax.text(0.5, 0.5, 'PK = Primary Key | FK = Foreign Key | 1:N = One-to-Many Relationship',
            fontsize=7, color=TEXT_MUTED)
    ax.text(0.5, 0.25, 'Database: SQLite | ORM: SQLAlchemy | File: database/housing.db (1,016 KB) | All tables managed via models.py',
            fontsize=7, color=TEXT_MUTED)

    save_figure(fig, 'Figure_4.3_ER_Diagram.png')

# ═══════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════
# ═══════════════════════════════════════════════════════════════
# FIGURE 3.2: Web Scraping Process
# ═══════════════════════════════════════════════════════════════
def create_fig_3_2():
    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.set_xlim(0, 9)
    ax.set_ylim(0, 5.5)
    ax.axis('off')
    ax.set_facecolor(WHITE)

    ax.text(4.5, 5.3, 'Web Scraping Process — HTTP Request Pipeline', ha='center',
            fontsize=13, fontweight='bold', color=TEXT_DARK)
    ax.text(4.5, 5.0, 'Data Extraction from cq.lianjia.com with Anti-Ban Measures',
            ha='center', fontsize=9, color=TEXT_MUTED)

    steps = [
        ('TARGET WEBSITE', 'cq.lianjia.com/ershoufang', BLUE_PRIMARY, '1'),
        ('HTTP REQUEST', 'GET with rotating User-Agent\n(5 agents, random selection)', BLUE_LIGHT, '2'),
        ('HTML PARSING', 'BeautifulSoup4 + lxml\nCSS Selector: .info.clear', CYAN, '3'),
        ('DATA EXTRACTION', '20+ fields per listing\n(listing_id, price, area, layout...)', PURPLE, '4'),
        ('DATA VALIDATION', 'Type checking + null handling\nDomain bounds verification', EMERALD, '5'),
        ('CSV STORAGE', 'Incremental save every 30 listings\nchongqing_housing_raw.csv', AMBER, '6'),
    ]

    for i, (title, sub, color, num) in enumerate(steps):
        x = 0.5 + i * 1.4
        y = 2.6
        draw_box(ax, x, y, 1.2, 1.6, color=color, text=title, subtext=sub, fontsize=7.5, subfontsize=6.5)
        # Step badge
        badge = FancyBboxPatch((x + 0.42, y + 1.25), 0.35, 0.22, boxstyle="round,pad=0.03",
                               facecolor=color, edgecolor='none', alpha=0.2, zorder=2)
        ax.add_patch(badge)
        ax.text(x + 0.6, y + 1.36, num, ha='center', va='center',
                fontsize=8, fontweight='bold', color=color, zorder=3)
        # Arrow
        if i < len(steps) - 1:
            draw_arrow(ax, x + 1.2, y + 0.8, x + 1.4, y + 0.8, color=SLATE)

    # Anti-ban measures callout
    callout = FancyBboxPatch((0.5, 0.3), 8.0, 1.6, boxstyle="round,pad=0.1",
                              facecolor=SLATE, edgecolor='none', alpha=0.08, zorder=1)
    ax.add_patch(callout)
    ax.text(4.5, 1.75, 'ANTI-BAN MEASURES', ha='center', fontsize=9, fontweight='bold', color=SLATE)
    measures = 'Rate Limiting: 2–5s random delays between requests  |  Retry Logic: 3 attempts with exponential backoff  |  Incremental Saving: CSV flush every 30 records'
    ax.text(4.5, 1.35, measures, ha='center', fontsize=7, color=TEXT_MUTED)
    ax.text(4.5, 0.95, 'Ethical Scraping: robots.txt compliant  |  Academic Research Use Only  |  Small fraction of total listing inventory',
            ha='center', fontsize=7, color=TEXT_MUTED)

    save_figure(fig, 'Figure_3.2_Web_Scraping_Process.png')

# ═══════════════════════════════════════════════════════════════
# FIGURE 3.3: Data Cleaning Pipeline
# ═══════════════════════════════════════════════════════════════
def create_fig_3_3():
    fig, ax = plt.subplots(figsize=(7, 8))
    ax.set_xlim(0, 7)
    ax.set_ylim(0, 8)
    ax.axis('off')
    ax.set_facecolor(WHITE)

    ax.text(3.5, 7.8, 'Six-Step Data Cleaning Pipeline', ha='center',
            fontsize=13, fontweight='bold', color=TEXT_DARK)
    ax.text(3.5, 7.5, 'From Raw Scraped Data to Analysis-Ready Dataset',
            ha='center', fontsize=9, color=TEXT_MUTED)

    steps = [
        ('STEP 1', 'Missing Value\nHandling', 'Drop critical nulls (price, area).\nImpute categoricals with mode,\nnumeric with median.', BLUE_PRIMARY),
        ('STEP 2', 'Duplicate\nRemoval', 'Remove exact duplicate rows.\nDeduplicate by listing_id\n(keep first occurrence).', BLUE_LIGHT),
        ('STEP 3', 'Outlier\nProcessing', 'IQR x3.0 + domain bounds.\nPrice: 5-3,000 | Area: 15-500.\nPreserve legitimate luxury units.', CYAN),
        ('STEP 4', 'Format\nConversion', 'Parse Chinese text to numeric:\n"89.5㎡" → 89.5\n"中楼层(共28层)" → Mid+28.', PURPLE),
        ('STEP 5', 'Text\nStandardization', 'Unify inconsistent Chinese terms:\n"朝南/南向/正南" → "南"\n"精装/精装修" → "精装修".', EMERALD),
        ('STEP 6', 'Derived Field\nComputation', 'Parse bedrooms+LR from layout.\nCompute building_age =\n2026 - construction_year.', AMBER),
    ]

    for i, (num, title, detail, color) in enumerate(steps):
        y = 6.7 - i * 1.02
        # Number badge
        badge = FancyBboxPatch((0.3, y + 0.15), 0.55, 0.5, boxstyle="round,pad=0.06",
                               facecolor=color, edgecolor='none', zorder=2)
        ax.add_patch(badge)
        ax.text(0.575, y + 0.4, str(i+1).zfill(2), ha='center', va='center',
                fontsize=11, fontweight='bold', color=WHITE, zorder=3)
        # Title
        ax.text(1.15, y + 0.45, title, fontsize=9, fontweight='bold', color=color, va='center', zorder=3)
        # Detail
        ax.text(1.15, y + 0.1, detail, fontsize=7.5, color=TEXT_MUTED, va='center', zorder=3)
        # Connector
        if i < len(steps) - 1:
            ax.plot([0.575, 0.575], [y - 0.05, y - 0.55], color=color, lw=1.5, alpha=0.4, zorder=1)

    # Before/After summary
    draw_box(ax, 0.3, 0.15, 3.0, 0.5, color=DANGER,
             text='BEFORE: Raw CSV\n~3,700 records, 21 columns, inconsistent', fontsize=7)
    draw_box(ax, 3.7, 0.15, 3.0, 0.5, color=SUCCESS,
             text='AFTER: Clean CSV\n3,482 records, 19 columns, analysis-ready', fontsize=7)
    ax.annotate('', xy=(3.65, 0.4), xytext=(3.35, 0.4),
                arrowprops=dict(arrowstyle='->', color=SLATE, lw=2))

    save_figure(fig, 'Figure_3.3_Data_Cleaning_Pipeline.png')

if __name__ == '__main__':
    print('Generating report diagrams...')
    create_fig_3_1()
    create_fig_3_2()
    create_fig_3_3()
    create_fig_3_4()
    create_fig_3_5()
    create_fig_4_1()
    create_fig_4_2()
    create_fig_4_3()
    print(f'\nAll 8 diagrams saved to {OUTPUT_DIR}/')
