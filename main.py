
from service.menu import menu


def run():
    try:
        while True:
            status = menu.display_menu()
            if status is False:
                break

    except KeyboardInterrupt:
        print("\n프로그램이 종료되었습니다.")



if __name__ == "__main__":
    run()
