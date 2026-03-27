# Bisection Method
- Implementation of the bisection method to find the root of a real number.
- Works by narrowing down an interval where the square root lies until it converges to a value within a specified tolerance.

## User Stories
1. You should define a function named `square_root_bisection` with three parameters:
   1. The number for which you want to find the square root.
   2. The tolerance being the acceptable error margin for the result. You should set a default tolerance value.
   3. The maximum number of iterations to perform. You should set a default number of iterations.
2. The `square_root_bisection` function should:
   1. Raise a `ValueError` with the message `Square root of negative number is not defined in real numbers` if the number passed to the function is negative.
   2. For numbers `0` and `1`, print the message: `The square root of [number] is [number]` and return the number itself as the square root.
   3. For any other positive number, print the approximate square root with the message: `The square root of [square_target] is approximately [root]` and return the computed root value.
   4. If no value meets the tolerance condition, print a failure message: `Failed to converge within [maximum] iterations` and return `None`.