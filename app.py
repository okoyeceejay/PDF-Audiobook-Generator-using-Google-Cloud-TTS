from pdf_reader import extract_text
from tts_engine import split_text, generate_audio_chunks
from audio_utils import merge_audio


def main():

    pdf_file = input("Enter PDF file path: ")

    print("\nExtracting text from PDF...\n")
    text = extract_text(pdf_file)

    print("Splitting text into chunks...\n")
    chunks = split_text(text)

    audio_chunks = generate_audio_chunks(chunks)

    merge_audio(audio_chunks)


if __name__ == "__main__":
    main()