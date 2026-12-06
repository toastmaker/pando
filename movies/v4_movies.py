# find movie duplicates, no call, sorted

def read_movies(src):
	with open(src) as f:
		return f.read().splitlines()

@profile
def find_duplicate_movies(src='movies.txt'):
	movies = read_movies(src)
	movies = [movie.lower() for movie in movies]
	duplicates = []
	movie_dict = {}
	for movie in movies:
		if movie_dict.get(movie, 0):
			duplicates.append(movie)
		movie_dict[movie] = 1
	return duplicates

find_duplicate_movies();

from collections import Counter

@profile
def find_duplicate_movies_counter(src='movies.txt'):
	movies = read_movies(src)
	counts = Counter(m.lower() for m in movies)
	return [m for m, c in counts.items() if c > 1]

find_duplicate_movies_counter();

@profile
def find_duplicate_movies_set(src='movies.txt'):
	movies = read_movies(src)
	seen = set()
	duplicates = []
	for movie in movies:
		m = movie.lower()
		if m in seen:
			duplicates.append(m)
		else:
			seen.add(m)
	return duplicates

find_duplicate_movies_set();

