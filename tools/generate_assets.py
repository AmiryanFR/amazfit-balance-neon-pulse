#!/usr/bin/env python3
"""
Asset Generator for Amazfit Balance (480x480) Watch Face: "NEON PULSE"
Minimalist Elegant AMOLED Black + Sport Neon Cyan (#00F0FF) & Emerald (#00E676).
Generates native 480x480 Zepp OS assets with 4x supersampling for razor-sharp anti-aliasing,
RGB565-safe neutral grays (R=G=B), and <10% OPR Always-On Display (AOD) outline digits.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT_DIR = "/home/antigravity/amazfit-balance-neon-minimal/assets/480x480-amazfit-balance"
PREVIEW_DIR = "/home/antigravity/amazfit-balance-neon-minimal/previews"
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(PREVIEW_DIR, exist_ok=True)

# Fonts
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

# Palette (RGB565-safe neutral grays: R == G == B)
BLACK = (0, 0, 0, 255)
TRANSPARENT = (0, 0, 0, 0)
WHITE = (255, 255, 255, 255)
GRAY_TRACK = (28, 28, 28, 255)       # #1C1C1C
GRAY_TICK_MINOR = (42, 42, 42, 255)  # #2A2A2A
GRAY_TICK_MAJOR = (78, 78, 78, 255)  # #4E4E4E
GRAY_MUTED = (140, 140, 140, 255)    # #8C8C8C
GRAY_AOD = (156, 156, 156, 255)      # #9C9C9C

NEON_CYAN = (0, 240, 255, 255)       # #00F0FF
NEON_CYAN_AOD = (0, 180, 196, 255)   # #00B4C4
NEON_GREEN = (0, 230, 118, 255)      # #00E676
NEON_CORAL = (255, 59, 92, 255)      # #FF3B5C

SS = 4  # 4x supersampling


def draw_rounded_arc(draw, cx, cy, r, width, start_deg, end_deg, color):
    """Draw a smooth arc with rounded endcaps (0 deg = 12 o'clock, clockwise)."""
    # PIL arc angles: 0 is 3 o'clock, clockwise. So pil_deg = deg - 90.
    bbox = [cx - r, cy - r, cx + r, cy + r]
    draw.arc(bbox, start=start_deg - 90, end=end_deg - 90, fill=color, width=width)
    # Rounded endcaps
    cap_r = width / 2.0
    for deg in (start_deg, end_deg):
        rad = math.radians(deg - 90)
        ex = cx + (r - width / 2.0) * math.cos(rad)
        ey = cy + (r - width / 2.0) * math.sin(rad)
        draw.ellipse([ex - cap_r, ey - cap_r, ex + cap_r, ey + cap_r], fill=color)


def generate_background():
    """Generate 480x480 AMOLED pure-black minimalist background with subtle bezel & tracks."""
    size = 480 * SS
    cx = cy = size // 2
    img = Image.new("RGBA", (size, size), BLACK)
    draw = ImageDraw.Draw(img)

    # Outer subtle bezel ring (safe area: r=234 -> 6px margin inside 240px radius)
    r_bezel = 234 * SS
    draw.ellipse(
        [cx - r_bezel, cy - r_bezel, cx + r_bezel, cy + r_bezel],
        outline=(24, 24, 24, 255),
        width=1 * SS,
    )

    # Dual perimeter arc tracks (radius 224, width 8)
    # Left arc (Battery): 212 deg to 328 deg (clockwise from 12 o'clock -> bottom-left to top-left)
    # Right arc (Steps): 32 deg to 148 deg (top-right to bottom-right)
    r_arc = 226 * SS
    w_arc = 7 * SS
    draw_rounded_arc(draw, cx, cy, r_arc, w_arc, 212, 328, GRAY_TRACK)
    draw_rounded_arc(draw, cx, cy, r_arc, w_arc, 32, 148, GRAY_TRACK)

    # Subtle 60-minute precision tick ring inside arcs
    r_outer_tick = 211 * SS
    for i in range(60):
        deg = i * 6
        rad = math.radians(deg - 90)
        is_major = (i % 5 == 0)
        is_cardinal = (i % 15 == 0)
        if is_cardinal:
            r_in = 200 * SS
            col = (108, 108, 108, 255)
            w = 2 * SS
        elif is_major:
            r_in = 204 * SS
            col = GRAY_TICK_MAJOR
            w = int(1.5 * SS)
        else:
            r_in = 207 * SS
            col = GRAY_TICK_MINOR
            w = 1 * SS
        x0 = cx + r_in * math.cos(rad)
        y0 = cy + r_in * math.sin(rad)
        x1 = cx + r_outer_tick * math.cos(rad)
        y1 = cy + r_outer_tick * math.sin(rad)
        draw.line([(x0, y0), (x1, y1)], fill=col, width=w)

    # Subtle neon-gradient horizontal divider line at y = 296 (composited for smooth alpha fade)
    ov = Image.new("RGBA", (size, size), TRANSPARENT)
    ovd = ImageDraw.Draw(ov)
    div_y = 296 * SS
    div_half_w = 134 * SS
    for dx in range(-div_half_w, div_half_w + 1):
        t = (dx + div_half_w) / (2.0 * div_half_w)  # 0..1
        fade = math.sin(t * math.pi) ** 1.8
        r = 0
        g = int(240 * (1 - t) + 230 * t)
        b = int(255 * (1 - t) + 118 * t)
        a = int(170 * fade)
        if a > 2:
            ovd.line(
                [(cx + dx, div_y - SS // 2), (cx + dx, div_y + SS // 2)],
                fill=(r, g, b, a),
                width=1,
            )

    # Subtle vertical separators between the 3 bottom metric columns (y=322..388)
    for sx in (176 * SS, 304 * SS):
        for dy in range(322 * SS, 388 * SS):
            t = (dy - 322 * SS) / (66.0 * SS)
            fade = math.sin(t * math.pi) ** 1.5
            a = int(65 * fade)
            if a > 1:
                ovd.line([(sx, dy), (sx + SS - 1, dy)], fill=(120, 120, 120, a), width=1)

    # Subtle micro-labels under the 3 bottom metric columns (y=386)
    lbl_font = ImageFont.truetype(FONT_BOLD, int(11 * SS))
    for lx, txt in [(132 * SS, "BPM"), (240 * SS, "STEPS"), (348 * SS, "BATT")]:
        lb = ovd.textbbox((0, 0), txt, font=lbl_font)
        lw = lb[2] - lb[0]
        ovd.text((lx - lw / 2.0 - lb[0], 386 * SS), txt, font=lbl_font, fill=(104, 104, 104, 255))

    img = Image.alpha_composite(img, ov)

    # Resize down with LANCZOS for crisp 480x480 output
    out = img.resize((480, 480), Image.Resampling.LANCZOS)
    out.save(os.path.join(OUT_DIR, "bg.png"), "PNG")
    return out


def render_hero_digit(char, color, glow_color=None, outline_only=False, width=62, height=104):
    """Render a crisp, modern geometric hero digit for HH:MM."""
    w_ss, h_ss = width * SS, height * SS
    img = Image.new("RGBA", (w_ss, h_ss), TRANSPARENT)
    font = ImageFont.truetype(FONT_BOLD, int(88 * SS))

    # Measure text bbox
    tmp = ImageDraw.Draw(img)
    bbox = tmp.textbbox((0, 0), char, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (w_ss - tw) / 2.0 - bbox[0]
    ty = (h_ss - th) / 2.0 - bbox[1]

    if outline_only:
        # Hollow stroke digit for AOD (<10% OPR)
        draw = ImageDraw.Draw(img)
        draw.text(
            (tx, ty),
            char,
            font=font,
            fill=(0, 0, 0, 0),
            stroke_width=int(2.4 * SS),
            stroke_fill=color,
        )
    else:
        if glow_color:
            glow_layer = Image.new("RGBA", (w_ss, h_ss), TRANSPARENT)
            gdraw = ImageDraw.Draw(glow_layer)
            gdraw.text((tx, ty), char, font=font, fill=glow_color)
            glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(radius=4.5 * SS))
            # Soften glow alpha
            r, g, b, a = glow_layer.split()
            a = a.point(lambda p: int(p * 0.42))
            glow_layer = Image.merge("RGBA", (r, g, b, a))
            img = Image.alpha_composite(img, glow_layer)

        draw = ImageDraw.Draw(img)
        draw.text((tx, ty), char, font=font, fill=color)

    return img.resize((width, height), Image.Resampling.LANCZOS)


def generate_hero_digits():
    """Generate HH (white), MM (neon cyan), colon (neon emerald), and AOD outline digits."""
    for d in range(10):
        ch = str(d)
        # Normal Hours (crisp white)
        h_img = render_hero_digit(ch, WHITE, glow_color=(255, 255, 255, 160))
        h_img.save(os.path.join(OUT_DIR, f"time_h_{d}.png"), "PNG")

        # Normal Minutes (neon cyan with subtle AMOLED glow)
        m_img = render_hero_digit(ch, NEON_CYAN, glow_color=NEON_CYAN)
        m_img.save(os.path.join(OUT_DIR, f"time_m_{d}.png"), "PNG")

        # AOD Hours (outline silver)
        ah_img = render_hero_digit(ch, GRAY_AOD, outline_only=True)
        ah_img.save(os.path.join(OUT_DIR, f"aod_h_{d}.png"), "PNG")

        # AOD Minutes (outline muted cyan)
        am_img = render_hero_digit(ch, NEON_CYAN_AOD, outline_only=True)
        am_img.save(os.path.join(OUT_DIR, f"aod_m_{d}.png"), "PNG")

    # Colon (normal: dual neon emerald glowing dots; AOD: hollow tiny circles)
    cw, ch_h = 24, 104
    c_img = Image.new("RGBA", (cw * SS, ch_h * SS), TRANSPARENT)
    glow = Image.new("RGBA", (cw * SS, ch_h * SS), TRANSPARENT)
    gd = ImageDraw.Draw(glow)
    cx = (cw * SS) // 2
    r_dot = int(5.2 * SS)
    for dy in (34 * SS, 70 * SS):
        gd.ellipse([cx - r_dot, dy - r_dot, cx + r_dot, dy + r_dot], fill=NEON_GREEN)
    glow = glow.filter(ImageFilter.GaussianBlur(radius=4 * SS))
    c_img = Image.alpha_composite(c_img, glow)
    cd = ImageDraw.Draw(c_img)
    for dy in (34 * SS, 70 * SS):
        cd.ellipse([cx - r_dot, dy - r_dot, cx + r_dot, dy + r_dot], fill=NEON_GREEN)
    c_img.resize((cw, ch_h), Image.Resampling.LANCZOS).save(
        os.path.join(OUT_DIR, "time_colon.png"), "PNG"
    )

    # AOD colon
    ac_img = Image.new("RGBA", (cw * SS, ch_h * SS), TRANSPARENT)
    acd = ImageDraw.Draw(ac_img)
    for dy in (34 * SS, 70 * SS):
        acd.ellipse(
            [cx - r_dot, dy - r_dot, cx + r_dot, dy + r_dot],
            outline=NEON_CYAN_AOD,
            width=int(2 * SS),
        )
    ac_img.resize((cw, ch_h), Image.Resampling.LANCZOS).save(
        os.path.join(OUT_DIR, "aod_colon.png"), "PNG"
    )


def render_small_glyph(char, color, width=15, height=24, font_size=21, font_path=FONT_BOLD):
    w_ss, h_ss = width * SS, height * SS
    img = Image.new("RGBA", (w_ss, h_ss), TRANSPARENT)
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(font_path, int(font_size * SS))
    bbox = draw.textbbox((0, 0), char, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (w_ss - tw) / 2.0 - bbox[0]
    ty = (h_ss - th) / 2.0 - bbox[1]
    draw.text((tx, ty), char, font=font, fill=color)
    return img.resize((width, height), Image.Resampling.LANCZOS)


def generate_small_fonts():
    """Generate small metric digits (white & cyan) and weekday sprites."""
    for d in range(10):
        render_small_glyph(str(d), WHITE, width=15, height=24, font_size=20).save(
            os.path.join(OUT_DIR, f"num_w_{d}.png"), "PNG"
        )
        render_small_glyph(str(d), NEON_CYAN, width=14, height=22, font_size=18).save(
            os.path.join(OUT_DIR, f"num_c_{d}.png"), "PNG"
        )
        render_small_glyph(str(d), GRAY_AOD, width=13, height=20, font_size=17, font_path=FONT_REG).save(
            os.path.join(OUT_DIR, f"num_aod_{d}.png"), "PNG"
        )

    # Extra symbols
    for name, ch, w in [
        ("dash", "-", 11),
        ("dot", ".", 8),
        ("slash", "/", 11),
        ("deg", "°", 10),
        ("pct", "%", 18),
    ]:
        render_small_glyph(ch, WHITE, width=w, height=24, font_size=20).save(
            os.path.join(OUT_DIR, f"sym_w_{name}.png"), "PNG"
        )
    render_small_glyph("%", GRAY_AOD, width=16, height=20, font_size=17, font_path=FONT_REG).save(
        os.path.join(OUT_DIR, "sym_aod_pct.png"), "PNG"
    )
    render_small_glyph(".", GRAY_AOD, width=7, height=20, font_size=17, font_path=FONT_REG).save(
        os.path.join(OUT_DIR, "sym_aod_dot.png"), "PNG"
    )

    # Weekday sprites (Zepp OS IMG_WEEK: 0=Mon .. 6=Sun)
    days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    for idx, label in enumerate(days):
        w, h = 68, 24
        img = Image.new("RGBA", (w * SS, h * SS), TRANSPARENT)
        draw = ImageDraw.Draw(img)
        font = ImageFont.truetype(FONT_BOLD, int(19 * SS))
        bbox = draw.textbbox((0, 0), label, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        tx = (w * SS - tw) / 2.0 - bbox[0]
        ty = (h * SS - th) / 2.0 - bbox[1]
        draw.text((tx, ty), label, font=font, fill=NEON_CYAN)
        img.resize((w, h), Image.Resampling.LANCZOS).save(
            os.path.join(OUT_DIR, f"week_{idx}.png"), "PNG"
        )


def generate_icons():
    """Generate crisp minimalist 28x28 neon vector icons for Heart, Steps, Battery, and Weather."""
    def new_canvas(s=28):
        img = Image.new("RGBA", (s * SS, s * SS), TRANSPARENT)
        return img, ImageDraw.Draw(img), s * SS

    # 1. Heart icon (Neon Coral #FF3B5C)
    img, d, S = new_canvas(28)
    # Draw clean minimalist heart
    pts = []
    for t_deg in range(0, 360, 4):
        t = math.radians(t_deg)
        x = 16 * (math.sin(t) ** 3)
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        px = S / 2 + x * (S / 42.0)
        py = S / 2 + y * (S / 42.0) - S * 0.03
        pts.append((px, py))
    d.polygon(pts, fill=NEON_CORAL)
    img.resize((28, 28), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "icon_hr.png"), "PNG")

    # 2. Steps / Footsteps icon (Neon Cyan #00F0FF)
    img, d, S = new_canvas(28)
    # Left shoe print
    d.ellipse([S * 0.18, S * 0.14, S * 0.44, S * 0.50], fill=NEON_CYAN)
    d.ellipse([S * 0.22, S * 0.56, S * 0.42, S * 0.74], fill=NEON_CYAN)
    # Right shoe print (offset lower)
    d.ellipse([S * 0.56, S * 0.28, S * 0.82, S * 0.64], fill=NEON_CYAN)
    d.ellipse([S * 0.58, S * 0.70, S * 0.78, S * 0.88], fill=NEON_CYAN)
    img.resize((28, 28), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "icon_steps.png"), "PNG")

    # 3. Battery / Bolt icon (Neon Emerald #00E676)
    img, d, S = new_canvas(28)
    bolt = [
        (S * 0.56, S * 0.10),
        (S * 0.24, S * 0.54),
        (S * 0.48, S * 0.54),
        (S * 0.42, S * 0.90),
        (S * 0.76, S * 0.44),
        (S * 0.52, S * 0.44),
    ]
    d.polygon(bolt, fill=NEON_GREEN)
    img.resize((28, 28), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "icon_batt.png"), "PNG")

    # 4. Weather icons (29 Zepp OS weather condition levels, 32x32)
    # Categories: 0=sunny, 1-2=partly cloudy, 3=cloudy, 4-11=rain/storm, 12-18=snow/sleet, 19-28=fog/wind/misc
    def draw_sun(d, S, cx, cy, r, col=NEON_CYAN):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=int(2.2 * SS))
        for deg in range(0, 360, 45):
            rad = math.radians(deg)
            x0 = cx + (r + 3 * SS) * math.cos(rad)
            y0 = cy + (r + 3 * SS) * math.sin(rad)
            x1 = cx + (r + 6 * SS) * math.cos(rad)
            y1 = cy + (r + 6 * SS) * math.sin(rad)
            d.line([(x0, y0), (x1, y1)], fill=col, width=int(2 * SS))

    def draw_cloud(d, S, y_off=0, col=WHITE):
        d.ellipse([S * 0.18, S * 0.42 + y_off, S * 0.52, S * 0.74 + y_off], fill=col)
        d.ellipse([S * 0.34, S * 0.28 + y_off, S * 0.72, S * 0.66 + y_off], fill=col)
        d.ellipse([S * 0.54, S * 0.44 + y_off, S * 0.84, S * 0.74 + y_off], fill=col)
        d.rectangle([S * 0.32, S * 0.54 + y_off, S * 0.70, S * 0.74 + y_off], fill=col)

    for code in range(29):
        img, d, S = new_canvas(32)
        if code in (0, 26):  # Clear / Sunny
            draw_sun(d, S, S * 0.5, S * 0.5, S * 0.20, NEON_CYAN)
        elif code in (1, 2, 27, 28):  # Partly cloudy
            draw_sun(d, S, S * 0.64, S * 0.34, S * 0.14, NEON_CYAN)
            draw_cloud(d, S, y_off=S * 0.06, col=WHITE)
        elif code in (3, 19, 20, 21, 22, 23, 24, 25):  # Cloudy / Fog / Haze
            draw_cloud(d, S, y_off=-S * 0.04, col=(210, 210, 210, 255))
            if code >= 19:
                for ly in (0.76, 0.86):
                    d.line([(S * 0.22, S * ly), (S * 0.78, S * ly)], fill=NEON_CYAN, width=int(1.8 * SS))
        elif code in (4, 5, 6, 7, 8, 9, 10, 11):  # Rain / Storm
            draw_cloud(d, S, y_off=-S * 0.12, col=WHITE)
            for rx in (0.32, 0.50, 0.68):
                d.line([(S * rx, S * 0.70), (S * (rx - 0.06), S * 0.88)], fill=NEON_CYAN, width=int(2.2 * SS))
            if code in (4, 5, 11):  # Lightning bolt for storm
                d.line([(S * 0.52, S * 0.64), (S * 0.44, S * 0.78), (S * 0.54, S * 0.78), (S * 0.46, S * 0.92)], fill=NEON_GREEN, width=int(2 * SS))
        else:  # Snow / Sleet (12..18)
            draw_cloud(d, S, y_off=-S * 0.12, col=WHITE)
            for sx in (0.30, 0.50, 0.70):
                r_f = 2.4 * SS
                d.ellipse([S * sx - r_f, S * 0.78 - r_f, S * sx + r_f, S * 0.78 + r_f], fill=NEON_CYAN)

        img.resize((32, 32), Image.Resampling.LANCZOS).save(
            os.path.join(OUT_DIR, f"weather_{code}.png"), "PNG"
        )


def composite_preview(bg_img):
    """Render high-res 480x480 normal & AOD previews + 324x324 icon.png for visual verification."""
    # --- NORMAL PREVIEW ---
    p = bg_img.copy()
    # Draw sample Battery arc (86%) and Steps arc (84.5%)
    overlay = Image.new("RGBA", (480 * SS, 480 * SS), TRANSPARENT)
    od = ImageDraw.Draw(overlay)
    cx = cy = 240 * SS
    r_arc = 226 * SS
    w_arc = 7 * SS
    # Battery 86% of 116 deg (from 212 clockwise to 212 + 116*0.86)
    draw_rounded_arc(od, cx, cy, r_arc, w_arc, 212, 212 + int(116 * 0.86), NEON_GREEN)
    # Steps 84.5% of 116 deg (from 148 counter-clockwise -> 148 - 116*0.845 to 148)
    draw_rounded_arc(od, cx, cy, r_arc, w_arc, 148 - int(116 * 0.845), 148, NEON_CYAN)
    p = Image.alpha_composite(p, overlay.resize((480, 480), Image.Resampling.LANCZOS))

    def paste(name, x, y):
        im = Image.open(os.path.join(OUT_DIR, name)).convert("RGBA")
        p.alpha_composite(im, (int(x), int(y)))

    # Top: Weekday + Date ("FRI  18.12")
    paste("week_4.png", 162, 66)
    paste("num_w_1.png", 238, 66)
    paste("num_w_8.png", 253, 66)
    paste("sym_w_dot.png", 268, 66)
    paste("num_w_1.png", 276, 66)
    paste("num_w_2.png", 291, 66)

    # Weather row ("Sunny 22°")
    paste("weather_0.png", 196, 102)
    paste("num_w_2.png", 236, 106)
    paste("num_w_2.png", 251, 106)
    paste("sym_w_deg.png", 267, 106)

    # Hero Time ("10:08") centered at y=162
    paste("time_h_1.png", 100, 162)
    paste("time_h_0.png", 162, 162)
    paste("time_colon.png", 228, 162)
    paste("time_m_0.png", 256, 162)
    paste("time_m_8.png", 318, 162)

    # Seconds ("42") centered nicely below colon
    paste("num_c_4.png", 226, 266)
    paste("num_c_2.png", 240, 266)

    # Bottom 3 Metrics: HR (left), Steps (center), Battery (right)
    # HR: 72
    paste("icon_hr.png", 118, 322)
    paste("num_w_7.png", 117, 356)
    paste("num_w_2.png", 132, 356)

    # Steps: 8450
    paste("icon_steps.png", 226, 322)
    paste("num_w_8.png", 210, 356)
    paste("num_w_4.png", 225, 356)
    paste("num_w_5.png", 240, 356)
    paste("num_w_0.png", 255, 356)

    # Battery: 86%
    paste("icon_batt.png", 334, 322)
    paste("num_w_8.png", 324, 356)
    paste("num_w_6.png", 339, 356)
    paste("sym_w_pct.png", 355, 356)

    p.save(os.path.join(PREVIEW_DIR, "preview_normal.png"), "PNG")
    # Save native 324x324 preview icon required by Zepp OS
    p.resize((324, 324), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "icon.png"), "PNG")

    # --- AOD PREVIEW ---
    aod = Image.new("RGBA", (480, 480), BLACK)
    def paste_aod(name, x, y):
        im = Image.open(os.path.join(OUT_DIR, name)).convert("RGBA")
        aod.alpha_composite(im, (int(x), int(y)))

    paste_aod("aod_h_1.png", 100, 162)
    paste_aod("aod_h_0.png", 162, 162)
    paste_aod("aod_colon.png", 228, 162)
    paste_aod("aod_m_0.png", 256, 162)
    paste_aod("aod_m_8.png", 318, 162)

    # Minimal AOD date & battery
    paste_aod("num_aod_1.png", 206, 108)
    paste_aod("num_aod_8.png", 219, 108)
    paste_aod("sym_aod_dot.png", 232, 108)
    paste_aod("num_aod_1.png", 239, 108)
    paste_aod("num_aod_2.png", 252, 108)

    paste_aod("num_aod_8.png", 219, 316)
    paste_aod("num_aod_6.png", 232, 316)
    paste_aod("sym_aod_pct.png", 245, 316)

    aod.save(os.path.join(PREVIEW_DIR, "preview_aod.png"), "PNG")


if __name__ == "__main__":
    bg = generate_background()
    generate_hero_digits()
    generate_small_fonts()
    generate_icons()
    composite_preview(bg)
    print("Generated all Amazfit Balance 480x480 assets and previews successfully!")
