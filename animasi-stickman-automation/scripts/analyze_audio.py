"""Analyze an ElevenLabs narration file for exact duration, silences, and word timestamps."""

import argparse
import json
import os
import re
import subprocess
from faster_whisper import WhisperModel


def get_duration(audio_path: str) -> float:
    """Return total audio duration in seconds via ffprobe."""
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=nw=1:nk=1",
            audio_path,
        ],
        text=True,
    )
    return float(out.strip())


def detect_silences(audio_path: str, noise_db: str = "-40dB", min_dur: float = 0.08) -> list[dict]:
    """Run ffmpeg silencedetect and return list of silence intervals."""
    proc = subprocess.run(
        [
            "ffmpeg",
            "-i",
            audio_path,
            "-af",
            f"silencedetect=noise={noise_db}:d={min_dur}",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
    )
    silences: list[dict] = []
    current_start: float | None = None
    for line in proc.stderr.splitlines():
        m_start = re.search(r"silence_start:\s*([0-9.]+)", line)
        if m_start:
            current_start = float(m_start.group(1))
            continue
        m_end = re.search(r"silence_end:\s*([0-9.]+)\s*\|\s*silence_duration:\s*([0-9.]+)", line)
        if m_end and current_start is not None:
            end = float(m_end.group(1))
            dur = float(m_end.group(2))
            silences.append(
                {
                    "start": round(current_start, 3),
                    "end": round(end, 3),
                    "midpoint": round((current_start + end) / 2.0, 3),
                    "duration": round(dur, 3),
                }
            )
            current_start = None
    return silences


def load_whisper(model_name: str, cpu_threads: int) -> WhisperModel:
    """Load faster-whisper model with CPU int8 fallback when CUDA DLLs are unavailable."""
    for candidate in [model_name, "base", "tiny"]:
        try:
            return WhisperModel(
                candidate,
                device="cpu",
                compute_type="int8",
                cpu_threads=cpu_threads,
            )
        except Exception as exc:
            print(f"Skipping model {candidate}: {exc}")
    raise RuntimeError("No faster-whisper model could be loaded.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze voiceover audio timestamps and pauses.")
    parser.add_argument("--audio", required=True, help="Path to MP3/WAV voiceover file.")
    parser.add_argument("--script", default="", help="Optional path to plain-text narration script.")
    parser.add_argument("--out-dir", default="./build", help="Output directory for JSON reports.")
    parser.add_argument("--language", default="id", help="Spoken language code (default: id).")
    parser.add_argument("--model", default="base", help="Whisper model size (default: base).")
    parser.add_argument("--cpu-threads", type=int, default=2, help="CPU threads for Whisper.")
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    duration = get_duration(args.audio)
    silences = detect_silences(args.audio)

    initial_prompt = None
    if args.script and os.path.exists(args.script):
        with open(args.script, "r", encoding="utf-8") as f:
            initial_prompt = " ".join(f.read().split())

    model = load_whisper(args.model, args.cpu_threads)
    segments, info = model.transcribe(
        args.audio,
        language=args.language,
        initial_prompt=initial_prompt,
        word_timestamps=True,
        vad_filter=False,
        beam_size=5,
    )

    words: list[dict] = []
    for seg in segments:
        if not seg.words:
            continue
        for w in seg.words:
            token = w.word.strip()
            if token:
                words.append(
                    {
                        "start": round(float(w.start), 3),
                        "end": round(float(w.end), 3),
                        "word": token,
                    }
                )

    words_path = os.path.join(args.out_dir, "words.json")
    report_path = os.path.join(args.out_dir, "audio_analysis.json")
    with open(words_path, "w", encoding="utf-8") as f:
        json.dump(words, f, ensure_ascii=False, indent=2)

    report = {
        "audio": os.path.abspath(args.audio),
        "duration_sec": round(duration, 3),
        "total_frames_24fps": int(round(duration * 24)),
        "language": info.language,
        "silences": silences,
        "word_count": len(words),
    }
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(f"Duration: {duration:.3f}s ({report['total_frames_24fps']} frames @ 24fps)")
    print(f"Detected {len(words)} words -> {words_path}")
    print(f"Detected {len(silences)} pauses >= 80ms -> {report_path}")
    print("\nMajor pauses (>= 0.25s) for scene boundaries:")
    for s in silences:
        if s["duration"] >= 0.25:
            print(f"  mid={s['midpoint']:6.3f}s  ({s['start']:6.3f}s -> {s['end']:6.3f}s, gap={s['duration']:.3f}s)")


if __name__ == "__main__":
    main()
