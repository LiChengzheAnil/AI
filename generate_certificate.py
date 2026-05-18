from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


WIDTH = 750
HEIGHT = 1000

BLUE = "#004AA8"
BLUE_LIGHT = "#0D67D4"
GOLD = "#F2C14E"
WHITE = "#FFFFFF"
LIGHT_GRAY = "#F3F4F6"
MID_GRAY = "#D1D5DB"
DARK = "#222222"
RED = "#C84A3E"


def load_font(size: int, bold: bool = False):
    candidates = [
        "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
        "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def text_box(draw: ImageDraw.ImageDraw, xy, text, font, fill, anchor="la", stroke_width=0):
    draw.text(xy, text, font=font, fill=fill, anchor=anchor, stroke_width=stroke_width)


def line(draw: ImageDraw.ImageDraw, points, fill=MID_GRAY, width=2):
    draw.line(points, fill=fill, width=width)


def rounded_panel(draw: ImageDraw.ImageDraw, box, radius=18, fill=WHITE, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_badges(draw: ImageDraw.ImageDraw):
    badge_specs = [
        ((58, 44), "#F6F3E8", "#A97F1F", "CAAA"),
        ((132, 46), "#DA3B3B", "#FFFFFF", "CHINA"),
        ((214, 46), "#0C7ACB", "#FFFFFF", "RUN"),
        ((598, 46), "#0C7ACB", "#FFFFFF", "JX"),
        ((661, 46), "#27A7A0", "#FFFFFF", "ECO"),
        ((719, 46), "#D6A314", "#FFFFFF", "GAMES"),
    ]
    font = load_font(11)
    for (x, y), fill, text_fill, label in badge_specs:
        box = (x - 22, y - 16, x + 22, y + 16)
        draw.ellipse(box, fill=fill)
        text_box(draw, (x, y), label, font, text_fill, anchor="mm")


def draw_background(draw: ImageDraw.ImageDraw):
    for y in range(HEIGHT):
        ratio = y / HEIGHT
        r1, g1, b1 = (0, 68, 160)
        r2, g2, b2 = (7, 95, 196)
        color = (
            int(r1 + (r2 - r1) * ratio),
            int(g1 + (g2 - g1) * ratio),
            int(b1 + (b2 - b1) * ratio),
        )
        draw.line((0, y, WIDTH, y), fill=color)

    draw_badges(draw)

    title_gold = load_font(22)
    title_white = load_font(28)
    subtitle_white = load_font(13)
    title_marathon = load_font(36)
    date_font = load_font(26)

    text_box(draw, (375, 88), "淮河明珠  智造之城", title_gold, GOLD, anchor="mm")
    text_box(draw, (375, 156), "“奔跑江淮”城市马拉松赛（蚌埠站）", title_white, WHITE, anchor="mm")
    text_box(draw, (332, 214), "中国体育彩票", title_marathon, WHITE, anchor="mm")
    text_box(draw, (503, 214), "2025", load_font(42), WHITE, anchor="mm")
    text_box(draw, (603, 214), "蚌埠马拉松", load_font(40), GOLD, anchor="mm")
    text_box(draw, (375, 249), "BENGBU MARATHON", subtitle_white, WHITE, anchor="mm")
    text_box(draw, (670, 237), "11.2", date_font, WHITE, anchor="mm")

    # Decorative wave area at the bottom.
    draw.pieslice((-80, 892, 210, 1110), 200, 350, fill="#50C0EE")
    draw.pieslice((80, 920, 380, 1100), 190, 340, fill="#1687E0")
    draw.pieslice((250, 930, 540, 1120), 195, 350, fill="#1D6ED8")
    draw.rectangle((0, 905, WIDTH, HEIGHT), fill=(8, 85, 182))
    draw.arc((18, 872, 200, 1040), 210, 338, fill="#E8FDFF", width=5)
    draw.arc((42, 890, 176, 1028), 215, 340, fill="#B6F4FF", width=4)
    draw.arc((112, 908, 228, 1032), 205, 334, fill="#FFFFFF", width=3)
    for x in (335, 376, 418):
        draw.rounded_rectangle((x, 940, x + 56, 947), radius=3, fill="#42C5FF")
    draw.rounded_rectangle((334, 956, 471, 962), radius=3, fill="#4CD0FF")
    draw.rounded_rectangle((350, 972, 444, 978), radius=3, fill="#3BC2FF")

    for x, y, w, h in ((575, 891, 44, 96), (625, 865, 58, 124), (689, 850, 24, 138)):
        draw.rounded_rectangle((x, y, x + w, y + h), radius=8, outline="#41F0D0", width=3)
        draw.line((x + w / 2, y, x + w / 2, y + h), fill="#41F0D0", width=2)
    draw.ellipse((538, 900, 596, 926), outline="#55FFD7", width=3)
    draw.arc((514, 881, 603, 938), 10, 170, fill="#55FFD7", width=2)


def draw_main_panel(draw: ImageDraw.ImageDraw):
    rounded_panel(draw, (40, 225, 710, 831), radius=28, fill=WHITE)
    title_cn = load_font(34)
    title_en = load_font(14)
    text_box(draw, (375, 288), "成绩证书", title_cn, BLUE, anchor="mm")
    text_box(draw, (375, 323), "CERTIFICATE OF ACHIEVEMENT", title_en, BLUE, anchor="mm")

    left_x1, left_x2 = 85, 355
    y = 360
    label_font = load_font(16)
    value_font = load_font(23)
    small_en = load_font(12)
    items = [
        ("姓名", "NAME", "黎诚哲"),
        ("比赛项目", "EVENT", "马拉松"),
        ("参赛号码", "BIB NO.", "C3406"),
        ("性别", "GENDER", "女"),
        ("枪声成绩", "GUN TIME", "5:13:32"),
        ("净计时成绩", "NET TIME", "5:13:11"),
        ("名次", "POSITION", "538"),
    ]
    for cn, en, value in items:
        text_box(draw, (left_x1, y), cn, label_font, DARK, anchor="la")
        text_box(draw, (left_x1, y + 26), en, small_en, "#6B7280", anchor="la")
        text_box(draw, (left_x1 + 125, y + 10), value, value_font, "#444444", anchor="la")
        line(draw, (left_x1, y + 42, left_x2, y + 42), width=2)
        y += 64

    # Gender place block.
    block_top = 747
    text_box(draw, (left_x1 + 6, block_top), "性别排名", load_font(18), DARK, anchor="la")
    text_box(draw, (left_x1 + 6, block_top + 26), "GENDER PLACE", small_en, "#6B7280", anchor="la")
    text_box(draw, (left_x1 + 124, block_top + 1), "枪声成绩：", label_font, DARK, anchor="la")
    text_box(draw, (left_x1 + 204, block_top + 2), "122", load_font(20), "#444444", anchor="la")
    text_box(draw, (left_x1 + 252, block_top + 3), "名", label_font, DARK, anchor="la")
    line(draw, (left_x1 + 204, block_top + 23, left_x1 + 262, block_top + 23), width=1)
    text_box(draw, (left_x1 + 124, block_top + 32), "GUN TIME", small_en, "#6B7280", anchor="la")

    text_box(draw, (left_x1 + 124, block_top + 61), "净计时成绩：", label_font, DARK, anchor="la")
    text_box(draw, (left_x1 + 216, block_top + 62), "122", load_font(20), "#444444", anchor="la")
    text_box(draw, (left_x1 + 264, block_top + 63), "名", label_font, DARK, anchor="la")
    line(draw, (left_x1 + 216, block_top + 83, left_x1 + 274, block_top + 83), width=1)
    text_box(draw, (left_x1 + 124, block_top + 92), "NET TIME", small_en, "#6B7280", anchor="la")

    # Right split time table.
    col_x = [390, 502, 612, 695]
    table_top = 355
    text_box(draw, (525, 354), "分段成绩 (净计时)", load_font(18), DARK, anchor="mm")
    text_box(draw, (525, 380), "分段点", small_en, "#6B7280", anchor="mm")
    text_box(draw, (525, 397), "POINT", small_en, "#6B7280", anchor="mm")
    text_box(draw, (592, 380), "分段成绩", small_en, "#6B7280", anchor="mm")
    text_box(draw, (592, 397), "SPLIT TIME", small_en, "#6B7280", anchor="mm")
    text_box(draw, (660, 380), "每5km用时", small_en, "#6B7280", anchor="mm")
    text_box(draw, (660, 397), "LAP TIME", small_en, "#6B7280", anchor="mm")

    rows = [
        ("05km", "0:29:16", "0:29:16"),
        ("10km", "0:59:46", "0:30:30"),
        ("15km", "1:31:56", "0:32:10"),
        ("20km", "2:06:39", "0:34:43"),
        ("25km", "2:46:13", "0:39:34"),
        ("30km", "3:25:36", "0:39:23"),
        ("35km", "4:07:05", "0:41:29"),
        ("40km", "4:57:13", "0:50:08"),
        ("终点", "5:13:11", ""),
    ]
    row_y = 433
    row_font = load_font(18)
    for point, split_time, lap_time in rows:
        text_box(draw, (400, row_y), point, row_font, "#4B5563", anchor="la")
        text_box(draw, (548, row_y), split_time, load_font(21), "#444444", anchor="mm")
        text_box(draw, (654, row_y), lap_time, load_font(21), "#444444", anchor="mm")
        line(draw, (473, row_y + 26, 691, row_y + 26), width=1)
        row_y += 39

    summary_y = 710
    text_box(draw, (385, summary_y), "半程净时", label_font, DARK, anchor="la")
    text_box(draw, (385, summary_y + 23), "HALF NET TIME", small_en, "#6B7280", anchor="la")
    text_box(draw, (476, summary_y + 1), "2:15:30", load_font(21), "#444444", anchor="la")

    text_box(draw, (557, summary_y), "半程枪时", label_font, DARK, anchor="la")
    text_box(draw, (557, summary_y + 23), "HALF GUN TIME", small_en, "#6B7280", anchor="la")
    text_box(draw, (646, summary_y + 1), "2:15:51", load_font(21), "#444444", anchor="la")
    line(draw, (452, summary_y + 26, 525, summary_y + 26), width=1)
    line(draw, (633, summary_y + 26, 706, summary_y + 26), width=1)

    overall_y = 785
    text_box(draw, (385, overall_y), "全部选手排名", label_font, DARK, anchor="la")
    text_box(draw, (385, overall_y + 24), "OVERALL PLACE", small_en, "#6B7280", anchor="la")

    text_box(draw, (507, overall_y), "枪声成绩：", label_font, DARK, anchor="la")
    text_box(draw, (585, overall_y + 1), "538", load_font(21), "#444444", anchor="la")
    text_box(draw, (635, overall_y + 2), "名", label_font, DARK, anchor="la")
    line(draw, (586, overall_y + 24, 626, overall_y + 24), width=1)
    text_box(draw, (507, overall_y + 25), "GUN TIME", small_en, "#6B7280", anchor="la")

    text_box(draw, (507, overall_y + 56), "净计时成绩：", label_font, DARK, anchor="la")
    text_box(draw, (602, overall_y + 57), "538", load_font(21), "#444444", anchor="la")
    text_box(draw, (652, overall_y + 58), "名", label_font, DARK, anchor="la")
    line(draw, (603, overall_y + 80, 643, overall_y + 80), width=1)
    text_box(draw, (507, overall_y + 81), "NET TIME", small_en, "#6B7280", anchor="la")

    text_box(draw, (92, 804), "赛事总管：", label_font, DARK, anchor="la")
    text_box(draw, (160, 810), "彭文珍", load_font(30), "#111111", anchor="la")
    draw.arc((126, 795, 270, 855), 200, 350, fill="#111111", width=2)

    # Red seal approximation.
    draw.ellipse((380, 708, 502, 830), outline=RED, width=3)
    text_box(draw, (441, 758), "组委会", load_font(20), RED, anchor="mm")
    text_box(draw, (441, 724), "蚌埠", load_font(18), RED, anchor="mm")
    text_box(draw, (441, 792), "赛事", load_font(18), RED, anchor="mm")
    text_box(draw, (441, 758), "★", load_font(30), RED, anchor="mm")
    draw.arc((389, 717, 493, 822), 210, 330, fill=RED, width=2)
    draw.arc((389, 717, 493, 822), 30, 150, fill=RED, width=2)


def draw_sponsor_bar(draw: ImageDraw.ImageDraw):
    bar_top = 845
    rounded_panel(draw, (300, bar_top, 451, bar_top + 38), radius=3, fill=WHITE)
    text_box(draw, (375, bar_top + 19), "国缘", load_font(22), RED, anchor="mm")

    start_x = 128
    y = 894
    labels = [
        "冠名", "战略伙伴", "官方指定", "官方赞助", "金融合作银行", "合作保险",
        "奔跑服务", "饮用水", "能量补给", "通讯", "汽车", "运动健康",
    ]
    box_w = 38
    gap = 6
    font = load_font(10)
    for i, label in enumerate(labels):
        x = start_x + i * (box_w + gap)
        if x + box_w > WIDTH - 40:
            break
        rounded_panel(draw, (x, y, x + box_w, y + 22), radius=3, fill=WHITE)
        text_box(draw, (x + box_w / 2, y + 11), label, font, BLUE, anchor="mm")


def build_image():
    image = Image.new("RGB", (WIDTH, HEIGHT), BLUE)
    draw = ImageDraw.Draw(image)
    draw_background(draw)
    draw_main_panel(draw)
    draw_sponsor_bar(draw)
    return image


def main():
    output_path = Path("certificate_edited.png")
    image = build_image()
    image.save(output_path, quality=95)
    print(f"Saved {output_path}")


if __name__ == "__main__":
    main()
