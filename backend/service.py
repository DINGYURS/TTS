from datetime import datetime
from pathlib import Path

from mimo_tts_cli import MiMoTTSClient, SUPPORTED_AUDIO_FORMATS, VOICE_OPTIONS
from text_processing import DEFAULT_PARAGRAPH_PAUSE, prepare_text_for_tts

OUTPUT_DIR = Path(__file__).resolve().parent / "output"


def normalize_styles(raw_styles: str | list[str] | None) -> list[str]:
    if raw_styles is None:
        return []
    if isinstance(raw_styles, str):
        candidates = [raw_styles]
    else:
        candidates = raw_styles

    styles: list[str] = []
    for item in candidates:
        for style in item.split(","):
            cleaned = style.strip()
            if cleaned:
                styles.append(cleaned)
    return styles


def build_output_path(output_dir: Path, audio_format: str) -> Path:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return output_dir / f"{timestamp}.{audio_format}"


def generate_tts_audio(
    *,
    api_key: str,
    text: str,
    voice: str,
    styles: str | list[str] | None,
    audio_format: str,
    paragraph_pause: str = DEFAULT_PARAGRAPH_PAUSE,
    user_context: str | None = None,
    output_dir: Path = OUTPUT_DIR,
) -> tuple[Path, str, list[str]]:
    if not api_key.strip():
        raise ValueError("Missing API key.")
    if voice not in VOICE_OPTIONS:
        raise ValueError(f"Unsupported voice: {voice}")
    if audio_format not in SUPPORTED_AUDIO_FORMATS:
        raise ValueError(f"Unsupported audio format: {audio_format}")

    prepared_text = prepare_text_for_tts(text, paragraph_pause=paragraph_pause)
    if not prepared_text:
        raise ValueError("No usable text was found for synthesis.")

    normalized_styles = normalize_styles(styles)
    client = MiMoTTSClient(api_key=api_key)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = build_output_path(output_dir, audio_format)
    client.synthesize(
        text=prepared_text,
        output_path=str(output_path),
        voice=voice,
        styles=normalized_styles,
        user_context=user_context,
        audio_format=audio_format,
    )
    return output_path, prepared_text, normalized_styles
