

def input_matrix(name: str) -> list[list[float]]:
    matrix = []
    print(f"{name}의 3x3 행렬을 입력하세요")
    for i in range(3):
        while True:
            user_input = input(f"{i + 1}번째 행(공백으로 구분): ").split()
            if len(user_input) != 3:
                print("각 행은 3개의 숫자로 이루어져야 합니다. 다시 입력해주세요.")
                continue
            try:
                row = [float(num) for num in user_input]
            except ValueError:
                print("유효하지 않은 입력입니다. 숫자만 입력해주세요.")
                continue

            matrix.append(row)
            break
        
    return matrix


def get_user_input(prompt: str = "입력: ") -> str:
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        else:
            print("입력이 비어 있습니다. 다시 입력해주세요.")