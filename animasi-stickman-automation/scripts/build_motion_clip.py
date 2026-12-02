"""Convert a 0-credit 9:16 keyframe PNG/JPG into a smooth 720x1280 24fps MP4 clip for build_videos.py."""

import argparse
import os
import subprocess


EFFECT_EXPRESSIONS = {
    "zoom_in": (
        "z='min(1.08,1+0.08*on/{frames})':"
        "x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
    ),
    "zoom_out": (
        "z='max(1.0,1.08-0.08*on/{frames})':"
        "x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
    ),
    "pan_up": (
        "z='1.06':"
        "x='iw/2-(iw/zoom/2)':"
        "y='(ih-ih/zoom)*(1-on/{frames})'"
    ),
    "pan_down": (
        "z='1.06':"
        "x='iw/2-(iw/zoom/2)':"
        "y='(ih-ih/zoom)*(on/{frames})'"
    ),
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a 0-credit 9:16 micro-motion clip from an image.")
    parser.add_argument("--image", required=True, help="Input 9:16 image path.")
    parser.add_argument("--duration", type=float, required=True, help="Clip duration in seconds.")
    parser.add_argument(
        "--effect",
        choices=list(EFFECT_EXPRESSIONS.keys()),
        default="zoom_in",
        help="Camera motion style (default: zoom_in).",
    )
    parser.add_argument("--out", required=True, help="Output MP4 path (e.g. clips/scene_07.mp4).")
    args = parser.parse_args()

    fps = 24
    total_frames = max(24, int(round(args.duration * fps)))
    expr = EFFECT_EXPRESSIONS[args.effect].format(frames=max(1, total_frames - 1))

    # Supersample to 1440x2560 before zoompan so sub-pixel motion has zero shimmer
    vf = (
        f"scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,"
        f"zoompan={expr}:d={total_frames}:s=720x1280:fps={fps},"
        f"setsar=1,format=yuv420p"
    )

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-loop",
            "1",
            "-i",
            args.image,
            "-f",
            "lavfi",
            "-i",
            f"anullsrc=channel_layout=stereo:sample_rate=48000",
            "-vf",
            vf,
            "-t",
            f"{total_frames / fps:.6f}",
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
            "128k",
            "-shortest",
            args.out,
        ],
        check=True,
    )
    print(f"Created 0-credit motion clip ({args.effect}, {total_frames} frames @ {fps}fps): {args.out}")


if __name__ == "__main__":
    main()
