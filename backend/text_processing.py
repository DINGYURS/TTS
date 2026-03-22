import re

DEFAULT_PARAGRAPH_PAUSE = " "
TERMINAL_PUNCTUATION = "。！？!?\"'”’）)}】》」』"


def strip_speaker_label(line: str) -> str:
    return re.sub(r"^[\u4e00-\u9fffA-Za-z0-9]{1,12}\s*[:：]\s*", "", line).strip()


def normalize_text_for_tts(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\s+([,.;:!?)}\]】》」』，。！？；：、])", r"\1", text)
    text = re.sub(r"([([{（【《「『])\s+", r"\1", text)
    text = re.sub(r"([。！？!?；;，,、：:])([([{（【《「『])", r"\1 \2", text)
    text = re.sub(r"\s{2,}", " ", text)
    return text.strip()


def ensure_terminal_punctuation(text: str) -> str:
    if not text:
        return text
    if text[-1] in TERMINAL_PUNCTUATION:
        return text
    return f"{text}。"


def extract_paragraphs_from_markdown(markdown_text: str) -> list[str]:
    text = markdown_text.replace("\r\n", "\n")
    text = re.sub(r"```.*?```", "\n", text, flags=re.DOTALL)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)

    cleaned_lines: list[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        line = re.sub(r"^\s{0,3}(#{1,6})\s+", "", line)
        line = re.sub(r"^\s{0,3}>\s?", "", line)
        line = re.sub(r"^\s{0,3}([-*+])\s+", "", line)
        line = re.sub(r"^\s{0,3}\d+\.\s+", "", line)
        line = line.replace("**", "").replace("__", "")
        line = re.sub(r"(?<!\*)\*(?!\*)", "", line)
        line = re.sub(r"(?<!_)_(?!_)", "", line)
        line = re.sub(r"\s+", " ", line).strip()
        line = strip_speaker_label(line)
        if not line:
            continue

        cleaned_lines.append(normalize_text_for_tts(line))

    return cleaned_lines


def combine_paragraphs(
    paragraphs: list[str], paragraph_pause: str = DEFAULT_PARAGRAPH_PAUSE
) -> str:
    normalized_pause = (paragraph_pause or DEFAULT_PARAGRAPH_PAUSE).strip()
    joiner = f"{normalized_pause} " if normalized_pause else " "
    finalized = [
        ensure_terminal_punctuation(paragraph)
        for paragraph in paragraphs
        if paragraph.strip()
    ]
    combined = joiner.join(finalized)
    return normalize_text_for_tts(combined)


def prepare_text_for_tts(
    raw_text: str, paragraph_pause: str = DEFAULT_PARAGRAPH_PAUSE
) -> str:
    paragraphs = extract_paragraphs_from_markdown(raw_text)
    return combine_paragraphs(paragraphs, paragraph_pause)
