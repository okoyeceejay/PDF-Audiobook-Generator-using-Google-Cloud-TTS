from google.cloud import texttospeech
from tqdm import tqdm

MAX_CHARS = 4500


def split_text(text):
    chunks = []

    for i in range(0, len(text), MAX_CHARS):
        chunks.append(text[i:i + MAX_CHARS])

    return chunks


def generate_audio_chunks(text_chunks):
    client = texttospeech.TextToSpeechClient()
    audio_segments = []

    voice = texttospeech.VoiceSelectionParams(
        language_code="en-US",
        name="en-US-Neural2-D"
    )

    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3,
        speaking_rate=1.0
    )

    print("Generating speech...\n")

    for chunk in tqdm(text_chunks):

        synthesis_input = texttospeech.SynthesisInput(text=chunk)

        response = client.synthesize_speech(
            input=synthesis_input,
            voice=voice,
            audio_config=audio_config
        )

        audio_segments.append(response.audio_content)

    return audio_segments