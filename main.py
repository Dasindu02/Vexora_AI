import os
from datetime import datetime

from stt.recorder import record_audio
from stt.transcriber import Transcriber

AUDIO_DIR = "audio"
OUTPUT_DIR = "output"


def save_transcript(text: str, name: str) -> str:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, f"{name}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    os.makedirs(AUDIO_DIR, exist_ok=True)
    transcriber = Transcriber(model_size="base")

    print("\n=== Vexora AI - Speech to Text ===")
    print("1. Record from microphone")
    print("2. Transcribe an audio file from the 'audio' folder")
    choice = input("Choose (1/2): ").strip()

    if choice == "1":
        seconds = int(input("Seconds to record (e.g. 5): ") or 5)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        audio_path = os.path.join(AUDIO_DIR, f"recording_{stamp}.wav")
        record_audio(audio_path, seconds)
    elif choice == "2":
        filename = input("File name (e.g. test.mp3): ").strip()
        audio_path = os.path.join(AUDIO_DIR, filename)
        if not os.path.exists(audio_path):
            print("File not found in the audio folder.")
            return
    else:
        print("Invalid choice.")
        return

    text = transcriber.transcribe(audio_path)
    name = os.path.splitext(os.path.basename(audio_path))[0]
    saved = save_transcript(text, name)

    print("\n--- Transcript ---")
    print(text)
    print(f"\nSaved to: {saved}")


if __name__ == "__main__":
    main()