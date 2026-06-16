import pandas as pd
import requests
import time

API_KEY = "YOUR_API_KEY"

movies = pd.read_csv("movies.csv")

posters = []

for movie in movies["Movie"]:

    url = f"http://www.omdbapi.com/?t={movie}&apikey={API_KEY}"

    try:
        response = requests.get(url).json()

        poster = response.get("Poster", "")

        if poster == "N/A":
            poster = ""

        posters.append(poster)

        print(f"✔ Poster found for {movie}")

    except Exception as e:

        print(f"✖ Error for {movie}: {e}")
        posters.append("")

    time.sleep(0.2)

movies["Poster"] = posters

movies.to_csv("movies_with_posters.csv", index=False)

print("\n✅ Done!")
print("Created: movies_with_posters.csv")