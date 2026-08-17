

def get_pattern_data(k, v):
    if not isinstance(k, str):
        raise ValueError("패턴 키가 문자열이 아닙니다")

    key_parts = k.split("_")
    if (
        len(key_parts) != 3
        or key_parts[0] != "size"
        or not key_parts[1].isdigit()
        or not key_parts[2].isdigit()
    ):
        raise ValueError("패턴 키는 size_{N}_{idx} 형식이어야 합니다")

    if not isinstance(v, dict):
        raise ValueError("패턴 데이터가 객체 형식이 아닙니다")

    missing_fields = [field for field in ("input", "expected") if field not in v]
    if missing_fields:
        fields = ", ".join(missing_fields)
        raise ValueError(f"필수 필드가 없습니다: {fields}")

    size = int(key_parts[1])
    pattern = v["input"]
    expected = v["expected"]

    if pattern == []:
        raise ValueError("input 배열이 비어 있습니다")
    if expected == "":
        raise ValueError("expected 값이 비어 있습니다")

    return size, pattern, expected


def get_matrix_validation_error(matrix, size):
    if not isinstance(matrix, list):
        return "2차원 배열 형식이 아닙니다"

    if len(matrix) != size:
        return f"행 개수가 {size}개가 아닙니다"

    for row_index, row in enumerate(matrix, start=1):
        if not isinstance(row, list):
            return f"{row_index}번째 행이 배열 형식이 아닙니다"

        if len(row) != size:
            return f"{row_index}번째 행의 열 개수가 {size}개가 아닙니다"

        for column_index, value in enumerate(row, start=1):
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                return f"{row_index}행 {column_index}열의 값이 숫자가 아닙니다"

    return None

def normalize_label(label: str) -> str:
    if not isinstance(label, str):
        raise ValueError(f"라벨이 문자열이 아닙니다: {label!r}")

    cleaned_label = label.strip()

    if cleaned_label == "+" or cleaned_label.lower() == "cross":
        return "Cross"

    if len(cleaned_label) == 1 and cleaned_label.isalpha():
        return cleaned_label.upper()

    raise ValueError(f"알 수 없는 라벨입니다 : {label}")


def normalize_filters(filters):
    if not isinstance(filters, dict) or not filters:
        raise ValueError("필터 데이터가 비어 있거나 객체 형식이 아닙니다")

    normalized_filters = {}

    for original_label, matrix in filters.items():
        normalized_label = normalize_label(original_label)

        if normalized_label in normalized_filters:
            raise ValueError(f"중복된 표준 라벨입니다 : {normalized_label}")

        normalized_filters[normalized_label] = matrix

    return normalized_filters


def record_failure(failed_cases, case_id, reason):
    failed_cases[case_id] = reason
    print(f"--- {case_id} ---")
    print(f"판정: FAIL ({reason})")
    print()


def print_result_summary(total_count, pass_count, failed_cases):
    print("# 결과 요약")
    print(f"총 테스트: {total_count}개")
    print(f"통과: {pass_count}개")
    print(f"실패: {len(failed_cases)}개")

    if failed_cases:
        print("\n실패 케이스:")
        for case_id, reason in failed_cases.items():
            print(f"- {case_id}: {reason}")

    print()


def print_mac_result(
    scores,
    result,
    expected=None,
    judgment=None,
):
    for label, score in scores.items():
        print(f"{label} 점수: {score:.12f}")

    if expected is None:
        display_result = "판정 불가(UNDECIDED)" if result == "UNDECIDED" else result
        print(f"판정: {display_result}")
    else:
        print(f"판정: {result} | expected: {expected} | {judgment}")

    print("------------------------------\n")


def print_performance_table(performance_results):
    print("# 성능 분석 (평균/10회)")
    print()
    print(f"{'크기':<10}{'평균 시간(ms)':>16}{'연산 횟수':>14}")
    print("-" * 40)

    for size in sorted(performance_results):
        size_label = f"{size}×{size}"
        average_ms = performance_results[size]
        operation_count = size ** 2
        print(f"{size_label:<10}{average_ms:>16.10f}{operation_count:>14}")

    print()
