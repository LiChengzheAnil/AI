"""
蚌埠马拉松成绩证书修改脚本

使用方法：
    python3 modify_certificate.py <原始图片路径> [输出图片路径]

修改内容：
    1. 参赛号码：C03406 → C3406
    2. 性别排名：64 → 122（枪声成绩和净计时成绩两处）
"""

import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def find_chinese_font(size=20):
    font_paths = [
        "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
        "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/System/Library/Fonts/PingFang.ttc",
        "C:\\Windows\\Fonts\\msyh.ttc",
    ]
    for fp in font_paths:
        if Path(fp).exists():
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()


def sample_bg_color(img, region, margin=2):
    """Sample background color from the edge pixels of a region."""
    x1, y1, x2, y2 = region
    pixels = []
    for x in range(x1, x2):
        for dy in [0, 1]:
            pixels.append(img.getpixel((x, y1 + dy)))
            pixels.append(img.getpixel((x, y2 - 1 - dy)))
    if pixels:
        r = sum(p[0] for p in pixels) // len(pixels)
        g = sum(p[1] for p in pixels) // len(pixels)
        b = sum(p[2] for p in pixels) // len(pixels)
        return (r, g, b)
    return (255, 255, 255)


def modify_certificate(input_path, output_path=None):
    img = Image.open(input_path)
    w, h = img.size
    print(f"图片尺寸: {w} x {h}")

    scale_x = w / 756
    scale_y = h / 1008

    draw = ImageDraw.Draw(img)

    modifications = [
        {
            "name": "参赛号码 C03406 → C3406",
            "region": (int(175 * scale_x), int(370 * scale_y), int(295 * scale_x), int(400 * scale_y)),
            "new_text": "C3406",
            "font_size": int(18 * scale_y),
            "color": (34, 34, 34),
        },
        {
            "name": "性别排名-枪声成绩 64 → 122",
            "region": (int(148 * scale_x), int(600 * scale_y), int(200 * scale_x), int(630 * scale_y)),
            "new_text": "122",
            "font_size": int(18 * scale_y),
            "color": (34, 34, 34),
        },
        {
            "name": "性别排名-净计时成绩 64 → 122",
            "region": (int(148 * scale_x), int(630 * scale_y), int(200 * scale_x), int(660 * scale_y)),
            "new_text": "122",
            "font_size": int(18 * scale_y),
            "color": (34, 34, 34),
        },
    ]

    for mod in modifications:
        region = mod["region"]
        bg_color = sample_bg_color(img, region)
        draw.rectangle(region, fill=bg_color)

        font = find_chinese_font(mod["font_size"])
        bbox = draw.textbbox((0, 0), mod["new_text"], font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]

        rx1, ry1, rx2, ry2 = region
        tx = rx1 + (rx2 - rx1 - tw) // 2
        ty = ry1 + (ry2 - ry1 - th) // 2

        draw.text((tx, ty), mod["new_text"], fill=mod["color"], font=font)
        print(f"  ✓ {mod['name']}")

    if output_path is None:
        p = Path(input_path)
        output_path = str(p.parent / f"{p.stem}_modified{p.suffix}")

    img.save(output_path, quality=95)
    print(f"\n修改后的图片已保存至: {output_path}")
    return output_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        print("提示：请提供原始证书图片路径作为参数")
        print("示例：python3 modify_certificate.py certificate_original.jpg")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    if not Path(input_file).exists():
        print(f"错误：找不到文件 {input_file}")
        sys.exit(1)

    modify_certificate(input_file, output_file)
