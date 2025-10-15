import joblib
from config import SWEAR_MODEL_PATH, SWEAR_VECTORIZER_PATH


def load_model_and_vectorizer():
    """
    Kaydedilmiş modeli ve vektörleştiriciyi yükler.
    Dosya bulunamazsa hata verir.
    """
    try:
        model = joblib.load(SWEAR_MODEL_PATH)
        vectorizer = joblib.load(SWEAR_VECTORIZER_PATH)
        return model, vectorizer
    except FileNotFoundError as e:
        raise FileNotFoundError(f"Model veya vektörleştirici dosyası bulunamadı: {e.filename}")
    except Exception as e:
        raise RuntimeError(f"Model yüklenirken bir hata oluştu: {e}")


def predict_profanity(text, model, vectorizer):
    # Metni vektörleştirir ve tahmin yapar
    text_vector = vectorizer.transform([text])
    prediction = model.predict(text_vector)
    return prediction[0]


def main():
    model, vectorizer = load_model_and_vectorizer()

    # Kullanıcıdan metin girdisi al
    user_input = input("Metni giriniz: ")

    # Küfür tahmini yap
    is_profanity = predict_profanity(user_input, model, vectorizer)

    # Sonucu ekrana yazdır
    if is_profanity:
        print("TRUE.")
    else:
        print("FALSE.")


if __name__ == '__main__':
    main()
