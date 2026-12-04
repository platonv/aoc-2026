import sys

def print_help():
	print("Usage: python day04.py <input_file>")

if len(sys.argv) < 2:
    print_help()
    sys.exit(1)

def find_pattern(str):
	if all(str[i] == '?' for i in range(len(str))):
		return '?'

	n = len(str)
	for p in range(1, n):
		if all(str[i] == str[i - p] for i in range(p, n)):
			return str[:p]
	return str

def generate_combinations(str):
	characters = set(str) - {'?'}
	result = []

	if all(str[i] == '?' for i in range(len(str))):
		return '?'

	def backtrack(index, current):
		if index == len(str):
			result.append(current)
			return
		if str[index] == '?':
			for char in characters:
				backtrack(index + 1, current + char)
		else:
			backtrack(index + 1, current + str[index])

	backtrack(0, "")

	return result

if __name__ == "__main__":
	with open(sys.argv[1], 'r') as file:
		lines = [line.strip() for line in file if line.strip()]
		lines = [line for line in lines if line != ""]

		result = 0
		for line in lines:
			print(f"Processing line: {line}")
			combinations = generate_combinations(line)
			patterns = []
			for c in combinations:
				patterns.append(find_pattern(c))
			print(patterns)

			try:
				shortest_pattern = min(patterns, key=len)

				print(f"Result for line: {line}, shortest pattern: {shortest_pattern}")
				print(len(shortest_pattern))
				result += len(shortest_pattern)
			except Exception as e:
				print(f"Error finding shortest pattern: {e}")

		print(f"Total result: {result}")
