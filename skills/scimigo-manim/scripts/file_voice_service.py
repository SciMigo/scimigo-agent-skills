"""Use a supplied WAV or MP3 file as one Manim Voiceover beat."""

from hashlib import sha256
from pathlib import Path
from shutil import copyfile

from manim_voiceover.services.base import SpeechService


class FileVoiceService(SpeechService):
    """A non-interactive speech service for audio the user already supplied."""

    def generate_from_text(self, text, cache_dir=None, path=None, *, source_file=None, **kwargs):
        if source_file is None:
            raise ValueError("Pass source_file= to voiceover() for each spoken beat")
        source = Path(source_file).expanduser().resolve(strict=True)
        if not source.is_file() or source.suffix.lower() not in {".wav", ".mp3"}:
            raise ValueError("source_file must name a WAV or MP3 file")

        digest = sha256()
        with source.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        fingerprint = digest.hexdigest()
        destination = Path(cache_dir or self.cache_dir) / f"{fingerprint}{source.suffix.lower()}"
        destination.parent.mkdir(parents=True, exist_ok=True)
        if source != destination and not destination.exists():
            copyfile(source, destination)

        return {
            "input_text": text,
            "input_data": {"input_text": text, "service": "supplied-file", "sha256": fingerprint},
            "original_audio": destination.name,
        }
