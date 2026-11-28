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


games: list[dict] = json.load(open("../data/games/top1000games.json", "r"))
non_free_games = list(filter(lambda game: game["Price"] != 0, games))
non_free_recent_games = [
    g
    for g in non_free_games
    if g["Release date"] and int(g["Release date"][-4:]) >= 2015
]
filtered_games = apply_n(
    lambda games: filter_zscore(games, ("positive_ratio",), -0.91),
    8,
    non_free_recent_games,
)
# print(len(filtered_games))
[print(x["Name"]) for x in filtered_games]
