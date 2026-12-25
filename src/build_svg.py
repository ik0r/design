#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""ik0r 标识生成器：把活字 SVG（src/*.live.svg）转成转曲（outline）SVG 并输出到 logo/。

依赖：fontTools + Windows 自带字体 Bahnschrift（可变字重）与微软雅黑粗体。
用法：python logo/src/build_svg.py
"""
import os
from fontTools.ttLib import TTFont, TTCollection
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INK, CHALK, CYAN, DIM = "#0A0E13", "#E9EEF3", "#22D3EE", "#6E7C8D"
PAPER, CYAN_INK, PAPER_DIM = "#F4EFE5", "#081014", "#566574"

# ---- 字体：Bahnschrift 可变字重 / 微软雅黑粗体 ----
BAHN = r"C:\Windows\Fonts\bahnschrift.ttf"
YAHEI = r"C:\Windows\Fonts\msyhbd.ttc"


def _bh(weight):
    return instantiateVariableFont(
        TTFont(BAHN), {"wght": weight, "wdth": 100}, inplace=False
    )


FONTS = {"bh700": _bh(700), "bh500": _bh(500), "yahei": TTCollection(YAHEI).fonts[0]}
CACHE = {}


def _ntos(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def glyph_d(font_key, ch, x, y, size):
    """返回字符轮廓 path d，基线在 (x, y)，字号 size。"""
    key = (font_key, ch, round(x, 3), round(y, 3), round(size, 3))
    if key in CACHE:
        return CACHE[key]
    ft = FONTS[font_key]
    gs = ft.getGlyphSet()
    gn = ft.getBestCmap()[ord(ch)]
    upem = ft["head"].unitsPerEm
    s = size / upem
    pen = SVGPathPen(gs, ntos=_ntos)
    tpen = TransformPen(pen, (s, 0, 0, -s, x, y))
    gs[gn].draw(tpen)
    d = pen.getCommands()
    CACHE[key] = d
    return d


def advance(font_key, ch, size):
    ft = FONTS[font_key]
    gn = ft.getBestCmap()[ord(ch)]
    return ft["hmtx"][gn][0] * size / ft["head"].unitsPerEm


def run_d(font_key, text, x, y, size, tracking=0.0):
    """按字距排一串字，返回 (path d 串, 结束 x)。"""
    out = []
    cx = x
    for ch in text:
        if ch != " ":
            out.append(f'<path d="{glyph_d(font_key, ch, cx, y, size)}"/>')
        cx += advance(font_key, ch, size) + tracking
    return "\n      ".join(out), cx


# ---- 布局常量 ----
AV_TX, AV_TY, AV_S = 72.175, 678.6, 2.45   # 头像组变换
ZERO_X, ZERO_Y = 163.08, -0.42             # 0 在高亮块里的光学居中位置
BLOCK = (161, -152, 109, 168, 4)           # x, y, w, h, rx
MAIN_POS = {"i": -11, "k": 43, "r": 277}   # 主字标其余字符的 x


def avatar_svg(bg, fg, hi, zero):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <rect width="1024" height="1024" fill="{bg}"/>
  <g transform="translate({AV_TX},{AV_TY}) scale({AV_S})" fill="{fg}">
      <path d="{glyph_d("bh700", "i", MAIN_POS["i"], 0, 190)}"/>
      <path d="{glyph_d("bh700", "k", MAIN_POS["k"], 0, 190)}"/>
      <path d="{glyph_d("bh700", "r", MAIN_POS["r"], 0, 190)}"/>
  </g>
  <g transform="translate({AV_TX},{AV_TY}) scale({AV_S})">
      <rect x="{BLOCK[0]}" y="{BLOCK[1]}" width="{BLOCK[2]}" height="{BLOCK[3]}" rx="{BLOCK[4]}" fill="{hi}"/>
      <path d="{glyph_d("bh700", "0", ZERO_X, ZERO_Y, 190)}" fill="{zero}"/>
  </g>
</svg>
'''


def wordmark_svg(fg, zero, zh, sub):
    d_zh, _ = run_d("yahei", "艾克", 420, 108, 46, tracking=4)
    d_sub, _ = run_d("bh500", "IK0R.COM", 420, 152, 22, tracking=6)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 575 204" width="575" height="204">
  <g transform="translate(20,170)">
    <g fill="{fg}">
      <path d="{glyph_d("bh700", "i", -11, 0, 190)}"/>
      <path d="{glyph_d("bh700", "k", 43, 0, 190)}"/>
      <rect x="{BLOCK[0]}" y="{BLOCK[1]}" width="{BLOCK[2]}" height="{BLOCK[3]}" rx="{BLOCK[4]}" fill="{CYAN}"/>
      <path d="{glyph_d("bh700", "0", ZERO_X, ZERO_Y, 190)}" fill="{zero}"/>
      <path d="{glyph_d("bh700", "r", MAIN_POS["r"], 0, 190)}"/>
    </g>
  </g>
  <g fill="{zh}">
      {d_zh}
  </g>
  <g fill="{sub}">
      {d_sub}
  </g>
</svg>
'''


FAV_SIZE = 540  # 0 的字号：字高约 392 / 512（76.5%）


def favicon_svg(rounded=True, fill=CYAN, zero=INK):
    s = FAV_SIZE / 2048
    zx = 256 - ((130 + 1000) / 2) * s
    zy = 256 + ((-15 + 1472) / 2) * s
    rx = ' rx="112"' if rounded else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <rect width="512" height="512"{rx} fill="{fill}"/>
  <path d="{glyph_d("bh700", "0", zx, zy, FAV_SIZE)}" fill="{zero}"/>
</svg>
'''


# ---- 活字源文件（可编辑，留在 src/ 下不转曲） ----
def live_avatar(bg, fg, hi, zero):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <rect width="1024" height="1024" fill="{bg}"/>
  <g transform="translate({AV_TX},{AV_TY}) scale({AV_S})" font-family="Bahnschrift, Arial, sans-serif" font-size="190" font-weight="700">
    <text x="-11" y="0" fill="{fg}">i</text>
    <text x="43" y="0" fill="{fg}">k</text>
    <rect x="161" y="-152" width="109" height="168" rx="4" fill="{hi}"/>
    <text x="{ZERO_X}" y="{ZERO_Y}" fill="{zero}">0</text>
    <text x="277" y="0" fill="{fg}">r</text>
  </g>
</svg>
'''


def live_wordmark(fg, zero, zh, sub):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 575 204" width="575" height="204">
  <g transform="translate(20,170)" font-family="Bahnschrift, Arial, sans-serif" font-size="190" font-weight="700">
    <text x="-11" y="0" fill="{fg}">i</text>
    <text x="43" y="0" fill="{fg}">k</text>
    <rect x="161" y="-152" width="109" height="168" rx="4" fill="{CYAN}"/>
    <text x="{ZERO_X}" y="{ZERO_Y}" fill="{zero}">0</text>
    <text x="277" y="0" fill="{fg}">r</text>
  </g>
  <text x="420" y="108" font-family="Microsoft YaHei, Noto Sans SC, sans-serif" font-size="46" font-weight="700" letter-spacing="4" fill="{zh}">艾克</text>
  <text x="420" y="152" font-family="Bahnschrift, Arial, sans-serif" font-size="22" font-weight="500" letter-spacing="6" fill="{sub}">IK0R.COM</text>
</svg>
'''


def main():
    os.makedirs(os.path.join(ROOT, "src"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "favicon"), exist_ok=True)

    variants = {
        "avatar-selected-zero.svg": (
            avatar_svg(INK, CHALK, CYAN, INK),
            live_avatar(INK, CHALK, CYAN, INK),
        ),
        "avatar-selected-zero-paper.svg": (
            avatar_svg(PAPER, INK, CYAN, INK),
            live_avatar(PAPER, INK, CYAN, INK),
        ),
        "avatar-selected-zero-cyan.svg": (
            avatar_svg(CYAN, CYAN_INK, CYAN_INK, CYAN),
            live_avatar(CYAN, CYAN_INK, CYAN_INK, CYAN),
        ),
    }
    marks = {
        "wordmark-ik0r.svg": (
            wordmark_svg(CHALK, INK, CHALK, DIM),
            live_wordmark(CHALK, INK, CHALK, DIM),
        ),
        "wordmark-ik0r-paper.svg": (
            wordmark_svg(INK, INK, INK, PAPER_DIM),
            live_wordmark(INK, INK, INK, PAPER_DIM),
        ),
    }

    for folder, live, mapping in ((".", False, {k: v[0] for k, v in {**variants, **marks}.items()}),
                                  ("src", True, {k: v[1] for k, v in {**variants, **marks}.items()})):
        for name, content in mapping.items():
            out_name = name[:-4] + ".live.svg" if live else name
            with open(os.path.join(ROOT, folder, out_name), "w", encoding="utf-8") as fh:
                fh.write(content)

    with open(os.path.join(ROOT, "favicon", "favicon.svg"), "w", encoding="utf-8") as fh:
        fh.write(favicon_svg(rounded=True))
    with open(os.path.join(ROOT, "favicon", "icon-square.svg"), "w", encoding="utf-8") as fh:
        fh.write(favicon_svg(rounded=False))

    print("SVG 生成完成")


if __name__ == "__main__":
    main()
