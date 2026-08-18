from service.calc import Calc
from service.input import get_user_input, input_matrix
from service.data import data_control
from service.worker import (
    generate_cross,
    generate_x,
    get_matrix_validation_error,
    get_pattern_data,
    normalize_filters,
    normalize_label,
    print_mac_result,
    print_performance_table,
    print_result_summary,
    record_failure,
)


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
        scores = {
            "A": a_score,
            "B": b_score,
        }
        result = Calc.decide_result(scores)
        avg_time = Calc.measure_mac(Calc.calculate_mac, pattern, filter_a)
        pattern_flat = Calc.pre_process_flat(pattern)
        filter_flat = Calc.pre_process_flat(filter_a)
        avg_time_v2 = Calc.measure_mac(Calc.calculate_mac_v2, pattern_flat, filter_flat)

        performance_results = {
            (len(pattern), "v1"): avg_time,
            (len(pattern), "v2"): avg_time_v2,
        }

        print_mac_result(
            scores,
            result,
        )
        print_performance_table(performance_results, Calc.PERFORMANCE_REPEATS)

    @staticmethod
    def mode2():
        pass_count = 0
        failed_cases = {}
        sample_3x3 = [
            [0, 1, 0],
            [1, 1, 1],
            [0, 1, 0],
        ]
        sample_3x3_flat = Calc.pre_process_flat(sample_3x3)
        performance_results = {
            (3, "v1"): Calc.measure_mac(
                Calc.calculate_mac,
                sample_3x3,
                sample_3x3,
            ),
            (3, "v2"): Calc.measure_mac(
                Calc.calculate_mac_v2,
                sample_3x3_flat,
                sample_3x3_flat,
            ),
        }

        data = data_control.load_data()
        if not data:
            print("데이터를 불러오지 못했습니다.")
            return

        if not isinstance(data, dict):
            print("data.json 스키마 오류: 최상위 데이터는 객체여야 합니다.")
            return

        if "filters" not in data or "patterns" not in data:
            print("data.json 스키마 오류: filters와 patterns가 필요합니다.")
            return

        filters = data.get("filters", {})
        patterns = data.get("patterns", {})

        if not isinstance(filters, dict) or not isinstance(patterns, dict):
            print("data.json 스키마 오류: filters와 patterns는 객체여야 합니다.")
            return

        test_count = len(patterns)

        for k, v in patterns.items():
            try:
                pattern_size, pattern, expected = get_pattern_data(k, v)
            except ValueError as error:
                record_failure(failed_cases, k, f"패턴 데이터 오류: {error}")
                continue

            matrix_error = get_matrix_validation_error(pattern, pattern_size)
            if matrix_error:
                record_failure(failed_cases, k, f"패턴 행렬 오류: {matrix_error}")
                continue

            filter_ = filters.get(f"size_{pattern_size}")
            if filter_ is None:
                record_failure(
                    failed_cases,
                    k,
                    f"필터 없음: size_{pattern_size}",
                )
                continue

            try:
                normalized_filters = normalize_filters(filter_)
                normalized_expected = normalize_label(expected)
            except ValueError as error:
                record_failure(failed_cases, k, f"라벨/필터 오류: {error}")
                continue

            filter_error = None
            for label, filter_matrix in normalized_filters.items():
                matrix_error = get_matrix_validation_error(filter_matrix, pattern_size)
                if matrix_error:
                    filter_error = f"{label} 필터 행렬 오류: {matrix_error}"
                    break

            if filter_error:
                record_failure(failed_cases, k, filter_error)
                continue

            scores = {
                label: Calc.calculate_mac(pattern, filter_matrix)
                for label, filter_matrix in normalized_filters.items()
            }

            if (pattern_size, "v1") not in performance_results:
                benchmark_filter = next(iter(normalized_filters.values()))
                pattern_flat = Calc.pre_process_flat(pattern)
                benchmark_filter_flat = Calc.pre_process_flat(benchmark_filter)

                performance_results[(pattern_size, "v1")] = Calc.measure_mac(
                    Calc.calculate_mac,
                    pattern,
                    benchmark_filter,
                )
                performance_results[(pattern_size, "v2")] = Calc.measure_mac(
                    Calc.calculate_mac_v2,
                    pattern_flat,
                    benchmark_filter_flat,
                )

            try:
                result = Calc.decide_result(scores)
            except ValueError as error:
                record_failure(failed_cases, k, f"판정 오류: {error}")
                continue

            judgment = Calc.judge_result(result, normalized_expected)

            if judgment == "PASS":
                pass_count += 1
            else:
                if result == "UNDECIDED":
                    reason = "동점(UNDECIDED) 처리 규칙에 따라 FAIL"
                else:
                    reason = (
                        f"판정 불일치: result={result}, "
                        f"expected={normalized_expected}"
                    )
                failed_cases[k] = reason
            print(f"--- {k} ---")
            print_mac_result(
                scores,
                result,
                normalized_expected,
                judgment,
            )

        print_result_summary(test_count, pass_count, failed_cases)
        print_performance_table(performance_results, Calc.PERFORMANCE_REPEATS)

    def mode3():
        raw = get_user_input("패턴의 크기를 정수로 입력해주세요")
        try:
            pattern_num = int(raw)
        except ValueError:
            print("정수를 입력해주세요")

        filter_a = generate_cross(pattern_num)
        print("+ 필터 입력 완료")
        
        filter_b = generate_x(pattern_num)
        print("x 필터 입력 완료")
        
        pattern = input_matrix("패턴", pattern_num)
        print("패턴 입력 완료")

        a_score = Calc.calculate_mac(pattern, filter_a)
        b_score = Calc.calculate_mac(pattern, filter_b)
        scores = {
            "+": a_score,
            "x": b_score,
        }
        result = Calc.decide_result(scores)
        avg_time = Calc.measure_mac(Calc.calculate_mac, pattern, filter_a)
        pattern_flat = Calc.pre_process_flat(pattern)
        filter_flat = Calc.pre_process_flat(filter_a)
        avg_time_v2 = Calc.measure_mac(Calc.calculate_mac_v2, pattern_flat, filter_flat)

        performance_results = {
            (len(pattern), "v1"): avg_time,
            (len(pattern), "v2"): avg_time_v2,
        }

        print_mac_result(
            scores,
            result,
        )
        print_performance_table(performance_results, Calc.PERFORMANCE_REPEATS)
        
