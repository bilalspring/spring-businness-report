# SpringLane — POC 1

Proof-of-concept for a retail purchase analysis pipeline aimed at a clothing store. The project simulates customer transactions, runs basic analytics on them, and produces two deliverables from the same dataset:

- **Bilingual PDF reports** (English + French) generated with ReportLab, including charts and restocking recommendations.
- **An interactive React dashboard** (Vite + Recharts) that explores the same data in the browser.

This is an early prototype — the data is fully simulated, and the analysis logic is intentionally simple so it can be reviewed end-to-end on a single screen.

---

## What the project does

1. **Generates fake retail data** — a catalog of ~10 clothing products, ~14 fictitious customers, and 50 random transactions spread over a 30-day window.
2. **Analyzes purchase behavior** — customer demographics (gender, age groups), product performance (units sold, revenue, sell-through rate), and daily sales trends.
3. **Predicts restocking needs** — a simple rule based on sell-through:
   - `> 80%` → `URGENT` (suggest reorder = stock × 1.5)
   - `> 50%` → `RECOMMENDED` (suggest reorder = stock × 0.75)
   - otherwise → `OK`
4. **Renders the output** — either as a static PDF report (one in English, one in French) or as a live React dashboard.

---

## Repository layout

```
POC 1/
├── simulation.py              # Step 1: generates fake data → FakeData/*.json
├── springlane_analysis.py     # Step 2: analytics + PDF report builder
├── requirements.txt           # Python dependencies
├── FakeData/                  # Generated JSON dataset (products + transactions)
├── output/                    # Generated PDF reports + chart PNGs (gitignored)
└── springlane-dashboard/      # Vite + React 19 dashboard app
    ├── src/
    ├── package.json
    └── vite.config.js
```

---

## Getting started

### Prerequisites

- Python 3.10+
- Node.js 18+ (only needed for the React dashboard)

### 1. Python pipeline (data + PDF reports)

```bash
# Clone and enter the repo
git clone <your-repo-url>
cd "POC 1"

# Create and activate a virtualenv
python3 -m venv .venv
source .venv/bin/activate          # macOS / Linux
# .venv\Scripts\activate           # Windows

# Install dependencies
pip install -r requirements.txt

# Step A — generate fake data into FakeData/
python simulation.py

# Step B — run the analysis and build the PDF reports
python springlane_analysis.py
```

After the second command, two PDFs appear under `output/`:

- `SpringLane_Report_EN.pdf`
- `SpringLane_Report_FR.pdf`

Charts used in the reports are also saved as PNGs under `output/charts/`.

### 2. React dashboard

```bash
cd springlane-dashboard
npm install
npm run dev
```

Then open the URL printed by Vite (typically <http://localhost:5173>). The dashboard ships with the same simulated dataset hard-coded into the component, so it runs without the Python pipeline.

To build a static bundle:

```bash
npm run build
npm run preview
```

---

## Tech stack

**Backend / analytics**
- `pandas`, `numpy` — data manipulation
- `matplotlib` — chart generation
- `reportlab` — PDF assembly
- `seaborn`, `scipy` — listed in `requirements.txt` (currently unused; kept for upcoming analyses)

**Frontend**
- React 19 + Vite 7
- Recharts for charting
- ESLint flat config

---

## How the pieces fit together

```
┌────────────────┐     JSON      ┌──────────────────────┐     PDF
│ simulation.py  │ ────────────▶ │ springlane_analysis  │ ────────▶ output/*.pdf
└────────────────┘  FakeData/    │  + matplotlib        │           output/charts/*.png
                                 │  + reportlab         │
                                 └──────────────────────┘

┌──────────────────────────────┐
│ springlane-dashboard (Vite)  │  ◀── inline simulated data ──▶  recharts visualizations
└──────────────────────────────┘
```

The Python pipeline and the React dashboard are independent — they don't share a runtime. They both read essentially the same simulated dataset, but the dashboard inlines its copy in `App.jsx` rather than reading the JSON files. Unifying the two data sources is a logical next step.

---

## Roadmap / known limitations

- **Data is simulated.** Replacing `FakeData/*.json` (and the dataset inlined in the dashboard) with a real data source — a database query or a CSV export — is the obvious next step.
- **The dashboard inlines its own copy of the data** in `springlane-dashboard/src/App.jsx` instead of reading the same JSON files as the Python pipeline. Unifying the two data sources is a logical follow-up.
- **Restocking heuristic is naïve.** The 50% / 80% sell-through thresholds are placeholders. A more realistic model would account for restock lead time, sales velocity over a rolling window, and seasonality.
- **`seaborn` and `scipy`** are declared in `requirements.txt` but not imported anywhere yet.
- **No tests yet.** A small suite around `analyze_products` and `compute_restock_predictions` would catch regressions on the analytics rules.

---

## Author

Bilal Delais
