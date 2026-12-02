"""Generate a crisp 1080x1920 9:16 Shorts/TikTok hook thumbnail with comic typography."""

import argparse
import os
from PIL import Image, ImageDraw, ImageFont

# Work at 2x resolution of 1080x1920 for razor-sharp edges after Lanczos downsample
WORK_W, WORK_H = 2160, 3840


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a 1080x1920 9:16 hook thumbnail.")
    parser.add_argument("--image", required=True, help="Source 9:16 scene frame image.")
    parser.add_argument("--badge", required=True, help="Top badge text (e.g. 'DRAMA PASUTRI #05').")
    parser.add_argument("--line1", required=True, help="Main headline row 1 (e.g. 'ISTRI MARAH').")
    parser.add_argument("--line2-prefix", default="", help="Row 2 text before highlight (e.g. 'KARENA').")
    parser.add_argument("--line2-highlight", required=True, help="Row 2 yellow-pill word (e.g. 'HANDUK').")
    parser.add_argument("--out", required=True, help="Output PNG path.")
    parser.add_argument(
        "--font",
        default=r"C:\Windows\Fonts\seguibl.ttf",
        help="Path to bold/black TrueType font.",
    )
    parser.add_argument(
        "--top-pct",
        type=float,
        default=0.102,
        help="Vertical top offset ratio (0.102 keeps badge visible in cropped studio cards).",
    )
    args = parser.parse_args()

    img = Image.open(args.image).convert("RGBA").resize((WORK_W, WORK_H), Image.Resampling.LANCZOS)

    # Soft warm-cream top gradient for clear readability over background edges
    grad = Image.new("RGBA", (WORK_W, WORK_H), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(grad)
    fade_end = int(WORK_H * 0.29)
    solid_end = int(WORK_H * 0.18)
    for y in range(fade_end):
        alpha = 225 if y <= solid_end else int(225 * (1 - (y - solid_end) / (fade_end - solid_end)) ** 1.4)
        gdraw.line([(0, y), (WORK_W, y)], fill=(247, 242, 229, alpha))
    img = Image.alpha_composite(img, grad)

    overlay = Image.new("RGBA", (WORK_W, WORK_H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    f_badge = ImageFont.truetype(args.font, 74)
    f_line1 = ImageFont.truetype(args.font, 192)
    f_line2 = ImageFont.truetype(args.font, 164)

    # 1. Top Coral-Red Pill Badge
    badge_text = args.badge.strip()
    bb = draw.textbbox((0, 0), badge_text, font=f_badge)
    bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    pad_x, pad_y = 68, 28
    pill_w, pill_h = bw + pad_x * 2, bh + pad_y * 2
    pill_x = (WORK_W - pill_w) // 2
    pill_y = int(WORK_H * args.top_pct)

    draw.rounded_rectangle(
        [pill_x + 10, pill_y + 12, pill_x + pill_w + 10, pill_y + pill_h + 12],
        radius=pill_h // 2,
        fill=(25, 25, 25, 220),
    )
    draw.rounded_rectangle(
        [pill_x, pill_y, pill_x + pill_w, pill_y + pill_h],
        radius=pill_h // 2,
        fill=(220, 47, 47, 255),
        outline=(25, 25, 25, 255),
        width=8,
    )
    draw.text(
        (pill_x + (pill_w - bw) // 2 - bb[0], pill_y + (pill_h - bh) // 2 - bb[1]),
        badge_text,
        font=f_badge,
        fill=(255, 255, 255, 255),
    )

    # 2. Headline Line 1
    line1 = args.line1.strip()
    b1 = draw.textbbox((0, 0), line1, font=f_line1)
    w1, h1 = b1[2] - b1[0], b1[3] - b1[1]
    x1 = (WORK_W - w1) // 2 - b1[0]
    y1_top = pill_y + pill_h + 28
    y1 = y1_top - b1[1]
    draw.text((x1 + 8, y1 + 10), line1, font=f_line1, fill=(215, 200, 170, 220))
    draw.text((x1, y1), line1, font=f_line1, fill=(24, 24, 24, 255), stroke_width=10, stroke_fill=(249, 245, 235, 255))
    draw.text((x1, y1), line1, font=f_line1, fill=(24, 24, 24, 255))

    # 3. Headline Line 2 with Mustard-Yellow Highlight Pill
    prefix = args.line2_prefix.strip()
    hl = args.line2_highlight.strip()
    bb_hl = draw.textbbox((0, 0), hl, font=f_line2)
    wb, hb = bb_hl[2] - bb_hl[0], bb_hl[3] - bb_hl[1]
    hl_pad_x, hl_pad_y = 46, 26
    hl_w, hl_h = wb + hl_pad_x * 2, hb + hl_pad_y * 2
    hy0 = y1_top + h1 + 28
    hy1 = hy0 + hl_h

    if prefix:
        ba = draw.textbbox((0, 0), prefix, font=f_line2)
        wa, ha = ba[2] - ba[0], ba[3] - ba[1]
        gap = 36
        start_x = (WORK_W - (wa + gap + hl_w)) // 2
        hx0 = start_x + wa + gap
        xa = start_x - ba[0]
        ya = hy0 + (hl_h - ha) // 2 - ba[1]
        draw.text((xa + 8, ya + 10), prefix, font=f_line2, fill=(215, 200, 170, 220))
        draw.text((xa, ya), prefix, font=f_line2, fill=(24, 24, 24, 255), stroke_width=10, stroke_fill=(249, 245, 235, 255))
        draw.text((xa, ya), prefix, font=f_line2, fill=(24, 24, 24, 255))
    else:
        hx0 = (WORK_W - hl_w) // 2

    hx1 = hx0 + hl_w
    draw.rounded_rectangle([hx0 + 8, hy0 + 10, hx1 + 8, hy1 + 10], radius=36, fill=(25, 25, 25, 220))
    draw.rounded_rectangle(
        [hx0, hy0, hx1, hy1],
        radius=36,
        fill=(255, 209, 59, 255),
        outline=(25, 25, 25, 255),
        width=8,
    )
    draw.text(
        (hx0 + (hl_w - wb) // 2 - bb_hl[0], hy0 + (hl_h - hb) // 2 - bb_hl[1]),
        hl,
        font=f_line2,
        fill=(24, 24, 24, 255),
    )

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    final_1080 = Image.alpha_composite(img, overlay).convert("RGB").resize((1080, 1920), Image.Resampling.LANCZOS)
    final_1080.save(args.out, "PNG", optimize=True)
    print(f"Saved 9:16 thumbnail: {args.out} ({final_1080.size[0]}x{final_1080.size[1]})")


if __name__ == "__main__":
    main()
