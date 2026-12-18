from faster_whisper import WhisperModel


class Transcriber:
    def __init__(self, model_size: str = "base"):
        # Models: tiny, base, small, medium, large-v3 (bigger = more accurate but slower)
        print(f"Loading model '{model_size}' (first run downloads it)...")
        self.model = WhisperModel(model_size, device="cpu", compute_type="int8")

    def transcribe(self, audio_path: str) -> str:
        segments, info = self.model.transcribe(audio_path, beam_size=5)
        print(f"Detected language: {info.language} ({info.language_probability:.0%})")

        text_parts = []
        for segment in segments:
            print(f"[{segment.start:.1f}s -> {segment.end:.1f}s] {segment.text.strip()}")
            text_parts.append(segment.text.strip())

        return " ".join(text_parts)