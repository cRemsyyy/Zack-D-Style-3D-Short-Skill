from PIL import Image, ImageDraw, ImageFont
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "images")
os.makedirs(OUT, exist_ok=True)
FONTS = "/data/user/0/ai.antigem/files/home/projects/docu-engine/true-crime-documentry-skill-build/entire-history-studio/assets/fonts"
REG = ImageFont.truetype(os.path.join(FONTS, "Inter-SemiBold.otf"), 26)
MID = ImageFont.truetype(os.path.join(FONTS, "Inter-SemiBold.otf"), 34)
BIG = ImageFont.truetype(os.path.join(FONTS, "Inter-ExtraBold.otf"), 58)
MONO = ImageFont.truetype(os.path.join(FONTS, "IBMPlexMono-Medium.ttf"), 24)

BG = "#0E1420"
PANEL = "#182234"
LINE = "#4FD8FF"
ACC = "#FFB347"
WHITE = "#F4F7FF"
MUTED = "#9FB0C8"
RED = "#FF5C6C"
GREY = "#66768E"


def base(w, h, title, sub):
    im = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(im)
    d.text((60, 36), title, font=BIG, fill=WHITE)
    d.text((62, 108), sub, font=REG, fill=MUTED)
    return im, d


def arrow(d, x1, y1, x2, y2):
    d.line((x1, y1, x2, y2), fill=ACC, width=5)
    d.polygon([(x2, y2), (x2 - 14, y2 - 8), (x2 - 14, y2 + 8)], fill=ACC)


