

cross_pattern = [
    [0, 1, 0],
    [1, 1, 1],
    [0, 1, 0],
]

cross_filter = [
    [0, 1, 0],
    [1, 1, 1],
    [0, 1, 0],
]

x_filter = [
    [1, 0, 1],
    [0, 1, 0],
    [1, 0, 1],
]

class Calc:
    EPSILON = 1e-9

    @staticmethod
    def calculate_mac(pattern, filter_):
        score = 0.0
        size = len(pattern)

        for row in range(size):
            for col in range(size):
                score += pattern[row][col] * filter_[row][col]

        return score
    @classmethod
    def decide_result(cls, cross_score, x_score):
        difference = abs(cross_score - x_score)
        if difference < cls.EPSILON:
            return "UNDECIDED"
        if cross_score > x_score:
            return "Cross"
        else:
            return "X"


cross_score = Calc.calculate_mac(cross_pattern, cross_filter)
x_score = Calc.calculate_mac(cross_pattern, x_filter)
result = Calc.decide_result(cross_score, x_score)

print(f"Cross filter score: {cross_score}")
print(f"X filter score: {x_score}")
print(f"Result: {result}")