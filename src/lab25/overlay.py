"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    xmin, ymin, xmax, ymax = box
    return [
        round(xmin * img_w / 1000),
        round(ymin * img_h / 1000),
        round(xmax * img_w / 1000),
        round(ymax * img_h / 1000),
    ]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as source:
        image = ImageOps.exif_transpose(source).convert("RGB")

    draw = ImageDraw.Draw(image)
    width, height = image.size
    line_width = max(3, round(min(width, height) / 200))
    boxes = [
        norm1000_to_pixels(box, width, height) if box else None
        for box in (gold_box, pred_box)
    ]
    gold_pixels, pred_pixels = boxes
    for pixels, color, label in zip(boxes, (GOLD_COLOR, PRED_COLOR), ("GOLD", "PRED")):
        if pixels is None:
            continue
        x1, y1, x2, y2 = pixels
        bounds = (
            min(x1, width - 1), min(y1, height - 1),
            min(x2, width - 1), min(y2, height - 1),
        )
        # Leave a green band visible when both outlines share the same pixels.
        stroke = 2 * line_width if label == "GOLD" and gold_pixels == pred_pixels else line_width
        draw.rectangle(bounds, outline=color, width=stroke)

    for pixels, color, label in zip(boxes, (GOLD_COLOR, PRED_COLOR), ("GOLD", "PRED")):
        if pixels is None:
            continue
        x1, y1, _, y2 = pixels
        _, _, text_right, text_bottom = draw.textbbox((0, 0), label)
        label_y = y1 - text_bottom - 2 if label == "GOLD" else y2 + 2
        label_x = max(0, min(x1, width - text_right - 1))
        label_y = max(0, min(label_y, height - text_bottom - 1))
        draw.text((label_x, label_y), label, fill=color, stroke_width=1, stroke_fill="black")

    if caption:
        _, _, right, bottom = draw.textbbox((0, 0), caption)
        draw.rectangle((0, 0, right + 8, bottom + 8), fill="black")
        draw.text((4, 4), caption, fill="white")

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(out_path, format="PNG")
    return out_path
