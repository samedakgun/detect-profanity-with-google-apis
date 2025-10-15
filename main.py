# main.py
import os
from google.speech_to_text import get_speech_client, speech_to_text
from google.translate import get_translate_client, translate_text, detect_language
from src.predict_for_swear import load_model_and_vectorizer, predict_profanity
from src.audio_processing import correct_hertz

# Dil sabitleri
LANGUAGES = {
    "ingilizce": "en-US", "ispanyolca": "es-ES", "fransızca": "fr-FR",
    "türkçe": "tr-TR", "italyanca": "it-IT", "arapça": "ar-SA",
    "almanca": "de-DE", "çince": "zh-CN",
}

def process_audio_input(speech_client, translate_client, model, vectorizer):
    """Kullanıcıdan ses girişi alır ve küfür tespiti yapar."""
    audio_file = input("Ses dosyasının yolunu giriniz: ")
    print("Lütfen aşağıdaki dillerden birini seçin:")
    for key in LANGUAGES.keys():
        print(key)
    language_name = input("Dosyanın dilini giriniz: ").lower()
    language_code = LANGUAGES.get(language_name, "en-US")

    corrected_audio_file = None
    try:
        corrected_audio_file = correct_hertz(audio_file)
        if not corrected_audio_file:
            return

        transcript = speech_to_text(speech_client, corrected_audio_file, language_code)
        if language_code != 'en-US':
            transcript = translate_text(translate_client, transcript, 'en')

        is_profanity = predict_profanity(transcript, model, vectorizer)
        print(f"\nMetin: {transcript}")
        print("Sonuç: Küfür içeriyor." if is_profanity else "Sonuç: Küfür içermiyor.")

    except Exception as e:
        print(f"Ses işlenirken hata oluştu: {e}")
    finally:
        if corrected_audio_file and os.path.exists(corrected_audio_file):
            os.remove(corrected_audio_file)

def process_text_input(translate_client, model, vectorizer):
    """Kullanıcıdan metin girişi alır ve küfür tespiti yapar."""
    text = input("Metni giriniz: ")
    try:
        detected_lang = detect_language(translate_client, text)
        processed_text = text

        if detected_lang and detected_lang != 'en':
            print(f"Tespit edilen dil: {detected_lang}. Metin İngilizce'ye çevriliyor...")
            processed_text = translate_text(translate_client, text, 'en')

        is_profanity = predict_profanity(processed_text, model, vectorizer)
        print(f"\nİşlenen Metin: {processed_text}")
        print("Sonuç: Küfür içeriyor." if is_profanity else "Sonuç: Küfür içermiyor.")

    except Exception as e:
        print(f"Metin işlenirken hata oluştu: {e}")

def main():
    """Ana uygulama fonksiyonu."""
    try:
        speech_client = get_speech_client()
        translate_client = get_translate_client()
        model, vectorizer = load_model_and_vectorizer()
    except Exception as e:
        print(f"Başlangıç hatası: Gerekli servisler veya modeller yüklenemedi. Detay: {e}")
        return

    while True:
        input_type = input("\nGiriş tipi (ses/metin) veya çıkmak için 'q': ").lower()
        if input_type == 'q':
            break
        elif input_type == "ses":
            process_audio_input(speech_client, translate_client, model, vectorizer)
        elif input_type == "metin":
            process_text_input(translate_client, model, vectorizer)
        else:
            print("Geçersiz giriş tipi. Lütfen 'ses', 'metin' giriniz veya 'q' ile çıkınız.")


if __name__ == "__main__":
    main()
