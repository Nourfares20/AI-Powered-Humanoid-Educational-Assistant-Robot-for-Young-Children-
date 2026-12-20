from gtts import gTTS
from playsound import playsound
import os

def text_to_speech_file(text, output_path, lang='ar'):
    """
    Convert text to speech and save as audio file
    Args:
        text: Input text (Arabic or other languages)
        output_path: Path to save .mp3 file (e.g., 'output.mp3')
        lang: Language code (default: 'ar' for Arabic)
    """
    tts = gTTS(text=text, lang=lang)
    tts.save(output_path)
    return output_path

def play_audio_file(path):
    playsound(path)  