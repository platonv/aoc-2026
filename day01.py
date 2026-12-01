import sys

MOST_COMMON_N = 3

def print_help():
	print("Usage: python day01.py <input_file> [most_often](most_often|least_often)")

if len(sys.argv) != 3:
    print_help()
    sys.exit(1)

def solve(input, most_often=True):
	app = {}

	for number in input:
		app[number] = app.get(number, 0) + 1

	app = dict(sorted(app.items(), key=lambda item: item[1], reverse=most_often)[:MOST_COMMON_N])

	res = 1
	for key in app.keys():
		res *= key

	return res

if __name__ == "__main__":
	with open(sys.argv[1], 'r') as file:
		input_lines = [int(line.strip()) for line in file]

		most_often = sys.argv[2].lower() == 'most_often'

		solved = solve(input_lines, most_often)

		print(f"Result ({'most_often' if most_often else 'least_often'}):")
		print(solved)
