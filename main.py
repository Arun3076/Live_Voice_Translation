import os
import wave
import numpy as np
import sounddevice as sd
import whisper
from transformers import MarianMTModel, MarianTokenizer
from TTS.api import TTS
from pydub import AudioSegment
from pydub.playback import play

# ========================
# 1. Record Speech (English)
# ========================
def record_audio(filename="input.wav", duration=5, fs=16000):
    print("🎤 Recording... Speak now!")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="int16")
    sd.wait()
    with wave.open(filename, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)  # 16-bit audio
        wf.setframerate(fs)
        wf.writeframes(recording.tobytes())
    print("✅ Recording saved:", filename)


# ========================
# 2. Speech to Text (Whisper)
# ========================
def transcribe_audio(filename="input.wav"):
    print("🔎 Transcribing speech...")
    model = whisper.load_model("base")  # use "tiny"/"base" for faster results
    result = model.transcribe(filename, language="en")
    print("📝 Transcribed Text:", result["text"])
    return result["text"]


# ========================
# 3. Translation (English → Hindi)
# ========================
def translate_to_hindi(text):
    print("🌍 Translating to Hindi...")
    model_name = "Helsinki-NLP/opus-mt-en-hi"
    tokenizer = MarianTokenizer.from_pretrained(model_name)
    model = MarianMTModel.from_pretrained(model_name)

    inputs = tokenizer(text, return_tensors="pt", padding=True)
    translated = model.generate(**inputs)
    hindi_text = tokenizer.decode(translated[0], skip_special_tokens=True)
    print("🌐 Hindi Translation:", hindi_text)
    return hindi_text


# ========================
# 4. Voice Cloning + TTS (Coqui TTS)
# ========================
def generate_hindi_speech(text, speaker_wav="voices/user.wav", output_file="outputs/translated.wav"):
    print("🗣️ Generating Hindi speech with cloned voice...")
    tts = TTS(model_name="tts_models/multilingual/multi-dataset/your_tts")  # supports cloning
    tts.tts_to_file(text=text, speaker_wav=speaker_wav, file_path=output_file, language="hi")
    print("🔊 Speech saved:", output_file)
    return output_file


# ========================
# 5. Play Audio
# ========================
def play_audio(file_path):
    print("▶️ Playing translated speech...")
    audio = AudioSegment.from_wav(file_path)
    play(audio)


# ========================
# MAIN PIPELINE
# ========================
if __name__ == "__main__":
    os.makedirs("voices", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    # Step 0: Ensure you have a reference voice in voices/user.wav
    if not os.path.exists("voices/user.wav"):
        print("⚠️ No reference voice found! Please record or place a sample at voices/user.wav")
        print("Tip: Record a 3–5 sec clean sample of your voice in English and save as voices/user.wav")
        exit()

    # Step 1: Record live voice (English)
    record_audio("input.wav", duration=6)

    # Step 2: Transcribe speech (English text)
    english_text = transcribe_audio("input.wav")

    # Step 3: Translate text (English → Hindi)
    hindi_text = translate_to_hindi(english_text)

    # Step 4: Generate Hindi audio in cloned voice
    output_audio = generate_hindi_speech(hindi_text, speaker_wav="voices/user.wav")

    # Step 5: Play result
    play_audio(output_audio)

    print("✅ Done! Your speech has been translated and played in Hindi with your cloned voice.")
