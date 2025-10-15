from pydub import AudioSegment
import os

def correct_hertz(audio_path, target_hertz=16000):
    """
    Bir ses dosyasının örnekleme oranını (Hertz) düzeltir.
    Geçici bir dosya oluşturur ve yolunu döndürür.
    Hata durumunda None döndürür.
    """
    try:
        sound = AudioSegment.from_file(audio_path)
        sound = sound.set_frame_rate(target_hertz)

        # Geçici dosya adını oluştur
        base, ext = os.path.splitext(audio_path)
        corrected_path = f"{base}_corrected.wav"

        sound.export(corrected_path, format="wav")
        return corrected_path
    except FileNotFoundError:
        print(f"Hata: '{audio_path}' dosyası bulunamadı.")
        return None
    except Exception as e:
        print(f"Ses dosyası işlenirken bir hata oluştu: {e}")
        return None
