import streamlit as st
import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import os
import tempfile
import pygame

# Initialize translator
translator = Translator()

# Initialize pygame mixer
pygame.mixer.init()

# Streamlit UI
st.title("🌍 Live Multi-Language Translation App")
st.markdown("🎤 Speak in *any language* and get translation + speech in *your chosen language*!")

# Input language selection (optional: "auto" for auto-detect)
input_lang = st.selectbox("Select Input Language (or keep 'auto' to detect):", ["auto", "en", "hi", "te", "ta", "fr", "es", "de", "zh-cn", "ja", "ko"])
output_lang = st.selectbox("Select Output Language:", ["en", "hi", "te", "ta", "fr", "es", "de", "zh-cn", "ja", "ko"])

if st.button("🎤 Speak Now"):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("Listening... Speak now!")
        audio = recognizer.listen(source)

    try:
        # Convert speech to text (if input_lang = auto, recognizer uses English but we'll translate anyway)
        recognized_text = recognizer.recognize_google(audio, language=input_lang if input_lang != "auto" else "en")
        st.write(f"🗣️ You said ({input_lang}): **{recognized_text}**")

        # Translate text
        translated = translator.translate(recognized_text, src=input_lang if input_lang != "auto" else "auto", dest=output_lang)
        st.success(f"🌐 Translated ({output_lang}): **{translated.text}**")

        # Text-to-Speech
        tts = gTTS(text=translated.text, lang=output_lang)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
            tts.save(fp.name)
            audio_path = fp.name

        # Play audio
        pygame.mixer.music.load(audio_path)
        pygame.mixer.music.play()
        st.audio(audio_path, format="audio/mp3")

    except Exception as e:
        st.error(f"⚠️ Error: {str(e)}")






# import streamlit as st
# import speech_recognition as sr
# from googletrans import Translator
# from gtts import gTTS
# import os
# from pydub import AudioSegment
# from pydub.playback import play

# # Title
# st.title("🎤 Live Speech Translator App")
# st.write("Speak in English and get the translation in Hindi (or any selected language).")

# # Language options
# lang_options = {
#     "Hindi": "hi",
#     "Telugu": "te",
#     "Tamil": "ta",
#     "French": "fr",
#     "Spanish": "es"
# }
# selected_lang = st.selectbox("Choose target language", list(lang_options.keys()))

# # Button for recording
# if st.button("🎙️ Start Recording"):
#     recognizer = sr.Recognizer()
#     with sr.Microphone() as source:
#         st.info("Listening... Please speak now")
#         audio = recognizer.listen(source)

#     try:
#         text = recognizer.recognize_google(audio, language="en-IN")
#         st.success(f"📝 You said: {text}")

#         # Translation
#         translator = Translator()
#         translated = translator.translate(text, dest=lang_options[selected_lang])
#         st.success(f"🌍 Translated ({selected_lang}): {translated.text}")

#         # Text-to-Speech
#         tts = gTTS(translated.text, lang=lang_options[selected_lang])
#         tts.save("output.mp3")

#         st.audio("output.mp3", format="audio/mp3")

#     except Exception as e:
#         st.error(f"❌ Error: {e}")
