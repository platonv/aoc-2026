import sys

def print_help():
	print("Usage: python day03.py <input_file>")

if len(sys.argv) < 2:
    print_help()
    sys.exit(1)

def read_squares(file):
	# read squares from file, separated by empty lines
	squares = []
	current_square = []
	for line in file:
		line = line.strip()
		if not line:
			if current_square:
				squares.append(current_square)
				current_square = []
		else:
			current_square.append(line)
	if current_square:
		squares.append(current_square)
	return squares


def print_square(square):
	for line in square:
		print(line)
	print()

def count_squares(square):
	squares = 0
	for current_line_i, line in enumerate(square):
		j = current_line_i + 1
		for i in range(0, len(line)):
			if line[i] == '#':
				for j in range(i + 1, len(line)):
					if line[j] == '#':
						try:
							if square[current_line_i + (j - i)][i] == '#' and square[current_line_i + (j - i)][j] == '#':
								squares += 1
						except IndexError:
							pass

	return squares

def find_bottom_right(square, i, j):
	pairs = []
	for k in range(i, len(square)):
		for l in range(j+1, len(square[0])):
			if square[k][l] == '#':
				pairs.append((k, l))

	print("Pairs of bottom-right corners for", (i, j), ":", pairs)
	return pairs

def count_squares_rotated(square):
	squares = []
	for i, line in enumerate(square):
		for j in range(0, len(line)):
			if line[j] == '#':
				potential_pairs = find_bottom_right(square, i, j)
				for k, l in potential_pairs:
					try:
						# find if there are two #, parralel to the line connecting p1(i, j) and p2(k, l), to the bottom left, at distance p2 - p1
						distance = k - i + (l - j)
						p3 = (i + distance - (k - i), j - (k - i))
						p4 = (k + distance - (k - i), l - (k - i))
						print("Looking at potential square with corners:", (i, j), (k, l), p3, p4)
						if p3[0] < 0 or p3[1] < 0 or p4[0] < 0 or p4[1] < 0:
							continue
						if square[p3[0]][p3[1]] == '#' and square[p4[0]][p4[1]] == '#':
							print("Found square with corners:", (i, j), (k, l), p3, p4)
							squares.append(tuple(sorted(((i, j), (k, l), p3, p4))))
					except IndexError:
						pass

	return len(list(set(squares)))

if __name__ == "__main__":
	with open(sys.argv[1], 'r') as file:
		squares = read_squares(file)

		# for square in squares:
		# 	print_square(square)
		# 	print(f"Number of squares: {count_squares(square)}")

		for square in squares:
			print_square(square)
			print(f"Number of squares (rotated): {count_squares_rotated(square)}")
