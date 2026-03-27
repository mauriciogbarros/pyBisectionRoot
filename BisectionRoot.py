def square_root_bisection(number, tolerance = 
1e-4, max_iterations = 100):
	if number < 0:
		raise ValueError("Square root of negative number is not defined in real numbers")

	if number in (0, 1):
		print(f"The square root of {number} is {number}")
		return number

	iteration = 0
	low = 0
	high = number if number > 1 else 1
	while True:
		iteration += 1
		if iteration > max_iterations:
			print(f"Failed to converge within {max_iterations} iterations")
			return None

		root = (low + high) / 2
		if (high - low) < tolerance:
			print(f"The square root of {number} is approximately {root}")
			return root

		if (root ** 2 - number) == 0:
			print(f"The square root of {number} is {root}")
			return root

		if ((low ** 2 - number) * (root ** 2 - number)) < 0:
			high = root
		else:
			low = root

try:
    print(square_root_bisection(-1))
except ValueError as e:
    print(e)
print(square_root_bisection(0))
print(square_root_bisection(1))
print(square_root_bisection(0.001, 1e-7, 50))
print(square_root_bisection(0.25, 1e-7, 50))