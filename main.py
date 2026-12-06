from pathlib import Path


OUTPUT_DIRECTORY = Path("/output")
OUTPUT_PATH = OUTPUT_DIRECTORY / "entry.txt"
APPROVED_LINE = "Can you walk me through why `getUser` deletes the row in this diff?\n"


OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_bytes(APPROVED_LINE.encode("utf-8"))
