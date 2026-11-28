import json

movies = json.load(open("../data/movies/filtered.json"))
[print(x["primaryTitle"]) for x in movies]
