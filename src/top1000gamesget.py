import pandas as pd

path = "../data/games/archive/games.csv"

header = pd.read_csv(path, nrows=0).columns.tolist()
i = header.index("DiscountDLC count")
cols = header[:i] + ["Discount", "DLC count"] + header[i + 1:]

games = pd.read_csv(
    path,
    skiprows=1,
    header=None,
    names=cols,
)

games["total_reviews"] = games["Positive"] + games["Negative"]
games["positive_ratio"] = games["Positive"] / games["total_reviews"]

print(games[games["Name"] == "Dota 2"][["Positive", "Negative", "positive_ratio"]])

top = (
    games.sort_values("total_reviews", ascending=False)
    .head(1000)
    .reset_index(drop=True)
)
top.to_json("../data/games/top1000games.json", orient="records", indent=2, force_ascii=False)
