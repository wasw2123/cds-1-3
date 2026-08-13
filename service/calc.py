
import time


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
    def decide_result(cls, a_score, b_score, label_a: str, label_b: str) -> str:
        difference = abs(a_score - b_score)
        if difference < cls.EPSILON:
            return "판정 불가(UNDECIDED)"
        if a_score > b_score:
            return label_a
        else:
            return label_b

    @staticmethod
    def measure_mac(pattern, filter_, repeats: int = 10):
        start = time.perf_counter()
        for _ in range(repeats):
            Calc.calculate_mac(pattern, filter_)
        end = time.perf_counter()

        elapsed_sec = end - start
        avg_sec = elapsed_sec / repeats
        avg_ms = avg_sec * 1000
        return avg_ms
        

        