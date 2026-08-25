import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors


def clean_and_report(
    input_file="raw_sales_data.csv",
    output_cleaned="cleaned_sales_data.csv",
    output_summary="sales_summary_report.csv",
    pdf_report="Executive_Sales_Report.pdf",
    chart_image="revenue_chart.png"
):
    print("Starting automated data cleaning and reporting workflow...")

    if not os.path.exists(input_file):
        print(f"ERROR: {input_file} not found.")
        return

    # 1. Load raw data
    df = pd.read_csv(input_file)
    original_rows = len(df)
    print(f"Loaded {original_rows} raw rows.")

    # 2. Remove duplicates
    duplicate_count = df.duplicated().sum()
    df = df.drop_duplicates().copy()

    # 3. Standardize text fields
    df["Product_Category"] = (
        df["Product_Category"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .str.title()
    )

    df["Region"] = (
        df["Region"]
        .fillna("Not Specified")
        .astype(str)
        .str.strip()
        .str.title()
    )

    df["Region"] = df["Region"].replace(
        {"Unknown": "Not Specified", "Nan": "Not Specified"}
    )

    # 4. Handle missing numeric values using median
    missing_units = df["Units_Sold"].isna().sum()
    missing_prices = df["Unit_Price"].isna().sum()

    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

    # 5. Feature engineering
    df["Total_Revenue"] = (df["Units_Sold"] * df["Unit_Price"]).round(2)

    # 6. Save cleaned master data
    df.to_csv(output_cleaned, index=False)

    # 7. Generate category summary
    summary = (
        df.groupby("Product_Category")
        .agg(
            Total_Units_Ordered=("Units_Sold", "sum"),
            Average_Unit_Price=("Unit_Price", "mean"),
            Gross_Revenue=("Total_Revenue", "sum"),
            Transaction_Count=("Transaction_ID", "count")
        )
        .round(2)
        .reset_index()
    )

    summary.to_csv(output_summary, index=False)

    # 8. Generate automated chart
    plt.figure(figsize=(9, 5))
    plt.bar(summary["Product_Category"], summary["Gross_Revenue"])
    plt.title("Gross Revenue by Product Category")
    plt.xlabel("Product Category")
    plt.ylabel("Gross Revenue")
    plt.xticks(rotation=15)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(chart_image, dpi=200)
    plt.close()

    # 9. Generate PDF executive report
    doc = SimpleDocTemplate(
        pdf_report,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Heading1"],
        fontSize=22,
        leading=26,
        spaceAfter=12
    )
    subtitle_style = ParagraphStyle(
        "DocSubtitle",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        spaceAfter=18
    )
    h2_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=14,
        leading=18,
        spaceBefore=12,
        spaceAfter=8
    )

    story = [
        Paragraph("Executive Automated Performance Report", title_style),
        Paragraph(
            "<b>Project:</b> Data Cleaning & Reporting Automation<br/>"
            "<b>Pipeline:</b> Python + Pandas + Matplotlib + ReportLab<br/>"
            "<b>Status:</b> Automated and Production-Ready",
            subtitle_style
        )
    ]

    story.append(
        Paragraph(
            f"Processed <b>{len(df)}</b> unique records. "
            f"Removed <b>{duplicate_count}</b> duplicate rows, "
            f"imputed <b>{missing_units + missing_prices}</b> missing numeric values, "
            "standardized categorical fields, and generated automated reporting outputs.",
            styles["BodyText"]
        )
    )

    story.append(Spacer(1, 15))
    story.append(Paragraph("Category Financial Performance", h2_style))

    table_data = [["Category", "Units", "Avg Price", "Revenue", "Transactions"]]
    for _, row in summary.iterrows():
        table_data.append([
            str(row["Product_Category"]),
            str(int(row["Total_Units_Ordered"])),
            f"${row['Average_Unit_Price']:,.2f}",
            f"${row['Gross_Revenue']:,.2f}",
            str(int(row["Transaction_Count"]))
        ])

    table = Table(table_data, colWidths=[120, 70, 85, 100, 80])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1A365D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D9E2EC")),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
    ]))
    story.append(table)

    story.append(Spacer(1, 18))
    story.append(Paragraph("Automated Revenue Visualization", h2_style))
    story.append(Image(chart_image, width=450, height=250))

    doc.build(story)

    print("\nSUCCESS")
    print(f"Cleaned data: {output_cleaned}")
    print(f"Summary report: {output_summary}")
    print(f"PDF report: {pdf_report}")
    print(f"Chart: {chart_image}")


if __name__ == "__main__":
    clean_and_report()
