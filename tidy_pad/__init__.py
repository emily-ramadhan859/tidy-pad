"""Small, predictable cleanup for plain-text notes."""

from pathlib import Path
from typing import Union

__all__ = ["tidy_text", "tidy_file"]


def tidy_text(text: str) -> str:
    """Normalize newlines and whitespace without changing indentation.

    Remove trailing spaces and tabs, trim outer blank lines, and keep at
    most one blank line between paragraphs. Nonempty output ends with LF.
    """
    lines = []
    pending_blank = False
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    for raw in normalized.split("\n"):
        line = raw.rstrip(" \t")
        if not line:
            pending_blank = bool(lines)
            continue
        if pending_blank:
            lines.append("")
        lines.append(line)
        pending_blank = False
    return "\n".join(lines) + ("\n" if lines else "")


def tidy_file(path: Union[str, Path]) -> bool:
    """Clean a UTF-8 file in place; return whether its contents changed.

    Preserve a leading UTF-8 BOM, even if the cleaned note is empty.
    Filesystem and decoding errors propagate to the caller.
    """
    path = Path(path)
    with path.open("r", encoding="utf-8", newline="") as handle:
        original = handle.read()
    prefix = "\ufeff" if original.startswith("\ufeff") else ""
    cleaned = prefix + tidy_text(original[len(prefix):])
    if cleaned == original:
        return False
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(cleaned)
    return True
