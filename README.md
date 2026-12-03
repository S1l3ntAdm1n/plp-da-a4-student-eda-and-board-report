# plp-da-a4-student-eda-and-board-report
readme_text = """# plp-da-a4-student-eda-and-board-report

Week 4 Data Analytics repository pairing structured exploratory data analysis with executive visual storytelling and interactive dashboarding.

## Engagement Summaries

### Engagement 1 · County Education Office (`student_eda.ipynb`)
Explored `student_performance.csv` (`1,200` students, `seed 55`) across all five EDA stages (**Structure**, **Univariate**, **Bivariate**, **Multivariate**, and **Hypotheses**) to guide learner-support funding. Derived `average_score` and `performance_band` (`At Risk < 60`, `Meeting 60–74`, `Exceeding >= 75`), tested whether the Private-over-Public score gap persists across attendance bands and study-hour quartiles, fitted a linear trend line (`average_score` vs. `study_hours`), exported three figures to `figures/`, and wrote actionable findings, recommendations, and limitations.

### Engagement 2 · Duka Electronics Board (`board_report.ipynb` & `dashboard.md`)
Translated `duka_sales.csv` (`1,000` H1 2026 orders, `seed 2026`) into a storyboarded executive narrative (`Big Idea` and `SCR`), a decluttered before-and-after chart makeover (`figures/before.png` and `figures/after.png`), a single-page board visual report (`reports/duka_board_report.png`), and a public Looker Studio dashboard (`dashboard.md`).

## How to Run

1. Install required libraries:
   ```bash
   pip install -r requirements.txt
   Regenerate both raw datasets (student_performance.csv with seed 55 and duka_sales.csv with seed 2026):

Bash
python generate_data.py
Run student_eda.ipynb top-to-bottom (Restart & Run All) to generate the EDA outputs and charts in figures/.

Run board_report.ipynb top-to-bottom (Restart & Run All) to generate figures/before.png, figures/after.png, and reports/duka_board_report.png.

View the live interactive dashboard link and screenshots in dashboard.md.

Five Key EDA Insights
Study hours show the strongest behavioural link with performance: Weekly study_hours correlates strongly with average_score (r = 0.718, slope 1.3463 points per hour, R^2 = 0.5161), outpacing attendance_rate (r = 0.368).

Most learners meet or exceed standards, leaving a small At Risk group: Across 1,200 learners, 68.50% (822) are Exceeding (>= 75), 30.25% (363) are Meeting (60–74), and 1.25% (15) are At Risk (< 60).

Kisumu has the highest At Risk concentration: Kisumu leads At Risk share at 2.33% (4 of 172 students; county mean 77.44), ahead of Uasin Gishu (1.73%) and Machakos (1.72%).

The Private-over-Public score gap holds across every segment: Private learners average 83.99 versus 75.82 for Public learners (+8.17 points), and this advantage persists across every attendance band (+5.89 to +7.39 points) and every study-hour quartile (+5.52 to +7.14 points).

Gender differences are minor: Female students average 79.21 compared to 78.53 for Male students (+0.68 points).

Final One-Page Board Report
Board Summary
In the first half of 2026, Duka Electronics generated KES 71,792,500 across 1,000 customer orders. Growth was anchored by the Nairobi branch, which delivered KES 26,106,100 (36.4% of total revenue) across 376 orders, followed by Mombasa at KES 14,003,700. By product line, Laptop generated the highest revenue at KES 41,535,000, while Tablet led customer demand in unit volume with 691 units sold. In-store remained our largest sales channel at KES 40,969,200, ahead of Online and Phone order sales. Monthly revenue peaked in April 2026 at KES 13,518,300 before dipping 23.98% to KES 10,903,400 in June 2026. For the second half of 2026, leadership should prioritise stock availability for Laptop and Tablet lines, protect Nairobi and Mombasa store execution, and run targeted Online and Phone order promotions to smooth slower months.
"""

with open("README.md", "w", encoding="utf-8") as f:
f.write(readme_text.strip() + "\n")

summary_section = readme_text.split("## Board Summary\n\n")[1].strip()
print("Wrote README.md successfully.")
print("Board Summary word count:", len(summary_section.split()))


---

### Final Repository Verification Before Submitting

Run this quick check in Colab to confirm every required file in your `plp-da-a4-student-eda-and-board-report` repository exists and has non-zero size:

```python
import os

expected = [
    "README.md",
    "generate_data.py",
    "student_eda.ipynb",
    "board_report.ipynb",
    "figures/average_score_histogram.png",
    "figures/at_risk_share_by_county.png",
    "figures/average_score_by_school_type_boxplot.png",
    "figures/before.png",
    "figures/after.png",
    "reports/duka_board_report.png",
    "dashboard.md",
    "requirements.txt",
]

for item in expected:
    ok = os.path.exists(item) and os.path.getsize(item) > 0
    print(f"[{'OK' if ok else 'MISSING'}] {item}")
