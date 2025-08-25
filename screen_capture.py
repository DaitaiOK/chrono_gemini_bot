import pyautogui
import json
import os

# 設定ファイルの読み込み
with open("config/settings.json", "r", encoding="utf-8") as f:
    config = json.load(f)

region = config.get("screenshot_region", [0, 0, 1280, 720])

def capture_screen(save_path: str):
    """
    指定領域のスクリーンショットを取得して保存する
    """
    try:
        screenshot = pyautogui.screenshot(region=region)
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        screenshot.save(save_path)
        print(f"📸 スクリーンショットを保存しました: {save_path}")
    except Exception as e:
        print(f"❌ スクリーンショット保存失敗: {e}")
