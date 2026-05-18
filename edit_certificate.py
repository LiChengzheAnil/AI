#!/usr/bin/env python3
"""
马拉松成绩证书图片编辑脚本

修改内容：
1. 参赛号码：C03406 → C3406
2. 性别排名（枪声成绩）：64 → 122
3. 性别排名（净计时成绩）：64 → 122

用法：
    python edit_certificate.py <输入图片路径> [输出图片路径]

示例：
    python edit_certificate.py certificate.jpg
    python edit_certificate.py certificate.jpg modified_certificate.jpg

注意：
    脚本会根据图片实际尺寸自动缩放编辑区域坐标。
    如果编辑位置不准确，可以通过 --debug 参数生成标注了坐标网格的调试图片，
    然后手动调整 EDIT_CONFIGS 中的坐标值。
"""

import sys
import os
from PIL import Image, ImageDraw, ImageFont


# ── 编辑区域配置（基于参考尺寸 750x1060）──
# 每项: (区域坐标, 新文字, 字体大小, 文字颜色)
REF_WIDTH = 750
REF_HEIGHT = 1060

EDIT_CONFIGS = [
    {
        "name": "参赛号码 C03406 → C3406",
        "region": (270, 338, 410, 368),
        "text": "C3406",
        "font_size": 22,
        "text_color": (0, 0, 0),
        "align": "left",
        "padding": (5, 3),
    },
    {
        "name": "性别排名-枪声成绩 64 → 122",
        "region": (330, 708, 375, 735),
        "text": "122",
        "font_size": 18,
        "text_color": (0, 0, 0),
        "align": "left",
        "padding": (2, 2),
    },
    {
        "name": "性别排名-净计时成绩 64 → 122",
        "region": (330, 738, 375, 765),
        "text": "122",
        "font_size": 18,
        "text_color": (0, 0, 0),
        "align": "left",
        "padding": (2, 2),
    },
]


def load_font(size):
    font_candidates = [
        "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
        "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in font_candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def sample_background(img, region, margin=2):
    """从区域边缘采样，获取背景颜色"""
    x1, y1, x2, y2 = region
    w, h = img.size
    pixels = []

    for x in range(max(0, x1 - margin), min(w, x2 + margin)):
        for dy in range(margin):
            if 0 <= y1 - dy - 1 < h:
                pixels.append(img.getpixel((x, y1 - dy - 1)))
            if 0 <= y2 + dy < h:
                pixels.append(img.getpixel((x, y2 + dy)))

    for y in range(max(0, y1 - margin), min(h, y2 + margin)):
        for dx in range(margin):
            if 0 <= x1 - dx - 1 < w:
                pixels.append(img.getpixel((x1 - dx - 1, y)))
            if 0 <= x2 + dx < w:
                pixels.append(img.getpixel((x2 + dx, y)))

    if not pixels:
        return (255, 255, 255)

    if isinstance(pixels[0], int):
        pixels.sort()
        return pixels[len(pixels) // 2]

    n = len(pixels)
    channels = list(zip(*pixels))
    return tuple(sorted(ch)[n // 2] for ch in channels)


def scale_region(region, scale_x, scale_y):
    x1, y1, x2, y2 = region
    return (int(x1 * scale_x), int(y1 * scale_y),
            int(x2 * scale_x), int(y2 * scale_y))


def edit_certificate(input_path, output_path=None, debug=False):
    if output_path is None:
        base, ext = os.path.splitext(input_path)
        output_path = f"{base}_modified{ext}"

    img = Image.open(input_path).convert("RGB")
    width, height = img.size
    print(f"图片尺寸: {width} x {height}")

    scale_x = width / REF_WIDTH
    scale_y = height / REF_HEIGHT

    if debug:
        debug_img = img.copy()
        debug_draw = ImageDraw.Draw(debug_img)

    draw = ImageDraw.Draw(img)

    for cfg in EDIT_CONFIGS:
        region = scale_region(cfg["region"], scale_x, scale_y)
        font_size = int(cfg["font_size"] * min(scale_x, scale_y))
        font = load_font(font_size)
        pad_x, pad_y = cfg["padding"]
        pad_x = int(pad_x * scale_x)
        pad_y = int(pad_y * scale_y)

        if debug:
            debug_draw.rectangle(region, outline=(255, 0, 0), width=2)
            debug_font = load_font(12)
            debug_draw.text((region[0], region[1] - 14),
                            cfg["name"], fill=(255, 0, 0), font=debug_font)

        bg_color = sample_background(img, region)
        draw.rectangle(region, fill=bg_color)
        draw.text((region[0] + pad_x, region[1] + pad_y),
                  cfg["text"], fill=cfg["text_color"], font=font)

        print(f"  ✓ {cfg['name']}")

    img.save(output_path, quality=95)
    print(f"\n已保存修改后的图片: {output_path}")

    if debug:
        debug_path = os.path.splitext(output_path)[0] + "_debug.jpg"
        debug_img.save(debug_path, quality=95)
        print(f"已保存调试标注图片: {debug_path}")

    return output_path


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="马拉松成绩证书编辑工具")
    parser.add_argument("input", help="输入图片路径")
    parser.add_argument("output", nargs="?", default=None, help="输出图片路径（可选）")
    parser.add_argument("--debug", action="store_true",
                        help="生成调试图片，显示编辑区域标注")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"错误: 文件不存在 - {args.input}")
        sys.exit(1)

    edit_certificate(args.input, args.output, args.debug)
