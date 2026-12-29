# Academic performance dashboard

**Python · 5 of 5**  ·  [All five projects](https://github.com/Kabir0796/Python-mini-project)  ·  [Source code](analytics_dashboard.py)  ·  [Tests](test_cli.py)  ·  [Previous](https://github.com/Kabir0796/python-project-4)

Explore how missing scores affect a class summary. This Python command-line app cleans a sample CSV, calculates grades and exports three sets of charts.

![Sample dashboard with subject averages, grade distribution, marks histogram and semester box plots](docs/overview.png)

## Run locally

Use Python 3 in a virtual environment. From the repository root, run the following commands. The original ZIP can stay closed.

```sh
python -m pip install -r requirements.txt
python analytics_dashboard.py
```

## Try it

The first run creates eight sample rows if `student_dataset.csv` is missing. The dashboard uses its own dataset, so you can run it independently of the earlier projects.

| Menu | Result |
| --- | --- |
| **1** | Print the summary and save `dashboard_summary.txt` |
| **2** | Export `dashboard_overview.png`, `performance_charts.png` and `semester_trend.png` |
| **3** | Inspect the cleaned rows and support flags |
| **4** | Read the CSV again and regenerate `cleaned_dataset.csv` |
| **5** | Exit |

## Reading the sample

One mathematics score is missing. The other score for that subject is 84, so the program fills the gap with **84**. If an entire subject lacks marks, it falls back to the overall mean. Missing attendance uses the overall attendance mean.

The cleaned sample has a median mark of **84** and average attendance of **84.71%**. Two rows meet the support rule of marks below 60 or attendance below 75%. One of those rows has a passing mark of 64 but only 72% attendance. These thresholds illustrate a rule on sample data.

To try a custom dataset, use fictional records with the columns `roll_no,name,department,semester,subject,marks,attendance`. Include at least one valid mark and one valid attendance value.

## Run the tests

```sh
python -m unittest -v
```

The tests run the menu in a temporary folder with fictional inputs. Tested with Python 3.12.
