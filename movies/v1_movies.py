# find movie duplicates, no lower case test

def read_movies(src):
	with open(src) as f:
		return f.read().splitlines()

def is_duplicate(needle, haystack):
	for movie in haystack:
		if needle == movie:
			return True
	return False

@profile
def find_duplicate_movies(src='movies.txt'):
	movies = read_movies(src)
	movies = [movie.lower() for movie in movies]
	duplicates = []

	while movies:
		movie = movies.pop()
		if is_duplicate(movie, movies):
			duplicates.append(movie)
	return duplicates

find_duplicate_movies();
