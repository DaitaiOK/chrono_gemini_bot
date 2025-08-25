import time
import os
import json
import pyautogui

from voice_input import recognize_voice_command
from gemini_controller import get_next_action_from_voice
from key_controller import parse_and_execute
from ocr_reader import read_text_from_image

# 📁 ベースパス
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 📄 設定ファイルの読み込み
with open(os.path.join(BASE_DIR, "config", "settings.json"), "r", encoding="utf-8") as f:
    settings = json.load(f)

# 📸 スクリーンショット保存先
SCREENSHOT_PATH = settings["screenshot_path"]

# 🔁 メインループ
def main_loop():
    while True:
        print("🎙 マイク入力を待機中...")
        user_text = recognize_voice_command()
        if not user_text:
            print("⚠️ 音声認識に失敗しました。再試行します\n")
            continue

        print("📸 スクリーンショットを取得中...")
        pyautogui.screenshot(SCREENSHOT_PATH)

        print("🔍 OCR処理中...")
        ocr_text = read_text_from_image(SCREENSHOT_PATH)

        print("🧠 Geminiに送信中...")
        gemini_response = get_next_action_from_voice(
            image_path=SCREENSHOT_PATH,
            ocr_text=ocr_text,
            voice_command=user_text
        )

        print("🎮 指示内容:", gemini_response)

        parse_and_execute(gemini_response)

        print("⏳ 次の入力を待機します\n")
        time.sleep(1)


if __name__ == "__main__":
    main_loop()
