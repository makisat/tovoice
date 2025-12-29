import asyncio
import edge_tts
import sys
from pathlib import Path

filename = sys.argv[1]
Path("voices").mkdir(parents=True, exist_ok=True)

async def main(original, trans):
    tts = edge_tts.Communicate(
        trans,
        voice="ko-KR-SunHiNeural"
    )
    await tts.save("./voices/" + original + "-voice.mp3")

with open(filename, "r") as f:
    for line in f:
        current_line = line.strip()
        sep = current_line.split(",")
        print(sep[1]);
        asyncio.run(main(sep[0], sep[1]))



