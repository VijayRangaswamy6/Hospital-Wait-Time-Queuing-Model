# How long do hospital visits take?

**29,609 usable visits · 1–13 November 2019 · Python and queueing theory**

The median time between entry and the post-consultation timestamp was **26.07 minutes**. The mean was **37.86 minutes**. Longer visits pull the average up. This interval includes time spent in consultation, so the records alone cannot tell us how long patients waited before being seen.

[Explore the notebook](Queueing%20Model%20for%20Hospital%20Waiting%20Time.ipynb) · [Calculation code](queue_analysis.py) · [Formula checks](test_queue.py)

## Observed intervals

The script reads dates and three timestamps from the existing CSV, discards unparseable or out-of-order records and groups visits by entry hour. It retains 29,609 of 29,998 records. No patient identifiers enter the calculations.

| Interval or group | Mean minutes |
|---|---:|
| Entry to post-consultation, all visits | 37.86 |
| Entry between 09:00 and 09:59 | 51.71 |
| Entry between 10:00 and 10:59 | 45.54 |
| Post-consultation to completion, all visits | 5.96 |

## How sensitive is a hypothetical queue to capacity?

This example uses 100.70 arrivals per elapsed clock hour and 10.06 completions per hour per server, rounded for display. Erlang C gives the probability of delay. Dividing that probability by the spare hourly capacity and multiplying by 60 gives mean queue minutes.

| Parallel servers | Utilisation | Probability of delay | Mean queue minutes |
|---:|---:|---:|---:|
| 11 | 91.0% | 68.4% | 4.104 |
| 12 | 83.4% | 45.1% | 1.348 |
| 13 | 77.0% | 28.6% | 0.570 |
| 14 | 71.5% | 17.5% | 0.261 |
| 15 | 66.7% | 10.2% | 0.122 |
| 16 | 62.5% | 5.8% | 0.057 |

**Interpretation.** These figures illustrate a stationary M/M/c model. Arrival rates include overnight hours. The post-consultation interval serves as a proxy for service time. Neither assumption has been validated against operating schedules. The table cannot establish an actual reduction in waiting time or the number of staff required.

## Run locally

From the repository root with Python 3.10 or newer, run

```sh
python queue_analysis.py
python test_queue.py
```

Both scripts use the standard library. To view the distribution and hourly charts, install Jupyter and Matplotlib and run the notebook from the same directory.

## Revision note

This revision corrects the queue-length formula and replaces manually entered hourly values with calculations from the CSV. It withdraws the earlier five-minute staffing claim. Measuring queue time directly would require a consultation start timestamp.
