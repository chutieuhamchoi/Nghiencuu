"""Read-only structural checks for a TMA narration or handoff."""
import argparse
import re
import zipfile
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

INTRO = "I'm the Masked Archivist. This channel opens real case files on Earth and science. Let's open this one."

def verify_srt(text):
    last = 0
    blocks = re.split(r"\n[ \t]*\n+", text.strip())
    for n, block in enumerate(blocks, 1):
        lines = block.splitlines()
        if len(lines) < 3 or lines[0].strip() != str(n) or not "".join(lines[2:]).strip():
            raise ValueError(f"SRT block {n}: number or text")
        m = re.fullmatch(r"(\d{2}):([0-5]\d):([0-5]\d),(\d{3}) --> (\d{2}):([0-5]\d):([0-5]\d),(\d{3})", lines[1].strip())
        if not m:
            raise ValueError(f"SRT block {n}: time format")
        def ms(h, minute, sec, milli):
            return ((h*60+minute)*60+sec)*1000+milli
        t = list(map(int, m.groups()))
        start, stop = ms(*t[:4]), ms(*t[4:])
        if start < last or stop <= start:
            raise ValueError(f"SRT block {n}: overlap or duration")
        last = stop
    print("SRT blocks:", len(blocks))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--episode", required=True, type=int)
    parser.add_argument("--scores", nargs=9, type=Decimal)
    args = parser.parse_args()
    if args.episode < 1:
        parser.error("Expected a positive episode number")
    if args.file.suffix.lower() == ".zip":
        stem = f"Tap{args.episode:02}-"
        names = ["kich-ban.md","README.md"] + [stem+s for s in ("loi-dan.txt","moc-dung.csv","chapters.txt","phu-de-vi.srt")]
        with zipfile.ZipFile(args.file) as z:
            for name in names:
                if z.namelist().count(name)!=1 or not z.getinfo(name).file_size:
                    raise ValueError("Missing, empty or duplicate file: "+name)
            verify_srt(z.read(names[-1]).decode("utf-8-sig").replace("\r\n","\n"))
            text = z.read(names[2]).decode("utf-8-sig")
    else:
        text = args.file.read_text(encoding="utf-8-sig")
    voice = " ".join(re.sub(r"(?m)^\s*\[[^\]\n]*\]\s*$","",text).split()).replace("’","'")
    if not voice:
        raise ValueError("Empty narration")
    if args.episode >= 5:
        if voice.count(INTRO)!=1 or voice.startswith(INTRO):
            raise ValueError("Check standard intro and opening order")
        if not re.search(r"\bsubscribe\b",voice.split(INTRO)[1][-350:],re.I):
            raise ValueError("Review closing CTA manually (subscribe not detected)")
    if args.scores:
        if any(not x.is_finite() or not 0 <= x <= 10 for x in args.scores):
            raise ValueError("Scores must be within 0–10")
        score=(sum(args.scores)/9).quantize(Decimal("0.1"),rounding=ROUND_HALF_UP)
        print("Mean:", score)
        if score <= 7:
            raise ValueError("Review and rescore before handoff")
    print("Structural checks passed. Manually review timing, CTA placement, translation, evidence and rights.")

if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, zipfile.BadZipFile) as exc:
        raise SystemExit(str(exc))

