# find movie duplicates, no call, sorted

def read_movies(src):
	with open(src) as f:
		return f.read().splitlines()

@profile
def find_duplicate_movies(src='movies.txt'):
	movies = read_movies(src)
	movies = [movie.lower() for movie in movies]
	movies.sort()

	duplicates = [movie1 for movie1, movie2 in zip(movies[:-1], movies[1:]) if movie1 == movie2]
	return duplicates

find_duplicate_movies();
