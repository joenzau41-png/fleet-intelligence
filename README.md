# Fleet Intelligence Analytics System

Finding waste in a 10-vehicle fleet using 90 days of **simulated** tracking data.

## Key findings
| Vehicle | Problem | Evidence |
|---|---|---|
| V03 | Idling | About 134 minutes a day, others about 34 |
| V05 | Speeding | Above 90 km/h on all 90 days |
| V07 | High fuel use | 7 km per litre, others 10 |

![Idle time](charts/idle.png)
![Speeding](charts/speeding.png)
![Fuel efficiency](charts/fuel.png)

See the [recommendations](recommendations.md).

## Machine learning
An Isolation Forest (unsupervised) flagged the most unusual 10% of vehicle-days,
using idle time, top speed and fuel efficiency.

| Vehicle | Unusual days |
|---|---|
| V07 | 52 |
| V03 | 23 |
| V05 | 15 |

It picked out the same three vehicles without being given their names, but
missed many of their problem days, since it was limited to 90 of 900 rows.

## Tools
Python, pandas, NumPy, SQL (SQLite), Matplotlib, Git

## How to run
```bash
python -m pip install -r requirements.txt
python scripts/make_data.py
python scripts/clean.py
python scripts/analyze.py
python scripts/run_sql.py
python scripts/charts.py
```

## Limitations
The data is simulated and the three problems were planted on purpose.
This project shows the method, not real fleet results.