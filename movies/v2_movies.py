# find movie duplicates, no call

def read_movies(src):
	with open(src) as f:
		return f.read().splitlines()

@profile
def find_duplicate_movies(src='movies.txt'):
	movies = read_movies(src)
	movies = [movie.lower() for movie in movies]
	duplicates = []

	while movies:
		movie = movies.pop()
		if movie in movies:
			duplicates.append(movie)
	return duplicates

find_duplicate_movies();
