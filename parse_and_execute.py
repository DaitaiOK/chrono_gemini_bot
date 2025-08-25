import time
import pyautogui
import re

# 🔑 クロノ・トリガー専用キーマッピング
KEY_MAP = {
    "上": "w", "下": "s", "左": "a", "右": "d",
    "w": "w", "s": "s", "a": "a", "d": "d",
    "xキー": "x",  # 決定／話す
    "cキー": "c",  # キャンセル／歩く
    "vキー": "v",  # メニュー
    "bキー": "b",  # ウィンドウ切替
    "スペースキー": "space"  # 戦闘一時停止
}

# 🧠 Geminiが返しがちな表現の正規化辞書
NORMALIZATION_MAP = {
    "Enterキーを押してください": "xキーを押してください",
    "決定キーを押してください": "xキーを押してください",
    "決定してください": "xキーを押してください",
    "決定ボタンを押してください": "xキーを押してください",
    "キャンセルしてください": "cキーを押してください",
    "メニューを開いてください": "vキーを押してください",
    "戦闘を一時停止してください": "スペースキーを押してください",
    # 必要に応じて追加
}

def parse_and_execute(instruction: str):
    """
    Geminiからの指示文をパースして、複数の操作を順番に実行する
    """
    # 🧹 正規化処理
    for phrase, replacement in NORMALIZATION_MAP.items():
        instruction = instruction.replace(phrase, replacement)

    instruction = instruction.replace("、", ",")  # 全角読点をカンマに統一
    commands = [cmd.strip() for cmd in instruction.split(",") if cmd.strip()]

    for command in commands:
        print("→", command)

        # 📍 方向移動（例：「右に2秒進んで」）
        move_match = re.match(r"(上|下|左|右|w|a|s|d)に(\d+(?:\.\d+)?)秒進んで?", command)
        if move_match:
            direction = move_match.group(1)
            duration = float(move_match.group(2))
            key = KEY_MAP.get(direction)
            if key:
                pyautogui.keyDown(key)
                time.sleep(duration)
                pyautogui.keyUp(key)
            continue

        # 🅰️ 単発方向（例：「上に進んでください」）
        if command in ["上に進んでください", "下に進んでください", "左に進んでください", "右に進んでください"]:
            key = KEY_MAP.get(command[0])
            if key:
                pyautogui.press(key)
            continue

        # 🎮 特殊キー操作（x/c/v/b/space）
        for label, key in KEY_MAP.items():
            if f"{label}を押してください" in command or f"{label}を1回押してください" in command:
                pyautogui.press(key)
                break

        # ⚠️ 不明な指示
        else:
            print("⚠️ 未対応の指示:", command)
