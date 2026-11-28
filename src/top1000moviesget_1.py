import json
import pandas as pd
from tqdm import tqdm

ratings = pd.read_csv("../data/title.ratings.tsv", sep="\t", na_values="\\N")

chunks = pd.read_csv(
    "../data/title.basics.tsv",
    sep="\t",
    na_values="\\N",
    chunksize=50_000,
    low_memory=False,
)

movies = pd.concat(
    chunk[chunk["titleType"] == "tvSeries"] for chunk in tqdm(chunks, total=240)
)

top = (
    movies.merge(ratings, on="tconst", how="inner")
    .sort_values("numVotes", ascending=False)
    .head(1000)
    .reset_index(drop=True)
)

top.to_json("../data/tvshows/top_1000_shows.json", orient="records", indent=2)
