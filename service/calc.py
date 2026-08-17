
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
    def decide_result(cls, scores: dict[str, float]) -> str:
        if len(scores) < 2:
            raise ValueError("판정하려면 필터 점수가 2개 이상 필요합니다.")

        highest_score = max(scores.values())
        highest_labels = [
            label
            for label, score in scores.items()
            if abs(highest_score - score) < cls.EPSILON
        ]

        if len(highest_labels) > 1:
            return "UNDECIDED"

        return highest_labels[0]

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

    @staticmethod
    def judge_result(result, expected):
        if result == expected:
            return "PASS"
        return "FAIL"


        
