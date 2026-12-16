"""Measure visit intervals and compare illustrative Erlang C scenarios."""
import csv
from collections import defaultdict
from datetime import datetime
from math import ceil, factorial
from statistics import mean, median
from pathlib import Path


def intervals(path):
    columns = ['Entry Time', 'Post-Consultation Time', 'Completion Time']
    with open(path, encoding='utf-8-sig', newline='') as stream:
        for row in csv.DictReader(stream):
            try:
                entry, post, end = [
                    datetime.strptime(row['Date'] + ' ' + row[col].strip(),
                                      '%m/%d/%Y %I:%M:%S %p')
                    for col in columns
                ]
            except ValueError:
                continue
            if entry <= post <= end:
                yield entry, (post-entry).total_seconds()/60, (end-post).total_seconds()/60


def erlang_c(arrivals, service, servers):
    """Inputs are hourly rates. Return utilisation, probability of delay and mean queue minutes."""
    if arrivals < 0 or service <= 0 or not isinstance(servers, int) or servers < 1:
        raise ValueError('Invalid rates or server count')
    load = arrivals / service
    rho = load / servers
    if rho >= 1:
        raise ValueError('No stationary queue at this load')
    tail = load**servers / (factorial(servers) * (1-rho))
    delay = tail / (sum(load**k / factorial(k) for k in range(servers)) + tail)
    return rho, delay, 60 * delay / (servers * service - arrivals)


def scenarios(rate, service):
    print('Servers   Utilisation    P(delay)   Queue minutes')
    for count in range(int(rate/service) + 1, ceil(rate/(.7*service)) + 2):
        rho, delay, minutes = erlang_c(rate, service, count)
        print(f'{count:7} {rho:13.1%} {delay:11.1%} {minutes:15.3f}')


if __name__ == '__main__':
    entries, elapsed, final = zip(*intervals(Path(__file__).with_name('hospital_data.csv')))
    print(f'{len(entries):,} visits from {min(entries):%d %b} to {max(entries):%d %b %Y}')
    print(f'Entry to post-consultation: mean {mean(elapsed):.2f}, median {median(elapsed):.2f} min')
    print(f'Post-consultation to completion: mean {mean(final):.2f} min')
    by_hour = defaultdict(list)
    for entry, minutes in zip(entries, elapsed):
        by_hour[entry.hour].append(minutes)
    for hour, values in sorted(by_hour.items()):
        print(f'{hour:02}:00   {len(values):5} visits   mean {mean(values):.2f} min')
    # Elapsed clock hours include overnight periods. These rates are proxies only.
    rate = len(entries) * 3600 / (max(entries)-min(entries)).total_seconds()
    scenarios(rate, 60 / mean(final))
