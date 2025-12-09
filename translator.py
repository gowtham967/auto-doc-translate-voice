from googletrans import Translator
def translate_document(text, target_language="es"):
    """
    Translate given text into target language.
    Default target language: Spanish ("es").
    """
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    return translation.text
