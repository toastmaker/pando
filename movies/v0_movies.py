def read_movies(src):
	with open(src) as f:
		return f.read().splitlines()

def is_duplicate(needle, haystack):
	for movie in haystack:
		if needle.lower() == movie.lower():
			return True
	return False

def find_duplicate_movies(src='movies.txt'):
	movies = read_movies(src)
	duplicates = []
	while movies:
		movie = movies.pop()
		if is_duplicate(movie, movies):
			duplicates.append(movie)
	return duplicates

d = find_duplicate_movies()
print(len(d))	