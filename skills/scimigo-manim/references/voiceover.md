# Voiceover and visual timing

Use [Manim Voiceover](https://voiceover.manim.community/en/stable/quickstart.html) for narrated scenes. Its published [installation guide](https://voiceover.manim.community/en/stable/installation.html) still documents 0.3.7 and requires `--disable_caching` because of a rendering-cache bug. PyPI lists 0.4.0. A basic two-second audio render was checked on Linux/Python 3.12 with **Manim Community 0.21.0 + manim-voiceover 0.4.0**: the output contained both video and audio and ran for 2.03 seconds. The supplied-file helper also rendered that audio into an MP4 and wrote an SRT cue. Microphone recording, pyttsx3 TTS, external TTS, and bookmark timing were not checked in those smoke tests. Keep the caching flag for narrated renders.

For the tested version pair, start in a virtual environment with `python -m pip install "manim==0.21.0" "manim-voiceover==0.4.0"`. Manim also needs its [system dependencies](https://docs.manim.community/en/stable/installation.html), including FFmpeg. Install only the optional voice extra you will use: `python -m pip install "manim-voiceover[pyttsx3]==0.4.0"` for local TTS, or `python -m pip install "manim-voiceover[recorder]==0.4.0"` for microphone recording. Check the local speech backend or microphone before rendering.

## Choose a voice source

- **No voice requested:** render with plain Manim `Scene`. No voice package or voice cost is needed.
- **Headless local TTS:** use `PyTTSX3Service` from `manim-voiceover[pyttsx3]` when the host has a working system voice. This is non-interactive and does not need a SciMigo account or an external TTS API. On Linux, check for eSpeak/eSpeak NG first. If the backend is missing, report it instead of hanging or switching to a paid service.
- **Supplied audio:** copy [`scripts/file_voice_service.py`](../scripts/file_voice_service.py) beside the scene and use `FileVoiceService` with one user-supplied WAV or MP3 per spoken beat. It does not transcribe speech or supply word bookmarks; verify the script against the actual audio.
- **Interactive recording:** use `RecorderService` from `manim-voiceover[recorder]` only when a person and microphone are available. It needs PyAudio and PortAudio. Its default transcription model may download data; omit transcription when word bookmarks are unnecessary. Do not select it in a headless agent run.
- **Generated voice:** choose a speech service only after the user accepts its provider, any text sent to it, and its cost or usage terms. `GTTSService` calls Google Translate over the network; it is not an offline default. Paid services need explicit approval. Never look for credentials in the user's files.

SoX is needed for Voiceover speed adjustment; install it if that feature is used. The 0.21.0/0.4.0 pair was smoke-tested with supplied synthetic audio, not the pyttsx3 or recorder extras. Install dependencies under the user's normal permissions and confirm the selected service works before making the final scene.

## Scene pattern

For a headless local TTS run, use the system voice. This path needs a working pyttsx3 backend:

```python
from manim import Circle, Create
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.pyttsx3 import PyTTSX3Service

class RadiusExplainer(VoiceoverScene):
    def construct(self):
        self.set_speech_service(PyTTSX3Service())
        circle = Circle()
        with self.voiceover(text="Watch the circle appear.") as tracker:
            self.play(Create(circle), run_time=tracker.duration)
```

Render it with `manim -pql --disable_caching scene.py RadiusExplainer`. The voice is generated inside the `voiceover()` call. For a user-supplied recording, replace the service line with `self.set_speech_service(FileVoiceService())` and call `self.voiceover(text="Watch the circle appear.", source_file="beat-01.wav")`; import `FileVoiceService` from the copied helper. For **interactive** microphone recording, use `RecorderService(transcription_model=None)` instead. Do not estimate a beat's length from its script. Keep motion within the measured duration; `voiceover()` waits for remaining audio. For a specific word cue, a timing-capable service can use `<bookmark mark='cue'/>` in the spoken text and `self.wait_until_bookmark('cue')` before the matching animation. Verify that the service provides word boundaries; otherwise use beat-level timing.

Voiceover writes an `.srt` subcaption file by default for a narrated scene; check its text and timing beside the MP4. Listen and watch the result. Confirm that speech starts and ends with the intended construction, that the video has an audio stream, and that subtitles do not cover labels. A silent preview is useful during editing, but it does not complete a request for narration.
