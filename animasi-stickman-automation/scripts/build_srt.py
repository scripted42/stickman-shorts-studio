"""Build max-N-word (default 2) SRT and JSON subtitles from calibrated word timestamps."""

import argparse
import json
import os


def fmt_srt_time(seconds: float) -> str:
    """Format seconds into HH:MM:SS,mmm SRT timestamp."""
    ms = max(0, int(round(seconds * 1000)))
    h = ms // 3600000
    ms %= 3600000
    m = ms // 60000
    ms %= 60000
    s = ms // 1000
    ms %= 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def chunk_words(
    words: list[dict], max_words: int = 2, pause_split_sec: float = 0.20
) -> list[dict]:
    """Group sequential words into cues up to max_words, breaking on pauses or punctuation."""
    cues: list[dict] = []
    buf: list[dict] = []

    def flush() -> None:
        if not buf:
            return
        cues.append(
            {
                "start": round(float(buf[0]["start"]), 3),
                "end": round(float(buf[-1]["end"]), 3),
                "text": " ".join(item["word"] for item in buf),
            }
        )
        buf.clear()

    for w in words:
        if buf:
            gap = float(w["start"]) - float(buf[-1]["end"])
            prev_ends_punct = buf[-1]["word"].endswith((".", ",", "?", "!", ":", ";", '"'))
            if len(buf) >= max_words or gap >= pause_split_sec or prev_ends_punct:
                flush()
        buf.append(w)

    flush()
    return cues


def main() -> None:
    parser = argparse.ArgumentParser(description="Build max-2-word SRT and JSON subtitles.")
    parser.add_argument("--words", required=True, help="Path to words.json from analyze_audio.py.")
    parser.add_argument("--out-srt", required=True, help="Output .srt file path.")
    parser.add_argument("--out-json", required=True, help="Output subtitles.json file path.")
    parser.add_argument("--max-words", type=int, default=2, help="Max words per subtitle cue.")
    parser.add_argument(
        "--pause-split",
        type=float,
        default=0.20,
        help="Force cue split when silence gap >= seconds (default: 0.20).",
    )
    args = parser.parse_args()

    with open(args.words, "r", encoding="utf-8") as f:
        words = json.load(f)

    cues = chunk_words(words, max_words=args.max_words, pause_split_sec=args.pause_split)
    for cue in cues:
        count = len(cue["text"].split())
        if count > args.max_words:
            raise ValueError(f"Cue exceeds {args.max_words} words: {cue['text']}")

    os.makedirs(os.path.dirname(os.path.abspath(args.out_srt)), exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(args.out_json)), exist_ok=True)

    srt_blocks = [
        f"{idx}\n{fmt_srt_time(c['start'])} --> {fmt_srt_time(c['end'])}\n{c['text']}\n"
        for idx, c in enumerate(cues, 1)
    ]
    with open(args.out_srt, "w", encoding="utf-8") as f:
        f.write("\n".join(srt_blocks))

    with open(args.out_json, "w", encoding="utf-8") as f:
        json.dump(cues, f, ensure_ascii=False, indent=2)

    print(f"Generated {len(cues)} cues (max {args.max_words} words each)")
    print(f"SRT : {args.out_srt}")
    print(f"JSON: {args.out_json}")


if __name__ == "__main__":
    main()
