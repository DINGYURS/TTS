import logging
import os
from pathlib import Path
from urllib.parse import quote

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field

from mimo_tts_cli import STYLE_EXAMPLES, SUPPORTED_AUDIO_FORMATS, VOICE_OPTIONS
from service import OUTPUT_DIR, generate_tts_audio

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

app = FastAPI(title="TTS Backend", version="1.0.0")
logger = logging.getLogger(__name__)


class GenerateAudioRequest(BaseModel):
    apiKey: str = Field(default="")
    text: str = Field(default="")
    voice: str = Field(default="mimo_default")
    style: str | list[str] | None = None
    styles: str | list[str] | None = None
    format: str = Field(default="mp3")
    paragraphPause: str = Field(default=" ")
    userContext: str | None = None


class GenerateAudioResponse(BaseModel):
    filename: str
    format: str
    audioUrl: str
    downloadUrl: str
    preparedText: str
    styles: list[str]
    size: int


@app.get("/api/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/meta")
def get_meta() -> dict[str, list[dict[str, str]] | list[str]]:
    return {
        "voices": [
            {"value": value, "label": label}
            for value, label in VOICE_OPTIONS.items()
        ],
        "styleExamples": STYLE_EXAMPLES,
        "formats": sorted(SUPPORTED_AUDIO_FORMATS),
    }


@app.post("/api/tts/generate", response_model=GenerateAudioResponse)
def generate_audio(payload: GenerateAudioRequest) -> GenerateAudioResponse:
    output_path, prepared_text, normalized_styles = generate_tts_audio(
        api_key=payload.apiKey,
        text=payload.text,
        voice=payload.voice,
        styles=payload.style or payload.styles,
        audio_format=payload.format.lower(),
        paragraph_pause=payload.paragraphPause,
        user_context=payload.userContext,
    )

    filename = output_path.name
    encoded_filename = quote(filename)
    return GenerateAudioResponse(
        filename=filename,
        format=output_path.suffix.lstrip("."),
        audioUrl=f"/api/audio/{encoded_filename}",
        downloadUrl=f"/api/audio/{encoded_filename}?download=1",
        preparedText=prepared_text,
        styles=normalized_styles,
        size=output_path.stat().st_size,
    )


@app.get("/api/audio/{filename:path}", name="get_audio_file")
def get_audio_file(filename: str, download: bool = False):
    output_root = OUTPUT_DIR.resolve()
    requested_file = (output_root / filename).resolve()

    if output_root not in requested_file.parents or not requested_file.is_file():
        return JSONResponse(status_code=404, content={"message": "Audio file not found."})

    media_type = (
        "audio/mpeg" if requested_file.suffix.lower() == ".mp3" else "audio/wav"
    )
    return FileResponse(
        path=requested_file,
        media_type=media_type,
        filename=requested_file.name if download else None,
    )


@app.exception_handler(ValueError)
async def handle_value_error(_: Request, error: ValueError):
    return JSONResponse(status_code=400, content={"message": str(error)})


@app.exception_handler(RuntimeError)
async def handle_runtime_error(_: Request, error: RuntimeError):
    return JSONResponse(status_code=502, content={"message": str(error)})


@app.exception_handler(Exception)
async def handle_unexpected_error(_: Request, error: Exception):
    logger.error("Unhandled error during TTS request: %s", error, exc_info=error)
    return JSONResponse(status_code=500, content={"message": "Internal server error."})


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "5000"))
    uvicorn.run("app:app", host="0.0.0.0", port=port, reload=False)
