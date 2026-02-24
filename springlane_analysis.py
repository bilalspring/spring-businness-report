"""
SpringLane - Minimal Retail Purchase Analysis Algorithm
========================================================
This script simulates a small dataset of retail purchases,
performs basic analysis, and generates two PDF reports
(English and French) with purchase behavior insights
and restocking predictions for a clothing store.

Author: Bilal Delais
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import random
import os

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, HRFlowable
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT



# SECTION 1: Simulated Data Generation
# We create a small fake dataset to mimic real purchase data
# from a clothing retail store. In production, this would come
# from the SpringLane app database.

def generate_fake_data():
    """Generate a small simulated dataset of retail purchases."""

    random.seed(42)
    np.random.seed(42)

    # Product catalog for a basic clothing store
    products = [
        {"id": "P001", "name": "T-Shirt Basique",    "category": "Tops",       "price": 19.99, "stock": 45},
        {"id": "P002", "name": "Jean Slim",           "category": "Bottoms",    "price": 49.99, "stock": 30},
        {"id": "P003", "name": "Veste en Jean",       "category": "Outerwear",  "price": 79.99, "stock": 15},
        {"id": "P004", "name": "Robe d'Ete",          "category": "Dresses",    "price": 39.99, "stock": 25},
        {"id": "P005", "name": "Pull en Laine",       "category": "Tops",       "price": 59.99, "stock": 20},
        {"id": "P006", "name": "Short Chino",         "category": "Bottoms",    "price": 29.99, "stock": 35},
        {"id": "P007", "name": "Chemise Lin",         "category": "Tops",       "price": 44.99, "stock": 18},
        {"id": "P008", "name": "Jupe Plissee",        "category": "Dresses",    "price": 34.99, "stock": 22},
    ]

    # Customer list (small set)
    customers = []
    first_names = ["Alice", "Bruno", "Chloe", "David", "Emma", "Farid", "Gina", "Hugo", "Ines", "Jules"]
    genders = ["F", "M", "F", "M", "F", "M", "F", "M", "F", "M"]
    ages = [23, 34, 28, 41, 19, 36, 45, 27, 31, 22]

    for i in range(len(first_names)):
        customers.append({
            "customer_id": f"C{i+1:03d}",
            "name": first_names[i],
            "gender": genders[i],
            "age": ages[i],
        })

    # Generate purchase transactions over the last 30 days
    transactions = []
    base_date = datetime(2026, 2, 1)

    for _ in range(50):
        customer = random.choice(customers)
        product = random.choice(products)
        qty = random.randint(1, 3)
        day_offset = random.randint(0, 90)  # Purchases spread over 3 months
        purchase_date = base_date + timedelta(days=day_offset)

        transactions.append({
            "date": purchase_date.strftime("%Y-%m-%d"),
            "customer_id": customer["customer_id"],
            "customer_name": customer["name"],
            "gender": customer["gender"],
            "age": customer["age"],
            "product_id": product["id"],
            "product_name": product["name"],
            "category": product["category"],
            "unit_price": product["price"],
            "quantity": qty,
            "total": round(product["price"] * qty, 2),
        })

    df_transactions = pd.DataFrame(transactions)
    df_products = pd.DataFrame(products)

    return df_transactions, df_products



# SECTION 2: Data Analysis Functions
# Basic analysis of purchase patterns. Each function returns
# a simple result (dict, DataFrame, or value).

def analyze_demographics(df):
    """Compute basic customer demographics from transactions."""

    # Unique customers
    customers = df.drop_duplicates(subset="customer_id")
    total_customers = len(customers)

    # Gender split
    gender_counts = customers["gender"].value_counts().to_dict()

    # Age groups
    bins = [0, 24, 34, 44, 100]
    labels = ["18-24", "25-34", "35-44", "45+"]
    customers = customers.copy()
    customers["age_group"] = pd.cut(customers["age"], bins=bins, labels=labels)
    age_distribution = customers["age_group"].value_counts().sort_index().to_dict()

    return {
        "total_customers": total_customers,
        "gender": gender_counts,
        "age_groups": age_distribution,
    }


def analyze_products(df, df_products):
    """Analyze product performance: units sold, revenue, sell-through."""

    # Units sold and revenue per product
    product_stats = df.groupby("product_id").agg(
        product_name=("product_name", "first"),
        units_sold=("quantity", "sum"),
        revenue=("total", "sum"),
    ).reset_index()

    # Merge with stock to compute sell-through rate (mesure how much of the stock was sold)
    product_stats = product_stats.merge(
        df_products[["id", "stock"]], left_on="product_id", right_on="id", how="left"
    )
    product_stats["sell_through"] = (
        product_stats["units_sold"] / product_stats["stock"] * 100
    ).round(1)

    product_stats = product_stats.sort_values("revenue", ascending=False)

    return product_stats


def analyze_sales_over_time(df):
    """Compute daily sales totals for trend analysis."""

    daily = df.groupby("date").agg(
        daily_revenue=("total", "sum"),
        daily_transactions=("total", "count"),
    ).reset_index()
    daily = daily.sort_values("date")

    return daily


def compute_restock_predictions(product_stats):
    """
    Simple restocking prediction based on sell-through rate.
    If sell-through > 80% -> urgent restock needed
    If sell-through > 50% -> restock recommended
    Otherwise -> stock is sufficient
    """

    predictions = []
    for _, row in product_stats.iterrows():
        st = row["sell_through"]
        remaining = row["stock"] - row["units_sold"]
        if remaining < 0:
            remaining = 0

        if st > 80:
            status = "URGENT"
            suggested_qty = int(row["stock"] * 1.5)
        elif st > 50:
            status = "RECOMMENDED"
            suggested_qty = int(row["stock"] * 0.75)
        else:
            status = "OK"
            suggested_qty = 0

        predictions.append({
            "product_id": row["product_id"],
            "product_name": row["product_name"],
            "units_sold": row["units_sold"],
            "remaining_stock": remaining,
            "sell_through_pct": st,
            "restock_status": status,
            "suggested_reorder": suggested_qty,
        })

    return pd.DataFrame(predictions)



# SECTION 3: Chart Generation
# We generate simple matplotlib charts and save them as images
# so we can embed them in the PDF reports.

def create_charts(df, product_stats, daily_sales, output_dir):
    """Generate charts and save them as PNG files."""

    chart_paths = {}

    # --- Chart 1: Revenue by product (horizontal bar) ---
    fig, ax = plt.subplots(figsize=(7, 3.5))
    top = product_stats.head(8)
    ax.barh(top["product_name"], top["revenue"])
    ax.set_xlabel("Revenue (EUR)")
    ax.set_title("Revenue by Product")
    ax.invert_yaxis()
    plt.tight_layout()
    path = os.path.join(output_dir, "chart_revenue.png")
    fig.savefig(path, dpi=150)
    plt.close(fig)
    chart_paths["revenue"] = path

    # --- Chart 2: Daily sales trend (line chart) ---
    fig, ax = plt.subplots(figsize=(7, 3))
    dates = pd.to_datetime(daily_sales["date"])
    ax.plot(dates, daily_sales["daily_revenue"], marker="o", markersize=3)
    ax.set_ylabel("Revenue (EUR)")
    ax.set_title("Daily Sales Trend")
    ax.tick_params(axis="x", rotation=45)
    plt.tight_layout()
    path = os.path.join(output_dir, "chart_trend.png")
    fig.savefig(path, dpi=150)
    plt.close(fig)
    chart_paths["trend"] = path

    # --- Chart 3: Gender distribution (pie chart) ---
    demographics = analyze_demographics(df)
    fig, ax = plt.subplots(figsize=(4, 3))
    labels = list(demographics["gender"].keys())
    values = list(demographics["gender"].values())
    ax.pie(values, labels=labels, autopct="%1.0f%%", colors=["#E07B39", "#4A90D9"])
    ax.set_title("Customer Gender Split")
    plt.tight_layout()
    path = os.path.join(output_dir, "chart_gender.png")
    fig.savefig(path, dpi=150)
    plt.close(fig)
    chart_paths["gender"] = path

    return chart_paths



# SECTION 4: PDF Report Generation
# We build the report using reportlab's Platypus framework.
# The same data is used for both the English and French versions;
# only the text labels change.

def get_text_content(lang="en"):
    """
    Return all text strings for the report in the given language.
    This keeps translation simple and centralized.
    """

    if lang == "fr":
        return {
            "title": "SpringLane - Rapport d'Analyse",
            "subtitle": "Analyse des Comportements d'Achat & Previsions de Reassort",
            "date_label": "Periode d'analyse",
            "period": "1 Fevrier 2026 - 30 Avril 2026",
            "section_demo": "1. Profil Client",
            "total_customers": "Nombre de clients uniques",
            "gender_split": "Repartition par genre",
            "age_dist": "Distribution par age",
            "section_products": "2. Performance Produits",
            "col_product": "Produit",
            "col_sold": "Vendus",
            "col_revenue": "CA (EUR)",
            "col_sellthrough": "Ecoulement %",
            "section_trends": "3. Tendances de Ventes",
            "section_restock": "4. Previsions de Reassort",
            "col_remaining": "Stock Restant",
            "col_status": "Statut",
            "col_reorder": "Qte a Commander",
            "status_urgent": "URGENT",
            "status_recommended": "RECOMMANDE",
            "status_ok": "OK",
            "footer": "Rapport genere automatiquement par SpringLane Analytics",
            "section_summary": "5. Resume",
            "summary_text": (
                "Ce rapport presente une analyse des donnees d'achat collectees "
                "sur la periode. Les produits a fort taux d'ecoulement necessitent "
                "un reassort prioritaire. Les tendances montrent des variations "
                "quotidiennes qui doivent etre surveillees pour optimiser les stocks."
            ),
        }
    else:
        return {
            "title": "SpringLane - Analysis Report",
            "subtitle": "Purchase Behavior Analysis & Restocking Predictions",
            "date_label": "Analysis period",
            "period": "February 1, 2026 - April 30, 2026",
            "section_demo": "1. Customer Profile",
            "total_customers": "Unique customers",
            "gender_split": "Gender split",
            "age_dist": "Age distribution",
            "section_products": "2. Product Performance",
            "col_product": "Product",
            "col_sold": "Sold",
            "col_revenue": "Revenue (EUR)",
            "col_sellthrough": "Sell-through %",
            "section_trends": "3. Sales Trends",
            "section_restock": "4. Restocking Predictions",
            "col_remaining": "Remaining Stock",
            "col_status": "Status",
            "col_reorder": "Reorder Qty",
            "status_urgent": "URGENT",
            "status_recommended": "RECOMMENDED",
            "status_ok": "OK",
            "footer": "Report auto-generated by SpringLane Analytics",
            "section_summary": "5. Summary",
            "summary_text": (
                "This report presents an analysis of purchase data collected "
                "over the period. Products with high sell-through rates require "
                "priority restocking. Daily trends show variations that should "
                "be monitored to optimize inventory levels."
            ),
        }


def build_pdf(filename, lang, demographics, product_stats, restock_df, chart_paths):
    """Build a single PDF report in the given language."""

    txt = get_text_content(lang)

    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
    )

    # Custom styles
    styles = getSampleStyleSheet()
    style_title = ParagraphStyle(
        "CustomTitle", parent=styles["Title"],
        fontSize=22, textColor=colors.HexColor("#1A1A2E"),
        spaceAfter=6,
    )
    style_subtitle = ParagraphStyle(
        "CustomSubtitle", parent=styles["Normal"],
        fontSize=11, textColor=colors.HexColor("#555555"),
        alignment=TA_CENTER, spaceAfter=20,
    )
    style_section = ParagraphStyle(
        "SectionHeader", parent=styles["Heading2"],
        fontSize=14, textColor=colors.HexColor("#4A90D9"),
        spaceBefore=20, spaceAfter=10,
    )
    style_body = styles["Normal"]

    story = []

    # --- Title page ---
    story.append(Spacer(1, 3 * cm))
    story.append(Paragraph(txt["title"], style_title))
    story.append(Paragraph(txt["subtitle"], style_subtitle))
    story.append(Spacer(1, 0.5 * cm))
    story.append(Paragraph(
        f"<b>{txt['date_label']}:</b> {txt['period']}", style_body
    ))
    story.append(Spacer(1, 1 * cm))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#4A90D9")))
    story.append(PageBreak())

    # --- Section 1: Demographics ---
    story.append(Paragraph(txt["section_demo"], style_section))

    story.append(Paragraph(
        f"<b>{txt['total_customers']}:</b> {demographics['total_customers']}",
        style_body
    ))
    story.append(Spacer(1, 4 * mm))

    # Gender
    gender_str = ", ".join([f"{k}: {v}" for k, v in demographics["gender"].items()])
    story.append(Paragraph(
        f"<b>{txt['gender_split']}:</b> {gender_str}", style_body
    ))
    story.append(Spacer(1, 4 * mm))

    # Age groups
    age_str = ", ".join([f"{k}: {v}" for k, v in demographics["age_groups"].items()])
    story.append(Paragraph(
        f"<b>{txt['age_dist']}:</b> {age_str}", style_body
    ))
    story.append(Spacer(1, 6 * mm))

    # Gender chart
    if "gender" in chart_paths:
        story.append(Image(chart_paths["gender"], width=10 * cm, height=7.5 * cm))
    story.append(PageBreak())

    # --- Section 2: Product Performance ---
    story.append(Paragraph(txt["section_products"], style_section))

    # Build product table
    table_data = [[
        txt["col_product"],
        txt["col_sold"],
        txt["col_revenue"],
        txt["col_sellthrough"],
    ]]
    for _, row in product_stats.iterrows():
        table_data.append([
            row["product_name"],
            str(int(row["units_sold"])),
            f"{row['revenue']:.2f}",
            f"{row['sell_through']}%",
        ])

    t = Table(table_data, colWidths=[6 * cm, 2.5 * cm, 3 * cm, 3 * cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#4A90D9")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F5F5F5")]),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(t)
    story.append(Spacer(1, 8 * mm))

    # Revenue chart
    if "revenue" in chart_paths:
        story.append(Image(chart_paths["revenue"], width=16 * cm, height=8 * cm))
    story.append(PageBreak())

    # --- Section 3: Sales Trends ---
    story.append(Paragraph(txt["section_trends"], style_section))
    if "trend" in chart_paths:
        story.append(Image(chart_paths["trend"], width=16 * cm, height=7 * cm))
    story.append(Spacer(1, 1 * cm))

    # --- Section 4: Restocking Predictions ---
    story.append(Paragraph(txt["section_restock"], style_section))

    restock_data = [[
        txt["col_product"],
        txt["col_sold"],
        txt["col_remaining"],
        txt["col_sellthrough"],
        txt["col_status"],
        txt["col_reorder"],
    ]]
    for _, row in restock_df.iterrows():
        # Translate status
        status_key = row["restock_status"].lower()
        status_display = txt.get(f"status_{status_key}", row["restock_status"])

        restock_data.append([
            row["product_name"],
            str(int(row["units_sold"])),
            str(int(row["remaining_stock"])),
            f"{row['sell_through_pct']}%",
            status_display,
            str(row["suggested_reorder"]) if row["suggested_reorder"] > 0 else "-",
        ])

    t2 = Table(restock_data, colWidths=[5 * cm, 1.8 * cm, 2.5 * cm, 2.5 * cm, 2.8 * cm, 2.5 * cm])
    t2.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E07B39")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#FFF5EE")]),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(t2)
    story.append(PageBreak())

    # --- Section 5: Summary ---
    story.append(Paragraph(txt["section_summary"], style_section))
    story.append(Paragraph(txt["summary_text"], style_body))
    story.append(Spacer(1, 2 * cm))

    # Footer
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#CCCCCC")))
    story.append(Spacer(1, 4 * mm))
    footer_style = ParagraphStyle(
        "Footer", parent=styles["Normal"],
        fontSize=8, textColor=colors.HexColor("#999999"),
        alignment=TA_CENTER,
    )
    story.append(Paragraph(txt["footer"], footer_style))

    # Build the PDF
    doc.build(story)
    print(f"  -> PDF generated: {filename}")


def main():
    print("=" * 50)
    print("SpringLane - Retail Analysis Algorithm")
    print("=" * 50)

    # Output directory
    output_dir = "./output"
    charts_dir = "./output/charts"

    # Step 1: Generate simulated data
    print("\n[1/5] Generating simulated data...")
    df_transactions, df_products = generate_fake_data()
    print(f"  -> {len(df_transactions)} transactions, {len(df_products)} products")

    # Step 2: Run analysis
    print("[2/5] Analyzing demographics...")
    demographics = analyze_demographics(df_transactions)

    print("[3/5] Analyzing products...")
    product_stats = analyze_products(df_transactions, df_products)

    daily_sales = analyze_sales_over_time(df_transactions)

    # Step 3: Compute restocking predictions
    print("[4/5] Computing restock predictions...")
    restock_df = compute_restock_predictions(product_stats)

    # Step 4: Generate charts
    print("[5/5] Generating charts...")
    chart_paths = create_charts(df_transactions, product_stats, daily_sales, charts_dir)

    # Step 5: Build PDF reports
    print("\nBuilding PDF reports...")

    build_pdf(
        filename=os.path.join(output_dir, "SpringLane_Report_EN.pdf"),
        lang="en",
        demographics=demographics,
        product_stats=product_stats,
        restock_df=restock_df,
        chart_paths=chart_paths,
    )

    build_pdf(
        filename=os.path.join(output_dir, "SpringLane_Report_FR.pdf"),
        lang="fr",
        demographics=demographics,
        product_stats=product_stats,
        restock_df=restock_df,
        chart_paths=chart_paths,
    )

    print("\nDone! Both reports are ready.")


if __name__ == "__main__":
    main()

