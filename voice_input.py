import speech_recognition as sr

def recognize_voice_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙 マイク入力中（発話してください）...")
        try:
            audio = recognizer.listen(source, timeout=5)
            print("🧠 音声認識中...")
            text = recognizer.recognize_google(audio, language="ja-JP")
            print("📝 認識結果:", text)
            return text
        except sr.WaitTimeoutError:
            print("⚠️ 音声入力が検出されませんでした")
        except sr.UnknownValueError:
            print("❌ 音声が認識できませんでした")
        except sr.RequestError as e:
            print(f"🔌 Google APIエラー: {e}")
    return ""

# 単体テスト用
if __name__ == "__main__":
    recognize_voice_command()
