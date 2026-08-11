# Mini NPU Simulator 작업 지침

이 저장소에서 작업하는 에이전트는 구현이나 리뷰를 시작하기 전에 다음 문서를 순서대로 읽는다.

1. [`docs/MISSION_SPEC.md`](docs/MISSION_SPEC.md): 제출물, 필수 기능, 판정 규칙의 기준 문서
2. [`docs/STUDY_GUIDE.md`](docs/STUDY_GUIDE.md): 학습자가 이해하고 설명해야 할 핵심 개념
3. [`docs/IMPLEMENTATION_CHECKLIST.md`](docs/IMPLEMENTATION_CHECKLIST.md): 권장 구현 순서와 완료 조건

## 작업 원칙

- 대상 환경은 Python 3.8 이상이며 외부 라이브러리를 추가하지 않는다.
- MAC 연산은 NumPy 같은 벡터화 도구 없이 중첩 반복문으로 구현한다.
- 표준 라벨은 `Cross`와 `X`만 사용하고 외부 라벨은 경계에서 정규화한다.
- 점수 차이가 `1e-9`보다 작으면 `UNDECIDED`로 판정한다.
- 잘못된 사용자 입력은 재입력을 유도하고, 잘못된 JSON 케이스는 해당 케이스만 `FAIL` 처리한다.
- 변경 후에는 정상 입력, 동점, 잘못된 입력, JSON 스키마/크기 오류를 검증한다.
- 완료를 보고하기 전에 `docs/IMPLEMENTATION_CHECKLIST.md`의 완료 조건과 실제 실행 결과를 대조한다.
- `README.md`의 결과 리포트에는 실패 원인 분석과 `O(N²)` 시간 복잡도 설명을 최소 10줄 이상 남긴다.

## 현재 범위

현재 문서들은 미션을 학습하고 구현하기 위한 기준을 제공한다. 실제 구현 상태와 다음 할 일은 [`README.md`](README.md)와 체크리스트에서 확인한다.
