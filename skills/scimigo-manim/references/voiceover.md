# Voiceover and visual timing

Use [Manim Voiceover](https://voiceover.manim.community/en/stable/quickstart.html) for narrated scenes. Its published [installation guide](https://voiceover.manim.community/en/stable/installation.html) still documents 0.3.7 and requires `--disable_caching` because of a rendering-cache bug. PyPI lists 0.4.0. A basic two-second audio render was checked on Linux/Python 3.12 with **Manim Community 0.21.0 + manim-voiceover 0.4.0**: the output contained both video and audio and ran for 2.03 seconds. Microphone recording, external TTS, and bookmark timing were not checked in that smoke test. Keep the caching flag for narrated renders.

## Choose a voice source

- **No voice requested:** render with plain Manim `Scene`. No voice package or voice cost is needed.
- **Free local voice:** when the user can record with a microphone, use `RecorderService` from `manim-voiceover[recorder]`. This needs PyAudio and PortAudio. Its default transcription model may download data; omit transcription when word bookmarks are unnecessary. If the user supplies an existing recording, verify an audio-import workflow separately; this example does not claim that Voiceover accepts an arbitrary file as a speech service.
- **Generated voice:** choose a speech service only after the user accepts its provider, any text sent to it, and its cost or usage terms. `GTTSService` calls Google Translate over the network; it is not an offline default. Paid services need explicit approval. Never look for credentials in the user's files.

Manim rendering needs its normal system dependencies, including FFmpeg. SoX is needed for Voiceover speed adjustment; install it if that feature is used. For local microphone recording, install PortAudio and the recorder extra. Use versions known to work in the current environment, for example `manim==0.21.0` and `manim-voiceover[recorder]==0.4.0` for the recorder path; that pair was smoke-tested with synthetic audio only. Install dependencies under the user's normal permissions and confirm they import before making the final scene.

## Scene pattern

The user chooses the service. This example uses a microphone and makes no network TTS call:

```python
from manim import Circle, Create
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.recorder import RecorderService

class RadiusExplainer(VoiceoverScene):
    def construct(self):
        self.set_speech_service(RecorderService(transcription_model=None))
        circle = Circle()
        with self.voiceover(text="Watch the circle appear.") as tracker:
            self.play(Create(circle), run_time=tracker.duration)
```

Render it with `manim -pql --disable_caching scene.py RadiusExplainer`. The voice is recorded during the `voiceover()` call. Do not estimate its length from the script. Keep the beat's motion within the measured duration; `voiceover()` waits for any remaining audio. For a specific word cue, a timing-capable service can use `<bookmark mark='cue'/>` in the spoken text and `self.wait_until_bookmark('cue')` before the matching animation. Verify that the selected service actually provides word boundaries; otherwise use beat-level timing.

Listen and watch the result. Confirm that speech starts and ends with the intended construction, that the video has an audio stream, and that subtitles do not cover labels. A silent preview is useful during editing, but it does not complete a request for narration.
