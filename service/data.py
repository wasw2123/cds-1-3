
import json
from pathlib import Path


class Data:
    def __init__(self):
        self.FILE_PATH = Path(__file__).resolve().parent.parent / "data.json"
        self.ENCODING = "utf-8"

    def load_data(self):
        try:
            with open(self.FILE_PATH, "r", encoding=self.ENCODING) as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"파일 {self.FILE_PATH}을(를) 찾을 수 없습니다.")
            return None
        except json.JSONDecodeError as e:
            print(f"data.json 형식이 올바르지 않습니다: {e}")
            return None
        except OSError as e:
            print(f"data.json을 읽는 중 오류가 발생했습니다: {e}")
            return None

data_control = Data()
