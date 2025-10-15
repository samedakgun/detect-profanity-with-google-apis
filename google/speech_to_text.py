from google.cloud import speech
from google.oauth2 import service_account
from config import GOOGLE_API_KEY_PATH

def get_speech_client():
    """Google Speech-to-Text API istemcisini oluşturur ve döndürür."""
    credentials = service_account.Credentials.from_service_account_file(
        GOOGLE_API_KEY_PATH
    )
    return speech.SpeechClient(credentials=credentials)

from google.api_core import exceptions as google_exceptions

def speech_to_text(client, audio_file, language_code):
    """
    Verilen ses dosyasını metne dönüştürür.
    API hatalarını yakalar ve anlamlı bir mesaj döndürür.
    """
    try:
        with open(audio_file, "rb") as audio:
            content = audio.read()

        audio_input = speech.RecognitionAudio(content=content)

        config = speech.RecognitionConfig(
            encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
            language_code=language_code
        )

        response = client.recognize(config=config, audio=audio_input)

        if response.results:
            return response.results[0].alternatives[0].transcript
        else:
            return ""

    except FileNotFoundError:
        raise ValueError(f"Ses dosyası bulunamadı: {audio_file}")
    except google_exceptions.GoogleAPICallError as e:
        raise RuntimeError(f"Google Speech-to-Text API hatası: {e}")
    except Exception as e:
        raise RuntimeError(f"Konuşmayı metne çevirirken beklenmedik bir hata oluştu: {e}")