def pipeline():
    im, d = base(1600, 620, "BEGINNER 3D SHORT • THE PATH", "One question in. One 1080x1920 MP4 out.")
    steps = [
        ("1", "QUESTION", "One everyday\n'why' or 'how'"),
        ("2", "FACTS", "Two independent\nreports. No guesses."),
        ("3", "SCRIPT", "90-120 words.\nRead it aloud."),
        ("4", "BLENDER", "A plane, boxes,\na phone, one camera."),
        ("5", "KEYS", "Frame 33 start.\n45 touch. 60 stop."),
        ("6", "EDIT", "Voice + captions\n+ quiet SFX."),
        ("7", "MP4", "H.264 + AAC.\nCheck on a phone."),
    ]
    x0, y0, bw, bh, gap = 50, 200, 195, 250, 18
    for i, (num, title, body) in enumerate(steps):
        x = x0 + i * (bw + gap)
        y = y0 + (i % 2) * 18
        d.rounded_rectangle((x, y, x + bw, y + bh), radius=18, fill=PANEL, outline=LINE, width=3)
        d.ellipse((x + 14, y + 14, x + 54, y + 54), fill=ACC)
        d.text((x + 25, y + 18), num, font=REG, fill=BG)
        d.text((x + 16, y + 72), title, font=MID, fill=WHITE)
        for j, line in enumerate(body.split("\n")):
            d.text((x + 16, y + 130 + j * 30), line, font=REG, fill=MUTED)
        if i < len(steps) - 1:
            arrow(d, x + bw + 2, y + bh // 2, x + bw + gap - 2, y + bh // 2)
    d.text((62, 528), "The skill teaches each step. You approve before anything renders.", font=MONO, fill=ACC)
    im.save(os.path.join(OUT, "pipeline.png"))


def blender_ui():
    im, d = base(1600, 900, "BLENDER • WHERE TO CLICK", "Four windows you need. Nothing else for the first shot.")
    d.rounded_rectangle((60, 170, 1080, 700), radius=14, fill=PANEL, outline=LINE, width=3)
    d.text((90, 196), "3D VIEWPORT  —  build and look at the scene", font=MID, fill=WHITE)
    d.rectangle((360, 300, 720, 560), outline=GREY, width=2)
    d.text((420, 420), "PHONE", font=REG, fill=RED)
    d.text((90, 640), "Numpad 0 = camera view   •   Space = play", font=MONO, fill=MUTED)

    d.rounded_rectangle((1110, 170, 1540, 400), radius=14, fill=PANEL, outline=LINE, width=3)
    d.text((1136, 190), "OUTLINER", font=MID, fill=WHITE)
    for i, name in enumerate(["Camera", "Light", "Phone", "Left", "Right", "Shelf"]):
        d.text((1140, 248 + i * 24), "-  " + name, font=REG, fill=MUTED)

    d.rounded_rectangle((1110, 425, 1540, 700), radius=14, fill=PANEL, outline=LINE, width=3)
    d.text((1136, 446), "PROPERTIES", font=MID, fill=WHITE)
    for i, name in enumerate(["Output: 1080x1920, 30 fps", "Material: Base Color = red", "Camera: Orthographic 1.22", "Light: 65 W"]):
        d.text((1136, 506 + i * 34), name, font=REG, fill=MUTED)

    d.rounded_rectangle((60, 730, 1540, 860), radius=14, fill=PANEL, outline=ACC, width=3)
    d.text((90, 750), "TIMELINE", font=MID, fill=WHITE)
    for x, label in [(270, "1"), (620, "33"), (950, "45"), (1260, "60")]:
        d.line((x, 810, x, 836), fill=ACC, width=4)
        d.text((x - 12, 772), label, font=REG, fill=WHITE)
    d.line((270, 824, 1260, 824), fill=MUTED, width=2)
    im.save(os.path.join(OUT, "blender-ui.png"))


def phone_scene():
    im, d = base(1600, 900, "THE 2-SECOND PRACTICE SHOT", "Front view. Metres. One phone, two blocks, one shelf.")
    floor_y = 720
    d.rectangle((180, floor_y, 1420, floor_y + 60), fill=GREY)
    # shelf
    d.rounded_rectangle((640, 670, 960, 720), radius=6, fill=ACC, outline=WHITE, width=3)
    d.text((752, 682), "SHELF 0.25 x 0.15 x 0.10", font=REG, fill=BG)
    # blocks
    d.rounded_rectangle((400, 384, 600, 670), radius=6, fill=GREY, outline=WHITE, width=3)
    d.rounded_rectangle((1000, 384, 1200, 670), radius=6, fill=GREY, outline=WHITE, width=3)
    d.text((424, 520), "LEFT", font=MID, fill=WHITE)
    d.text((1044, 520), "RIGHT", font=MID, fill=WHITE)
    # phone
    d.rounded_rectangle((750, 300, 850, 670), radius=14, fill=RED, outline=WHITE, width=4)
    d.rounded_rectangle((762, 330, 838, 640), radius=6, fill="#20293A")
    d.text((700, 210), "PHONE", font=MID, fill=WHITE)
    d.text((700, 250), "0.075 x 0.010 x 0.150", font=REG, fill=MUTED)
    # dimension arrows
    arrow(d, 850, 270, 1000, 270)
    d.text((858, 228), "gap is wide enough", font=REG, fill=ACC)
    d.line((640, 756, 960, 756), fill=LINE, width=3)
    d.text((690, 772), "top of shelf = 0.10 m", font=REG, fill=LINE)
    d.text((120, 812), "Phone centre at frame 45 = 0.10 + 0.075 = 0.175 m", font=MONO, fill=ACC)
    im.save(os.path.join(OUT, "phone-scene.png"))


def timing():
    im, d = base(1600, 700, "FRAMES, NOT FEELINGS", "30 fps. Two seconds. Four moments to check.")
    y = 360
    d.line((120, y, 1480, y), fill=GREY, width=4)
    marks = [(180, "1", "phone high"), (700, "33", "still high"), (1040, "45", "bottom touches shelf"), (1380, "60", "same place, full stop")]
    for x, f, label in marks:
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=ACC)
        d.line((x, y + 20, x, y + 60), fill=ACC, width=3)
        d.text((x - 24, y + 72), "frame " + f, font=REG, fill=WHITE)
        d.text((x - 90, y + 110), label, font=REG, fill=MUTED)
    d.text((120, 150), "Before 33: hold at Z = 0.9598", font=MID, fill=LINE)
    d.text((120, 210), "33 -> 45: fall with gravity. Graph Editor -> T -> Linear", font=MID, fill=WHITE)
    d.text((120, 560), "After 45: hold at Z = 0.175. No bounce.", font=MID, fill=RED)
    d.text((120, 620), "centre Z = 0.9598 - 4.905 x ((frame - 33)/30)^2", font=MONO, fill=MUTED)
    im.save(os.path.join(OUT, "timing.png"))


def style():
    im, d = base(1600, 820, "THE ZACK D. FILMS LOOK", "A style to study, not a person or channel to copy.")
    cards = [
        ("DAILY QUESTION", "Why is that\nthere?"),
        ("ONE ANSWER", "One thing you\ncan see."),
        ("3D PEOPLE", "Clear faces,\nsimple shapes."),
        ("MOVING CAMERA", "Push in. Pull\nback. Few cuts."),
        ("CALM VOICE", "~3 words a\nsecond. No intro."),
        ("HARD PAYOFF", "End on the\nfact. No outro."),
    ]
    for i, (title, body) in enumerate(cards):
        x = 60 + (i % 3) * 500
        y = 180 + (i // 3) * 290
        d.rounded_rectangle((x, y, x + 460, y + 250), radius=18, fill=PANEL, outline=LINE, width=3)
        d.ellipse((x + 24, y + 24, x + 66, y + 66), fill=ACC)
        d.text((x + 36, y + 29), "OK", font=REG, fill=BG)
        d.text((x + 28, y + 90), title, font=MID, fill=WHITE)
        for j, line in enumerate(body.split("\n")):
            d.text((x + 28, y + 148 + j * 30), line, font=REG, fill=MUTED)
    d.text((62, 776), "Study the pattern. Make your own facts, characters and shots.", font=MONO, fill=ACC)
    im.save(os.path.join(OUT, "style.png"))


pipeline()
blender_ui()
phone_scene()
timing()
style()
print("images done")
