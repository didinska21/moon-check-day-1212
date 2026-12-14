from pathlib import Path


# One tiny holiday, celebrated at dusk. Exact bytes, no trailing newline.
entry = b"Moon-Check Day: step outside at dusk, find the moon, point at it like an old friend, and text one person 'look up' with no explanation."
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(entry)
