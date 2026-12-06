#!/usr/bin/env python3

import urllib.request
import csv
import gzip
import random
 
IMDB_URL = "https://datasets.imdbws.com/title.basics.tsv.gz"
 
 
def fetch_movies(n):
    """Stream the IMDB title dataset and return the first N movies."""
    movies = []
    with urllib.request.urlopen(IMDB_URL) as response:
        with gzip.open(response, "rt", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter="\t")
            for row in reader:
                if row["titleType"] == "movie" and row["primaryTitle"] != "\\N":
                    movies.append(row["primaryTitle"])
                if len(movies) >= n:
                    break
 
    print(f" → {len(movies)} movie titles collected from {IMDB_URL}.")
    return movies
    
def generate_movie_titles(num_titles=100, num_duplicates=10):
  unique_titles = fetch_movies(num_titles - num_duplicates)

  # Select some unique titles to duplicate
  if num_titles - num_duplicates > 0:
    titles_to_duplicate = random.sample(unique_titles, min(num_duplicates, len(unique_titles)))
  else:
    titles_to_duplicate = []

  all_titles = unique_titles + titles_to_duplicate
  random.shuffle(all_titles)
  return all_titles

def make_movie_file(filename='movies.txt', Nmovies = 5000, Nduplicates = 100):
  
  movies = generate_movie_titles(num_titles=Nmovies, num_duplicates=Nduplicates)

  with open(filename, 'w') as f:
    for movie in movies:
      f.write(movie + '\n')

  print(f"Generated {len(movies)} movie titles (including {Nduplicates} duplicates) and saved to movies.txt")

if __name__ == "__main__":
    make_movie_file(Nmovies=5000)
