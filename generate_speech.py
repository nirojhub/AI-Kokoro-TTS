import soundfile as sf
import sounddevice as sd
from kokoro import KPipeline

TTS_SAMPLE_RATE = 24000  # Kokoro outputs at 24kHz
AUDIO_FILENAME = "user_input.wav"

# Initialize the pipeline with the language code ('a' for American English, 'b' for British)
# This will automatically download the lightweight 82M model on its first run
pipeline = KPipeline(lang_code='a') 

# Define the text you want the model to speak
text_input = (
    "Hello! This is Kokoro running entirely locally on my machine. "
    "It is incredibly lightweight, fast, and completely open source."
)

# Choose a built-in voice pattern (e.g., 'af_sky' for an American Female profile)
# Popular options: 'af_bella', 'af_sky', 'am_adam' (Male), 'bm_george' (British Male)
voice_preset = 'bm_george'

print("Synthesizing audio pipeline...")

# Generate the speech tokens and audio array
# The generator yields tuples containing (graphemes, phonemes, audio_tensor)
generator = pipeline(text_input, voice=voice_preset, speed=1.0, split_pattern=r'\n+')

for i, (graphemes, phonemes, audio) in enumerate(generator):
    # Export the audio array to a standard WAV file at Kokoro's native 24kHz
    # sf.write(AUDIO_FILENAME, audio, TTS_SAMPLE_RATE)
    # print(f"✅ Successfully saved audio segment to {AUDIO_FILENAME}")

    # Play the audio array directly through the system soundcard
    sd.play(audio, TTS_SAMPLE_RATE)
    sd.wait()  
    # Block execution until the audio segment finishes playing