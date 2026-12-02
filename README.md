Student Grade & Performance Analytics System (CSE101)

A modular Python application built for Programming for Problem Solving Using Python (CSE101) covering Units 1–4. It processes multi-subject marks and attendance records across Undergraduate (UG) and Postgraduate (PG) students, enforces program-specific grading and validation rules, ranks performance, flags at-risk students, generates summary reports, and produces analytical visualizations.

Project Structure

models.py (Units 2 & 3): Defines the SUBJECTS tuple, custom validation exceptions (StudentDataError, InvalidMarksError, InvalidAttendanceError), recursive_nested_average() for nested mark structures, the encapsulated Student base class, and polymorphic UGStudent and PGStudent subclasses.

storage.py (Units 2 & 3): Provides the stream_csv_rows() generator, duplicate-filtering CSV loader (load_students_from_csv()), processed CSV exporter (save_students_to_csv()), JSON summary generator (export_summary_json()), and lambda-based sorting (rank_students()).

analysis.py (Unit 4): Runs the Pandas data cleaning pipeline, computes NumPy statistics and Pearson correlation (r), groups performance by program, flags at-risk students, writes insights_summary.txt, and saves four charts (chart1_scatter_corr.png, chart2_subject_boxplot.png, chart3_toppers_bar.png, and chart4_dist_heatmap.png).

main.py (Unit 1): Provides the interactive menu-driven CLI with input validation (get_valid_float()), formatted table output (display_student_table()), student registration (add_new_student_cli()), search, analytics execution, and report exporting.

Key Capabilities & Outputs

Dataset & Grading: Evaluates 75 student records (44 UG, 31 PG) across Web_Dev, Python, Maths_and_Stats, CS, and Data_Science, applying program-specific minimum marks and grade thresholds.

At-Risk Identification: Flags students with attendance below 75.0% or aggregate percentage below 50.0% for academic support.

Generated Artifacts:

processed_students_grades.csv — Cleaned records with totals, percentages, and computed grades.

performance_summary.json — Cohort counts, grade frequency distribution, and top performers.

insights_summary.txt — Statistical summary, program averages, subject diagnostics, and at-risk overview.

Four Matplotlib/Seaborn charts covering attendance vs. score correlation, subject score distributions, top-10 leaderboard, and score distribution with subject correlations.

How to Run

Place students_data.csv in the project directory alongside models.py, storage.py, analysis.py, and main.py.

Ensure numpy, pandas, matplotlib, and seaborn are installed.

Run the application:

python main.py


Use the interactive menu (1–6, 0 to exit) to view rankings, search student IDs, add validated records, inspect at-risk students, run analytics/charts, or export CSV and JSON reports.
