# chrono_gemini_bot/gemini_controller.py

import os
from dotenv import load_dotenv
import google.generativeai as genai
from PIL import Image

# 📁 ベースパス
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 🔑 .env から API キー読み込み
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY is not set. Create a .env file at project root and set GEMINI_API_KEY."
    )

# 🔧 Gemini モデル初期化
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")

# 🤖 Geminiに指示を送って返答を得る（音声命令 + OCR + 画像付き）
def get_next_action_from_voice(image_path: str, ocr_text: str, voice_command: str) -> str:
    """
    Args:
        image_path: スクリーンショット画像のパス
        ocr_text:   画面から抽出したテキスト（OCR結果）
        voice_command: プレイヤーの音声指示（STT後のテキスト）
    Returns:
        1〜2文の操作指示テキスト
    """
    prompt = f"""
あなたはレトロRPG『クロノ・トリガー』をAIとして操作するアシスタントです。

以下の情報を元に、次に実行すべき【キーボード操作】を1～2個だけ簡潔に指示してください。

【使用可能なキー操作（必ずこの中から選んでください）】
- 上に進む：wキー
- 下に進む：sキー
- 左に進む：aキー
- 右に進む：dキー
- 決定・話す：xキー
- キャンセル・歩く：cキー
- メニューを開く：vキー
- ウィンドウ切替：bキー
- 戦闘を一時停止：スペースキー

【重要なルール】
- 「Enterキー」「決定キー」「ボタン」など曖昧な言葉は禁止。必ず具体的なキー名で返答してください。
- 上下左右（w/a/s/d）の移動指示を出す場合は、**必ず「wキーを1秒押してください」「右に1.5秒進んでください」など、押す時間を含めた形式**で返答してください。単押しでは移動できません。
- x/c/v/b/space などの操作キーは、「xキーを押してください」のように単押しで返答してください。
- 出力は1文または2文以内にしてください。余計な説明は不要です。

【プレイヤーの音声指示】:
{voice_command}

【画面内テキスト（OCRより）】:
{ocr_text}

以上を参考にして、操作指示だけを返してください。
"""

    img = Image.open(image_path)
    response = model.generate_content(
        [prompt, img],
        generation_config={"temperature": 0.4}
    )
    return (response.text or "").strip()
