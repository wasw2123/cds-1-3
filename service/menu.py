from service.mode import Mode
from service.input import get_user_input

class Menu:
    def __init__(self):
        self.menu = {
            1: ("모드1: 입력 처리(3x3)", Mode.mode1),
            2: ("모드2: JSON 로드 및 스키마 검증", Mode.mode2),
            3: ("gen_pattern", Mode.mode3),
            0: ("종료", None)
        }

    def display_menu(self):
        print("모드를 선택해주세요.\n")

        for key, (description, _) in self.menu.items():
            print(f"{key}. {description}")

        try:
            choice = int(get_user_input("\n모드 선택(숫자): "))
        except ValueError:
            print("유효하지 않은 입력입니다. 숫자를 입력해주세요.\n")
            return

        if choice == 0:
            print("종료합니다.\n")
            return False

        if choice not in self.menu:
            print("잘못된 선택입니다. 다시 시도해주세요.\n")
            return
        
        if choice in self.menu:
            _, action = self.menu[choice]
            action()

menu = Menu()