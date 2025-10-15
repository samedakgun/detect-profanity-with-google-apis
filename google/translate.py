from google.cloud import translate_v2 as translate
from google.oauth2 import service_account
from config import GOOGLE_API_KEY_PATH

def get_translate_client():
    """Google Translate API istemcisini oluşturur ve döndürür."""
    credentials = service_account.Credentials.from_service_account_file(
        GOOGLE_API_KEY_PATH
    )
    return translate.Client(credentials=credentials)

from google.api_core import exceptions as google_exceptions

def detect_language(client, text):
    """Verilen metnin dilini tespit eder."""
    if not text:
        return None
    try:
        result = client.detect_language(text)
        return result['language']
    except google_exceptions.GoogleAPICallError as e:
        raise RuntimeError(f"Google Translate API ile dil tespiti hatası: {e}")
    except Exception as e:
        raise RuntimeError(f"Dil tespiti sırasında beklenmedik bir hata oluştu: {e}")

def translate_text(client, text, target_language):
    """
    Verilen metni hedef dile çevirir.
    API hatalarını yakalar ve anlamlı bir mesaj döndürür.
    """
    if not text:
        return ""
    try:
        result = client.translate(text, target_language=target_language)
        return result['translatedText']
    except google_exceptions.GoogleAPICallError as e:
        raise RuntimeError(f"Google Translate API hatası: {e}")
    except Exception as e:
        raise RuntimeError(f"Metin çevirilirken beklenmedik bir hata oluştu: {e}")
