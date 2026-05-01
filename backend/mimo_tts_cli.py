import base64
import json
import logging
import os
from pathlib import Path

import requests

API_KEY = os.getenv("MIMO_API_KEY", "").strip()
BASE_URL = "https://api.xiaomimimo.com/v1"
MODEL_NAME = "mimo-v2.5-tts"
DEFAULT_AUDIO_FORMAT = "wav"
REQUEST_TIMEOUT_SECONDS = 120
SUPPORTED_AUDIO_FORMATS = {"wav", "mp3"}

VOICE_OPTIONS = {
    "mimo_default": "MiMo Default",
    "default_zh": "MiMo Chinese Female",
    "default_en": "MiMo English Female",
}

STYLE_EXAMPLES = [
    "expressive",
    "calm",
    "news",
    "happy",
    "sad",
    "whisper",
    "singing",
]

logger = logging.getLogger(__name__)


class MiMoTTSClient:
    def __init__(
        self,
        api_key: str,
        base_url: str = BASE_URL,
        timeout: int = REQUEST_TIMEOUT_SECONDS,
    ) -> None:
        self.api_key = api_key.strip()
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(
            {
                "api-key": self.api_key,
                "Content-Type": "application/json",
            }
        )

    @staticmethod
    def build_assistant_text(text: str, styles: list[str] | None = None) -> str:
        cleaned_text = text.strip()
        cleaned_styles = [style.strip() for style in (styles or []) if style.strip()]
        if not cleaned_text:
            raise ValueError("Text to synthesize cannot be empty.")
        if not cleaned_styles:
            return cleaned_text
        return f"<style>{' '.join(cleaned_styles)}</style>{cleaned_text}"

    def synthesize(
        self,
        text: str,
        output_path: str,
        voice: str = "mimo_default",
        styles: list[str] | None = None,
        user_context: str | None = None,
        audio_format: str = DEFAULT_AUDIO_FORMAT,
    ) -> Path:
        if voice not in VOICE_OPTIONS:
            raise ValueError(
                f"Unsupported voice: {voice}. Available voices: {', '.join(VOICE_OPTIONS)}"
            )
        if audio_format not in SUPPORTED_AUDIO_FORMATS:
            raise ValueError(
                f"Unsupported audio format: {audio_format}. Supported formats: {', '.join(sorted(SUPPORTED_AUDIO_FORMATS))}"
            )

        messages: list[dict[str, str]] = []
        if user_context and user_context.strip():
            messages.append({"role": "user", "content": user_context.strip()})

        messages.append(
            {
                "role": "assistant",
                "content": self.build_assistant_text(text=text, styles=styles),
            }
        )

        payload = {
            "model": MODEL_NAME,
            "messages": messages,
            "audio": {"format": audio_format.strip(), "voice": voice},
        }

        # 记录实际发给小米 API 的完整文本内容，但不打印鉴权信息。
        logger.info(
            "MiMo request payload (without api-key): %s",
            json.dumps(payload, ensure_ascii=False),
        )

        try:
            response = self.session.post(
                f"{self.base_url}/chat/completions",
                json=payload,
                timeout=self.timeout,
            )
        except requests.RequestException as exc:
            raise RuntimeError(f"MiMo API request failed: {exc}") from exc

        if response.status_code >= 400:
            raise RuntimeError(
                f"MiMo API request failed with HTTP {response.status_code}: {format_error_payload(response)}"
            )

        try:
            response_payload = response.json()
        except ValueError as exc:
            raise RuntimeError(
                f"MiMo API returned a non-JSON response: {response.text}"
            ) from exc

        try:
            audio_data = response_payload["choices"][0]["message"]["audio"]["data"]
        except (KeyError, IndexError, TypeError) as exc:
            raise RuntimeError(
                "MiMo API returned an unexpected payload: "
                f"{json.dumps(response_payload, ensure_ascii=False)}"
            ) from exc

        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        try:
            output_file.write_bytes(base64.b64decode(audio_data))
        except OSError as exc:
            raise RuntimeError(f"Failed to write audio file: {output_file}") from exc

        return output_file


def format_error_payload(response: requests.Response) -> str:
    try:
        return json.dumps(response.json(), ensure_ascii=False)
    except ValueError:
        return response.text


def split_styles(raw_styles: list[str] | None) -> list[str]:
    styles: list[str] = []
    for item in raw_styles or []:
        for style in item.split(","):
            style = style.strip()
            if style:
                styles.append(style)
    return styles
