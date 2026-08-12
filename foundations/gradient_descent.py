class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        """
        f(x) = x^2
        f'(x) = 2x
        f'(1) = 2
        """
        def f_prime(x):
            return 2 * x
        value = init
        for i in range(iterations):
            value = value - (learning_rate * f_prime(value))
        return round(value, 5)
