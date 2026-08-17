
import time


class Calc:
    EPSILON = 1e-9
    PERFORMANCE_REPEATS = 30


    @staticmethod
    def calculate_mac(pattern, filter_):
        score = 0.0
        size = len(pattern)

        for row in range(size):
            for col in range(size):
                score += pattern[row][col] * filter_[row][col]

        return score


    @staticmethod
    def pre_process_flat(matrix):
        return [v for row in matrix for v in row]

    @staticmethod
    def calculate_mac_v2(pattern_flat, filter_flat):
        return sum(p * f for p, f in zip(pattern_flat, filter_flat))
    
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
    def measure_mac(func, pattern, filter_, repeats: int = PERFORMANCE_REPEATS):
        start = time.perf_counter()
        for _ in range(repeats):
            func(pattern, filter_)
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


        
