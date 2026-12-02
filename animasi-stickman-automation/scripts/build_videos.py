"""Assemble 9:16 scene clips, level Flow FX under ElevenLabs voiceover, and burn TikTok subtitles."""

import argparse
import json
import os
import re
import subprocess


def measure_lufs(media_path: str) -> float:
    """Return integrated LUFS of the first audio stream via ffmpeg ebur128."""
    proc = subprocess.run(
        ["ffmpeg", "-i", media_path, "-af", "ebur128", "-f", "null", "-"],
        capture_output=True,
        text=True,
    )
    matches = re.findall(r"^\s*I:\s*(-?[0-9.]+)\s*LUFS", proc.stderr, flags=re.MULTILINE)
    if not matches:
        return -35.0
    return float(matches[-1])


def fmt_ass_time(seconds: float) -> str:
    """Format seconds into H:MM:SS.cs ASS timestamp."""
    cs = max(0, int(round(seconds * 100)))
    h = cs // 360000
    cs %= 360000
    m = cs // 6000
    cs %= 6000
    s = cs // 100
    cs %= 100
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def build_ass(
    sub_json_path: str,
    ass_path: str,
    highlight_words: set[str],
    font_name: str = "Segoe UI Black",
    font_size: int = 54,
    margin_v: int = 285,
) -> None:
    """Generate 720x1280 TikTok-safe ASS subtitle script with subtle pop animation."""
    with open(sub_json_path, "r", encoding="utf-8") as f:
        entries = json.load(f)

    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: TikTok,{font_name},{font_size},&H00FFFFFF,&H003BD8FF,&H00141414,&H90000000,-1,0,0,0,100,100,0,0,1,4.5,2.5,2,36,36,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    for e in entries:
        text = e["text"]
        is_hl = text in highlight_words or any(
            tok.strip('.,?!"\':;').lower() in highlight_words for tok in text.split()
        )
        color_tag = r"\c&H003BD8FF&" if is_hl else ""
        styled = f"{{{color_tag}\\fscx92\\fscy92\\t(0,70,\\fscx100\\fscy100)}}{text}"
        lines.append(
            f"Dialogue: 0,{fmt_ass_time(e['start'])},{fmt_ass_time(e['end'])},TikTok,,0,0,0,,{styled}"
        )

    os.makedirs(os.path.dirname(os.path.abspath(ass_path)), exist_ok=True)
    with open(ass_path, "w", encoding="utf-8") as f:
        f.write(header + "\n".join(lines) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Assemble 9:16 stickman Short with FX + subtitles.")
    parser.add_argument("--clips-dir", required=True, help="Directory containing scene_01.mp4 .. scene_NN.mp4.")
    parser.add_argument("--audio", required=True, help="Path to ElevenLabs voiceover MP3/WAV.")
    parser.add_argument("--subtitles-json", required=True, help="Path to subtitles.json from build_srt.py.")
    parser.add_argument(
        "--scene-frames",
        required=True,
        help="Comma-separated frame counts at 24fps per scene (e.g. '74,95,163,142,157,182,80').",
    )
    parser.add_argument("--out-dir", required=True, help="Directory to write clean and final MP4s.")
    parser.add_argument("--prefix", default="short", help="Filename prefix for rendered outputs.")
    parser.add_argument("--fx-bed-lufs", type=float, default=-41.5, help="Target FX bed LUFS under voice.")
    parser.add_argument("--highlights", default="", help="Comma-separated keywords/phrases to tint yellow.")
    parser.add_argument("--font-name", default="Segoe UI Black", help="Subtitle font family.")
    args = parser.parse_args()

    scene_frames = [int(x.strip()) for x in args.scene_frames.split(",") if x.strip()]
    clips = [os.path.join(args.clips_dir, f"scene_{i:02d}.mp4") for i in range(1, len(scene_frames) + 1)]
    for c in clips:
        if not os.path.exists(c):
            raise FileNotFoundError(f"Missing clip file: {c}")

    os.makedirs(args.out_dir, exist_ok=True)
    clean_mp4 = os.path.join(args.out_dir, f"{args.prefix}_clean_9x16.mp4")
    final_mp4 = os.path.join(args.out_dir, f"{args.prefix}_final_9x16.mp4")
    ass_path = os.path.join(args.out_dir, f"{args.prefix}.ass")

    hl_set = {w.strip().lower() for w in args.highlights.split(",") if w.strip()}
    build_ass(args.subtitles_json, ass_path, hl_set, font_name=args.font_name)

    # Measure raw FX LUFS and compute per-clip leveling gain to -30.5 LUFS, then -11 dB bed attenuation
    raw_lufs = [measure_lufs(c) for c in clips]
    pre_level_target = args.fx_bed_lufs + 11.0
    gains_db = [max(-20.0, min(10.0, pre_level_target - lufs)) for lufs in raw_lufs]
    voice_lufs = measure_lufs(args.audio)
    voice_gain_db = max(-6.0, min(6.0, -16.5 - voice_lufs))

    print("Measured clip LUFS:", [round(x, 1) for x in raw_lufs])
    print("Per-clip FX gains (dB):", [round(g, 1) for g in gains_db])
    print(f"Voiceover LUFS: {voice_lufs:.1f} -> gain {voice_gain_db:+.1f} dB")

    inputs = []
    v_filters = []
    a_filters = []
    concat_pairs = []

    for i, (clip, nframes, gain_db) in enumerate(zip(clips, scene_frames, gains_db), 1):
        dur = nframes / 24.0
        fade_out_start = max(0.0, dur - 0.025)
        inputs.extend(["-i", clip])
        v_filters.append(
            f"[{i-1}:v]fps=24,scale=720:1280:flags=lanczos,setsar=1,"
            f"tpad=stop_mode=clone:stop_duration=5,"
            f"trim=start_frame=0:end_frame={nframes},setpts=PTS-STARTPTS[v{i}]"
        )
        a_filters.append(
            f"[{i-1}:a]aformat=sample_rates=48000:channel_layouts=stereo,apad,"
            f"atrim=0:{dur:.6f},asetpts=PTS-STARTPTS,"
            f"volume={gain_db:+.1f}dB,alimiter=limit=0.125:attack=5:release=60,"
            f"afade=t=in:st=0:d=0.025,afade=t=out:st={fade_out_start:.6f}:d=0.025[a{i}]"
        )
        concat_pairs.append(f"[v{i}][a{i}]")

    voice_idx = len(clips)
    inputs.extend(["-i", args.audio])
    total_dur = sum(scene_frames) / 24.0

    filter_complex = (
        ";".join(v_filters)
        + ";"
        + ";".join(a_filters)
        + f";{''.join(concat_pairs)}concat=n={len(clips)}:v=1:a=1[vcat][fxraw];"
        + "[fxraw]volume=-11.0dB[fxbed];"
        + f"[{voice_idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
          f"apad=whole_dur={total_dur:.6f},atrim=0:{total_dur:.6f},"
          f"volume={voice_gain_db:+.1f}dB,asplit=2[vomain][vosc];"
        + "[fxbed][vosc]sidechaincompress=threshold=0.015:ratio=3:attack=15:release=250[fxducked];"
        + "[vomain][fxducked]amix=inputs=2:duration=first:normalize=0,"
          "loudnorm=I=-16:TP=-1.5:LRA=11[aout]"
    )

    subprocess.run(
        [
            "ffmpeg",
            "-y",
            *inputs,
            "-filter_complex",
            filter_complex,
            "-map",
            "[vcat]",
            "-map",
            "[aout]",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "18",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-ar",
            "48000",
            "-movflags",
            "+faststart",
            clean_mp4,
        ],
        check=True,
    )

    ass_escaped = ass_path.replace("\\", "/").replace(":", "\\:")
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            clean_mp4,
            "-vf",
            f"ass='{ass_escaped}'",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "18",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            final_mp4,
        ],
        check=True,
    )

    final_lufs = measure_lufs(final_mp4)
    print(f"Rendered clean MP4: {clean_mp4}")
    print(f"Rendered final MP4: {final_mp4} (Final audio: {final_lufs:.1f} LUFS)")


if __name__ == "__main__":
    main()
