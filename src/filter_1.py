import json
from functools import partial
from statistics import mean, stdev


def apply_n(f, n, x):
    return x if n == 0 else apply_n(f, n - 1, f(x))


def filter_zscore(items, keys, z=-1.0):
    if len(items) < 2:
        return items
    cutoffs = {k: mean(v := [it[k] for it in items]) + z * stdev(v) for k in keys}
    return [it for it in items if all(it[k] >= cutoffs[k] for k in keys)]


def filter_since(items, year_key, min_year):
    return [
        it for it in items if it.get(year_key) is not None and it[year_key] >= min_year
    ]


def pump_and_dump(src, keys, year_key, min_year, z=-1.0, passes=10):
    with open(src) as f:
        items = json.load(f)

    items = filter_since(items, year_key, min_year)
    items = apply_n(partial(filter_zscore, keys=keys, z=z), passes, items)
    return items


def write_json(dst, items):
    with open(dst, "w") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)


shows: list[dict] = json.load(open("../data/tvshows/top_1000_shows.json", "r"))
shows = list(filter(lambda show: show["startYear"] > 2005, shows))
shows = filter_zscore(shows, ("averageRating", "numVotes"), 0.2)
# print(len(shows))
[print(x["primaryTitle"]) for x in shows]
