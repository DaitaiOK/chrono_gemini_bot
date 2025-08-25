# Chrono Trigger AI Autoplayer (WIP)

An experimental system where an AI agent plays *Chrono Trigger* by combining speech recognition, OCR, and an LLM (Gemini API).
This is a **work-in-progress** project and not fully autonomous yet.

---

## ✨ Features

* 🎤 Voice input with Whisper (speech → text)
* 🧠 AI planning with Gemini (text + OCR + screenshot)
* ⌨️ Key mapping to simulate player controls
* 🖼️ OCR + screenshot capture for game state
* ⚠️ Currently partial functionality (fails on complex states)

---

## 📂 Project Structure

```
chrono_gemini_bot/
├─ main.py               # Entry point
├─ gemini_controller.py  # LLM integration
├─ key_controller.py     # Keyboard input handler
├─ ocr.py / ocr_reader.py# OCR logic
├─ voice_input.py        # Speech recognition
├─ config/
│   ├─ settings.json     # Non-secret config (screenshot size/path)
│   └─ settings.example.json
├─ .env.example          # Template for API key
├─ requirements.txt      # Dependencies
└─ README.md             # This file
```

---

## ⚙️ Setup

### 1. Clone repo & install dependencies

```bash
git clone https://github.com/yourname/chrono_gemini_bot.git
cd chrono_gemini_bot
pip install -r requirements.txt
```

### 2. Configure API key

* Copy `.env.example` → `.env`
* Put your Gemini API key in `.env`

```env
GEMINI_API_KEY=your_api_key_here
```

### 3. Adjust settings

* `config/settings.json` → set your screen resolution & screenshot path if needed

```json
{
  "screenshot_region": [0, 0, 1280, 720],
  "screenshot_path": "screenshots/latest.png"
}
```

---

## ▶️ Run

```bash
python main.py
```

**Key bindings:**

* Move: `w` / `a` / `s` / `d`
* Confirm/Talk: `x`
* Cancel/Walk: `c`
* Menu: `v`
* Switch Window: `b`
* Pause Battle: `Space`

---

## 🚧 Status (WIP)

* ✅ Basic pipeline works (voice → LLM → key input)
* ❌ Not fully autonomous
* ❌ Battle/menu handling incomplete
* 🔜 Roadmap:

  * [ ] Deterministic battle state machine
  * [ ] Improved OCR for menus
  * [ ] Timeout & recovery handling

---

## ⚠️ Notes

* No game assets or ROMs are included (use your own legal copy).
* API key is required (Gemini or other LLM).
* This repo is for educational & experimental purposes only.

---

## 📜 License

MIT License.
Game assets are not included.
