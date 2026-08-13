from service.calc import Calc
from service.input import input_matrix


class Mode:

    @staticmethod
    def mode1():

        filter_a = input_matrix("필터 A")
        print("A 필터 입력 완료")
        
        filter_b = input_matrix("필터 B")
        print("B 필터 입력 완료")
        
        pattern = input_matrix("패턴")
        print("패턴 입력 완료")

        a_score = Calc.calculate_mac(pattern, filter_a)
        b_score = Calc.calculate_mac(pattern, filter_b)
        result = Calc.decide_result(a_score, b_score, "필터 A", "필터 B")
        avg_time = Calc.measure_mac(pattern, filter_a)

        print(f"필터 A 점수: {a_score:.4f}")
        print(f"필터 B 점수: {b_score:.4f}")
        print(f"결과: {result}")
        print("------------------------------")
        print(f"10회 평균 연산 시간: {avg_time:.4f} ms")
        print(f"연산 횟수: {len(pattern)**2}")
        print("")

    @staticmethod
    def mode2():
        print("아직 개발 중입니다")
