import sys

WAYPOINTS = 'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv'

def print_help():
	print("Usage: python day02.py <input_file> <pattern>")

if len(sys.argv) < 2:
    print_help()
    sys.exit(1)

def find_next(current_pos, target_char):
	while WAYPOINTS[current_pos % len(WAYPOINTS)] != target_char:
		current_pos += 1
	return current_pos

def travel(program, rearrange=False):
	current_pos = 0


	if rearrange:
		while program:
			best_color = max(program, key=lambda c: find_next(current_pos + 1, c))
			current_pos = find_next(current_pos + 1, best_color)
			program = program.replace(best_color, '', 1)
	else:
		for char in program:
			current_pos = find_next(current_pos + 1, char)

	return current_pos


if __name__ == "__main__":
	with open(sys.argv[1], 'r') as file:
		programs = [line.strip() for line in file if line.strip()]
		for program in programs:
			result = travel(program, True)
			print(f"Result for '{program}':")
			print(result)
