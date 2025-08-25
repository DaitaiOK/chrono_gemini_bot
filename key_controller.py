import re
import time
import pyautogui

# 🧠 指示文を解析してキーボード操作を実行
def parse_and_execute(instruction: str):
    instructions = instruction.strip().split("\n")
    for line in instructions:
        line = line.strip()
        if not line:
            continue

        # 方向＋時間（例：右に1秒、左下方向に1.5秒）
        match = re.match(r"(右|左|上|下|右上|右下|左上|左下)(方向)?に?(\d+(\.\d+)?)秒", line)
        if match:
            direction = match.group(1)
            duration = float(match.group(3))

            keys = []
            if "右" in direction: keys.append("d")
            if "左" in direction: keys.append("a")
            if "上" in direction: keys.append("w")
            if "下" in direction: keys.append("s")

            print(f"🔽 {direction} に {duration} 秒間移動 ({'+'.join(keys)})")
            for key in keys:
                pyautogui.keyDown(key)
            time.sleep(duration)
            for key in keys:
                pyautogui.keyUp(key)
            continue

        # 単独キー＋時間（例：Xキーを0.5秒）
        match = re.match(r"([a-zA-Z0-9])キーを?(\d+(\.\d+)?)秒", line)
        if match:
            key = match.group(1).lower()
            duration = float(match.group(2))
            print(f"🔘 {key}キーを {duration} 秒押下")
            pyautogui.keyDown(key)
            time.sleep(duration)
            pyautogui.keyUp(key)
            continue

        # 単発キー（例：Zキーを押してください）
        match = re.match(r"([a-zA-Z0-9])キーを押してください", line)
        if match:
            key = match.group(1).lower()
            print(f"🔘 {key}キーを単押し")
            pyautogui.press(key)
            continue

        print(f"⚠️ 未対応の指示: {line}")
