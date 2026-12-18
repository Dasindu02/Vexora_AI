import sounddevice as sd
from scipy.io.wavfile import write


def record_audio(filename: str, seconds: int = 5, sample_rate: int = 16000) -> str:
    print(f"Recording for {seconds} seconds... speak now!")
    audio = sd.rec(int(seconds * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    write(filename, sample_rate, audio)
    print(f"Saved recording to {filename}")
    return filename