import io
from pydub import AudioSegment


def merge_audio(audio_chunks, output_file="audiobook.mp3"):

    combined = AudioSegment.empty()

    for chunk in audio_chunks:
        segment = AudioSegment.from_file(
            io.BytesIO(chunk),
            format="mp3"
        )
        combined += segment

    combined.export(output_file, format="mp3")

    print(f"\nAudiobook saved as {output_file}")