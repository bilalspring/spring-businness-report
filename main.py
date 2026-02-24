# SECTION 5: Main Execution
# This is the entry point. We generate data, run analysis,
# create charts, and produce both PDF reports.

import os

from springlane_analysis import (
    generate_fake_data,
    analyze_demographics,
    analyze_products,
    analyze_sales_over_time,
    compute_restock_predictions,
    create_charts,
    build_pdf,
)


def main():
    print("=" * 50)
    print("SpringLane - Retail Analysis Algorithm")
    print("=" * 50)

    # Output directory
    output_dir = "/sessions/funny-modest-ptolemy/mnt/POC 1"
    charts_dir = "/sessions/funny-modest-ptolemy"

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
