"""Publish the lightweight app using the recordings in the offline edition."""
import base64
import json
import re
import shutil
from pathlib import Path

destination = Path("_site")
audio = destination / "audio" / "v1"
audio.mkdir(parents=True, exist_ok=True)
offline = Path("offline.html")
html = Path("index.html")
clips = json.loads(re.search(r"^const AUDIO_B64 = (.*);$", offline.read_text(encoding="utf-8"), re.M)[1])
words = json.loads(re.search(r"^const AUDIO_FILES = (.*);$", html.read_text(encoding="utf-8"), re.M)[1])
if len(words) != len(set(words)) or set(words) != set(clips):
    raise ValueError("The audio manifest must list every recording exactly once.")
for index, word in enumerate(words, 1):
    (audio / f"{index}.mp3").write_bytes(base64.b64decode(clips[word], validate=True))
for page in (html, offline):
    shutil.copyfile(page, destination / page.name)
