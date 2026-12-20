# Canada Vigilance – Adverse Reaction Analytics

[Try the counting demo](https://wilfried-attessi.github.io/#vigilance) · [Python example](counts.py) · [Tests](test_counts.py)

**One report, two products, three reactions.** A join across both child tables creates six rows. Running `python counts.py` counts one report, two product entries and three reaction entries separately. Run `python -m unittest -v` for duplicate products, empty filters and invalid IDs. This standalone demonstration uses invented identifiers and Python's standard library. The team application and its separate test suite remain private.

Interactive Streamlit dashboard for exploring Health Canada's adverse drug reaction reports: how many reports come in, how serious they are, which drugs and which reactions are involved – with every number traceable to a clear denominator.

Built by a five-person team in two one-week Agile sprints. The source code is kept in the team's private repository; this page summarises the project and my part in it.

## At a glance
| | |
|---|---|
| Data | **151,004** reports · **856,399** drug records · **631,915** reaction records |
| Stack | Python 3.12 · pandas · Streamlit · Plotly · pytest · GitHub Actions |
| Quality | **257 automated tests**, run in CI on Ubuntu and Windows |
| Delivery | 2 sprints, 10/10 user stories and 36/36 story points accepted |

## The core data problem
One report can list several drugs and several reactions. Joining the three tables at once turns a report with 2 drugs and 3 reactions into 6 rows and silently inflates every count. The app keeps the three tables separate: a cohort is selected at report level, then each child table is restricted to those report IDs. Every summary shows both "unique reports" and "records", and states that the two are not additive.

## What the dashboard does
- KPIs and a zero-filled monthly trend for any date range and seriousness filter
- Seriousness breakdown (Serious / Not serious / Unknown)
- Drug products and involvement (suspect vs concomitant)
- Reactions and medical categories (organ classes)
- Seven CSV exports, each paired with a metadata file describing filters, denominators and rounding
- Clear limitations: spontaneous reports cannot establish incidence or causation

## My contribution
- **Data cleaning and transformation:** derived the analysis fields (receipt dates, ages, seriousness classes) while keeping the raw identifiers intact and recording invalid or missing values as diagnostics instead of dropping them.
- **Pipeline integration:** connected the loading, validation and cleaning modules to the Streamlit dashboard so the first working version could go from three raw files to a filtered view.
- **Drug involvement analysis:** built the product and involvement aggregation (one report counted once per product, every drug record counted), integrated the tables into the dashboard and verified the figures against independent counts.
- **Testing and verification:** tested the shared cohort filter and monthly chart, and verified drug reporting on the full dataset before release.
- **Workflow:** 5 merged pull requests from separate feature branches, each peer-reviewed by a teammate.

## What I took away
- Get the analytical unit right before building anything – most errors in this kind of data come from joins, not from charts.
- Reconcile one filtered example from the screen all the way to the exported CSV.
- Run the full test suite locally before pushing, and match review and CI to the exact commit being merged.
