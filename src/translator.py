
from deep_translator import GoogleTranslator

def to_en(text):
    return GoogleTranslator(source='fa', target='en').translate(text)

def to_fa(text):
    return GoogleTranslator(source='en', target='fa').translate(text)
