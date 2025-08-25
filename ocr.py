import pytesseract
from PIL import Image

def extract_text_from_image(image_path: str) -> str:
    """
    指定された画像からOCRでテキストを抽出する
    """
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img, lang="jpn")
        return text.strip()
    except Exception as e:
        print(f"❌ OCR処理中にエラー発生: {e}")
        return ""

