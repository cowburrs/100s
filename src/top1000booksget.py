import pandas as pd

books = pd.read_csv("../data/books/books.csv")

top_1000 = (
    books.sort_values("work_ratings_count", ascending=False)
    .head(1000)
    .reset_index(drop=True)
)

top_1000.to_json(
    "../data/books/top1000books.json",
    orient="records",
    indent=2,
    force_ascii=False,
)
print(top_1000[["title", "work_ratings_count"]].head())
