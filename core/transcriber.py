import os
from faster_whisper import WhisperModel


WHISPER_MODEL = os.getenv(
    "WHISPER_MODEL",
    "base"
)

_model = None


def load_model():

    global _model

    if _model is None:

        _model = WhisperModel(
            WHISPER_MODEL,
            device="cpu",
            compute_type="int8"
        )

    return _model


def transcribe(
    audio_file: str,
    translation: bool = False
) -> str:

    model = load_model()

    task = (
        "translate"
        if translation
        else "transcribe"
    )

    segments, info = model.transcribe(
        audio_file,
        task=task,
        beam_size=1,
    )

    text = " ".join(
        segment.text
        for segment in segments
    )

    return text


def transcribe_chunks(
    audio_chunks: list,
    translation: bool = False
) -> str:

    outputs = []

    total = len(audio_chunks)

    for i, chunk in enumerate(
        audio_chunks,
        start=1
    ):

        print(
            f"Transcribing {i}/{total}"
        )

        text = transcribe(
            chunk,
            translation
        )

        outputs.append(text)

    return "\n".join(outputs)