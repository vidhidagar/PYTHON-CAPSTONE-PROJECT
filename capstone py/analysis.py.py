"""
analysis.py
Covers Unit 4: Pandas Data Cleaning/Filtering/Grouping, NumPy Statistics,
3 Matplotlib/Seaborn Visualizations, and Automated Text Insights Export.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from models import SUBJECTS


def run_full_analytics(csv_path: str = "students_data.csv") -> None:
    """Loads dataset into Pandas, cleans data, computes NumPy stats, and saves 3 charts + report."""
    # 1. Load & Clean Data
    df = pd.read_csv(csv_path)
    initial_rows = len(df)
    df.drop_duplicates(subset=["student_id"], inplace=True)
    df.dropna(inplace=True)
    cleaned_rows = len(df)

    # Compute effective grade per program rules
    def assign_grade(row):
        pct = row["Percentage"]
        if row["program"] == "PG":
            if pct >= 85: return "O"
            elif pct >= 75: return "A"
            elif pct >= 60: return "B"
            elif pct >= 50: return "C"
            return "F"
        else:
            if pct >= 85: return "O"
            elif pct >= 70: return "A"
            elif pct >= 55: return "B"
            elif pct >= 40: return "C"
            return "F"

    df["Grade"] = df.apply(assign_grade, axis=1)

    # 2. NumPy Statistical Summary & Correlation
    att_arr = df["attendance"].to_numpy()
    pct_arr = df["Percentage"].to_numpy()
    corr_matrix = np.corrcoef(att_arr, pct_arr)
    r_value = corr_matrix[0, 1]

    subject_stats = {}
    for sub in SUBJECTS:
        arr = df[sub].to_numpy()
        subject_stats[sub] = {
            "mean": float(np.mean(arr)),
            "std": float(np.std(arr)),
            "median": float(np.median(arr)),
            "max": int(np.max(arr)),
        }

    # 3. Grouping & Filtering (Toppers vs At-Risk)
    program_summary = df.groupby("program")[["attendance", "Percentage"]].mean().round(2)
    toppers = df.sort_values(by="Percentage", ascending=False).head(5)
    at_risk = df[(df["attendance"] < 75.0) | (df["Grade"] == "F")]

    # 4. Generate 3 Visualizations
    sns.set_theme(style="whitegrid")

    # Chart 1: Marks-vs-Attendance Scatter Plot with Regression Line
    plt.figure(figsize=(8, 5))
    sns.regplot(
        data=df, x="attendance", y="Percentage",
        scatter_kws={"alpha": 0.75, "color": "#2b5c8f"},
        line_kws={"color": "#d9534f", "label": f"Trendline (r = {r_value:.2f})"}
    )
    plt.axvline(75, color="gray", linestyle="--", label="Min Attendance Threshold (75%)")
    plt.title("Attendance vs. Overall Percentage (with Correlation Trendline)", fontsize=12, fontweight="bold")
    plt.xlabel("Attendance (%)")
    plt.ylabel("Overall Percentage (%)")
    plt.legend()
    plt.tight_layout()
    plt.savefig("chart1_attendance_vs_marks.png", dpi=300)
    plt.close()

    # Chart 2: Subject-wise Box Plot
    plt.figure(figsize=(9, 5))
    melted_df = df.melt(id_vars=["student_id", "program"], value_vars=list(SUBJECTS),
                        var_name="Subject", value_name="Marks")
    sns.boxplot(data=melted_df, x="Subject", y="Marks", palette="Set2")
    plt.title("Subject-Wise Marks Distribution Across All Students", fontsize=12, fontweight="bold")
    plt.xlabel("Subject")
    plt.ylabel("Marks (Out of 100)")
    plt.tight_layout()
    plt.savefig("chart2_subject_boxplot.png", dpi=300)
    plt.close()

    # Chart 3: Grade Distribution by Program (UG vs PG)
    plt.figure(figsize=(8, 5))
    grade_order = ["O", "A", "B", "C", "F"]
    sns.countplot(data=df, x="Grade", hue="program", order=grade_order, palette="viridis")
    plt.title("Grade Distribution by Academic Program (UG vs. PG)", fontsize=12, fontweight="bold")
    plt.xlabel("Grade")
    plt.ylabel("Number of Students")
    plt.legend(title="Program")
    plt.tight_layout()
    plt.savefig("chart3_program_grades.png", dpi=300)
    plt.close()

    # 5. Write Insights Summary to Text File
    report_lines = [
        "=" * 60,
        "STUDENT GRADE & PERFORMANCE ANALYTICS - INSIGHTS REPORT",
        "=" * 60,
        f"Total Records Loaded: {initial_rows} | Clean Valid Records: {cleaned_rows}",
        f"Attendance vs. Percentage Correlation (r): {r_value:.4f} (Strong Positive)",
        "",
        "--- PROGRAM-WISE AVERAGES (UG vs PG) ---",
        program_summary.to_string(),
        "",
        "--- SUBJECT-WISE NUMPY STATISTICS ---",
    ]
    for sub, st in subject_stats.items():
        report_lines.append(
            f"{sub:<18} | Mean: {st['mean']:>5.2f} | Std Dev: {st['std']:>5.2f} | "
            f"Median: {st['median']:>5.1f} | High: {st['max']}"
        )

    report_lines.extend([
        "",
        "--- TOP 5 OVERALL PERFORMERS ---",
        toppers[["student_id", "name", "program", "attendance", "Percentage", "Grade"]].to_string(index=False),
        "",
        f"--- AT-RISK STUDENTS COUNT: {len(at_risk)} (Attendance < 75% or Grade 'F') ---",
        at_risk[["student_id", "name", "program", "attendance", "Percentage", "Grade"]].head(10).to_string(index=False),
        "=" * 60,
    ])

    report_text = "\n".join(report_lines)
    with open("insights_report.txt", mode="w", encoding="utf-8") as f:
        f.write(report_text)

    print("\n" + report_text)
    print("\nSaved charts: chart1_attendance_vs_marks.png, chart2_subject_boxplot.png, chart3_program_grades.png")
    print("Saved summary: insights_report.txt")