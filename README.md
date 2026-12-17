# tidy-pad

Small plain-text note cleanup by Ivan Hayes, Bandung.

## Notes

- Python 3.8+, standard library only. No installation needed from the repo root.
- Removes trailing spaces/tabs and outer blank lines.
- Collapses repeated blank lines; preserves indentation and Unicode text.
- Converts CRLF/CR to LF and ends nonempty notes with one newline.
- Intended for plain text: Markdown hard-break spaces are removed too.

## Use

```python
from tidy_pad import tidy_file, tidy_text

cleaned = tidy_text("  idea  \r\n\r\n")  # "  idea\n"
changed = tidy_file("notes.txt")
```

`tidy_file` expects an existing UTF-8 file, returns a change flag, and skips writing unchanged content. A leading UTF-8 BOM is preserved, even when cleanup leaves an empty note. Errors propagate. Writes are in place, not atomic; keep backups of important notes.

## Tests

Run from the repo root:

```sh
TZ=UTC python -m unittest discover -v
```
