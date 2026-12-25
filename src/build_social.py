#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""ik0r 社交图生成器：GitHub Profile README banner（1280×320）与分享卡 og:image（1280×640）。

只写入新文件，不触碰现有头像 / 字标 / favicon，也不改写 build_svg.py 的产物。
依赖：build_svg.py（字体转曲工具与色板）、fontTools。

用法：python logo/src/build_social.py
输出：
  logo/banner-ik0r.svg(.png)        墨底 banner
  logo/banner-ik0r-paper.svg(.png)  暖纸底 banner
  logo/og-ik0r.svg(.png)            墨底分享卡
  logo/og-ik0r-paper.svg(.png)      暖纸底分享卡
  logo/src/*.live.svg               对应活字源（可编辑，不转曲）
"""
import os
import sys

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_svg as B  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INK, CHALK, CYAN, DIM = B.INK, B.CHALK, B.CYAN, B.DIM
PAPER, PAPER_DIM = B.PAPER, B.PAPER_DIM

# 主题：bg 底色 / fg 主字色 / zero 高亮块里的 0 / dim 辅助字色 / bar 强调色
THEMES = {
    "ink": dict(bg=INK, fg=CHALK, zero=INK, dim=DIM, bar=CYAN),
    "paper": dict(bg=PAPER, fg=INK, zero=INK, dim=PAPER_DIM, bar=CYAN),
}

# 字标骨架在本地的墨迹范围（见 build_svg：字号 190、基线 y=0）
HERO_L, HERO_R, HERO_T, HERO_B = 0.6, 359.0, -152.0, 16.0
HERO_CX, HERO_CY = (HERO_L + HERO_R) / 2, (HERO_T + HERO_B) / 2


def fmt(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def run_w(font_key, text, size, tracking=0.0):
    """一排字的排版宽度（字距只计字与字之间）。"""
    return sum(B.advance(font_key, c, size) for c in text) + tracking * (len(text) - 1)


def ink_bounds(font_key, text, x, y, size, tracking=0.0):
    """一排字的实际墨迹边界 (xmin, ymin, xmax, ymax)。"""
    ft = B.FONTS[font_key]
    gs = ft.getGlyphSet()
    cmap = ft.getBestCmap()
    s = size / ft["head"].unitsPerEm
    xmin = ymin = 1e9
    xmax = ymax = -1e9
    cx = x
    for ch in text:
        if ch != " ":
            bp = BoundsPen(gs)
            gs[cmap[ord(ch)]].draw(TransformPen(bp, (s, 0, 0, -s, cx, y)))
            if bp.bounds:
                b = bp.bounds
                xmin, xmax = min(xmin, b[0]), max(xmax, b[2])
                ymin, ymax = min(ymin, b[1]), max(ymax, b[3])
        cx += B.advance(font_key, ch, size) + tracking
    return xmin, ymin, xmax, ymax


def hero_outlined(tx, ty, k, fg, zero):
    """转曲的主字标 ik0r（选中态零）。"""
    return f'''  <g transform="translate({fmt(tx)},{fmt(ty)}) scale({fmt(k)})">
    <g fill="{fg}">
      <path d="{B.glyph_d("bh700", "i", B.MAIN_POS["i"], 0, 190)}"/>
      <path d="{B.glyph_d("bh700", "k", B.MAIN_POS["k"], 0, 190)}"/>
      <path d="{B.glyph_d("bh700", "r", B.MAIN_POS["r"], 0, 190)}"/>
    </g>
    <rect x="{B.BLOCK[0]}" y="{B.BLOCK[1]}" width="{B.BLOCK[2]}" height="{B.BLOCK[3]}" rx="{B.BLOCK[4]}" fill="{CYAN}"/>
    <path d="{B.glyph_d("bh700", "0", B.ZERO_X, B.ZERO_Y, 190)}" fill="{zero}"/>
  </g>'''


# ============================================================
# Banner 1280×320
# ============================================================
BW, BH = 1280, 320
B_K = 1.15                       # 主字标缩放
B_TX = 72 - HERO_L * B_K         # 左留白 72
B_TY = BH / 2 - HERO_CY * B_K    # 垂直居中
B_RIGHT = BW - 72                # 右对齐线 1208

# 右侧落款：aka 艾克 / IK0R.COM
B_AKA_SIZE, B_AKA_TR = 32, 2
B_AKA_W = run_w("bh500", "aka", B_AKA_SIZE, B_AKA_TR)
B_GAP = 16
B_ZH_SIZE, B_ZH_TR = 92, 6
B_ZH_W = run_w("yahei", "艾克", B_ZH_SIZE, B_ZH_TR)
B_ROW1_W = B_AKA_W + B_GAP + B_ZH_W
B_ROW1_X = B_RIGHT - B_ROW1_W
B_ROW1_Y = 180
B_SUB_SIZE, B_SUB_TR = 26, 12
B_SUB_W = run_w("bh500", "IK0R.COM", B_SUB_SIZE, B_SUB_TR)
B_SUB_X = B_RIGHT - B_SUB_W
B_SUB_Y = 238
B_BAR_W, B_BAR_H = 52, 5
B_BAR_X = B_RIGHT - B_BAR_W
B_BAR_Y = 80


def banner_svg(t):
    r1 = B_ROW1_X
    aka_x, zh_x = r1, r1 + B_AKA_W + B_GAP
    d_aka, _ = B.run_d("bh500", "aka", aka_x, B_ROW1_Y, B_AKA_SIZE, B_AKA_TR)
    d_zh, _ = B.run_d("yahei", "艾克", zh_x, B_ROW1_Y, B_ZH_SIZE, B_ZH_TR)
    d_sub, _ = B.run_d("bh500", "IK0R.COM", B_SUB_X, B_SUB_Y, B_SUB_SIZE, B_SUB_TR)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BW} {BH}" width="{BW}" height="{BH}">
  <rect width="{BW}" height="{BH}" fill="{t["bg"]}"/>
{hero_outlined(B_TX, B_TY, B_K, t["fg"], t["zero"])}
  <rect x="{B_BAR_X}" y="{B_BAR_Y}" width="{B_BAR_W}" height="{B_BAR_H}" rx="2" fill="{t["bar"]}"/>
  <g fill="{t["dim"]}">
    {d_aka}
  </g>
  <g fill="{t["fg"]}">
    {d_zh}
  </g>
  <g fill="{t["dim"]}">
    {d_sub}
  </g>
</svg>
'''


def banner_live(t):
    r1 = B_ROW1_X
    aka_x, zh_x = r1, r1 + B_AKA_W + B_GAP
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BW} {BH}" width="{BW}" height="{BH}">
  <rect width="{BW}" height="{BH}" fill="{t["bg"]}"/>
  <g transform="translate({fmt(B_TX)},{fmt(B_TY)}) scale({fmt(B_K)})" font-family="Bahnschrift, Arial, sans-serif" font-size="190" font-weight="700">
    <text x="{B.MAIN_POS["i"]}" y="0" fill="{t["fg"]}">i</text>
    <text x="{B.MAIN_POS["k"]}" y="0" fill="{t["fg"]}">k</text>
    <rect x="{B.BLOCK[0]}" y="{B.BLOCK[1]}" width="{B.BLOCK[2]}" height="{B.BLOCK[3]}" rx="{B.BLOCK[4]}" fill="{CYAN}"/>
    <text x="{B.ZERO_X}" y="{B.ZERO_Y}" fill="{t["zero"]}">0</text>
    <text x="{B.MAIN_POS["r"]}" y="0" fill="{t["fg"]}">r</text>
  </g>
  <rect x="{B_BAR_X}" y="{B_BAR_Y}" width="{B_BAR_W}" height="{B_BAR_H}" rx="2" fill="{t["bar"]}"/>
  <text x="{fmt(aka_x)}" y="{B_ROW1_Y}" font-family="Bahnschrift, Arial, sans-serif" font-size="{B_AKA_SIZE}" font-weight="500" letter-spacing="{B_AKA_TR}" fill="{t["dim"]}">aka</text>
  <text x="{fmt(zh_x)}" y="{B_ROW1_Y}" font-family="Microsoft YaHei, Noto Sans SC, sans-serif" font-size="{B_ZH_SIZE}" font-weight="700" letter-spacing="{B_ZH_TR}" fill="{t["fg"]}">艾克</text>
  <text x="{fmt(B_SUB_X)}" y="{B_SUB_Y}" font-family="Bahnschrift, Arial, sans-serif" font-size="{B_SUB_SIZE}" font-weight="500" letter-spacing="{B_SUB_TR}" fill="{t["dim"]}">IK0R.COM</text>
</svg>
'''


# ============================================================
# 分享卡 og:image 1280×640
# ============================================================
OW, OH = 1280, 640
O_K = 2.0
O_CY = 255                        # 主字标墨迹中心 y（整体垂直居中：上 87 / 下 88）
O_TX = OW / 2 - HERO_CX * O_K
O_TY = O_CY - HERO_CY * O_K
O_CX = OW / 2

O_BAR_W, O_BAR_H = 44, 4
O_BAR_X = O_CX - O_BAR_W / 2
O_BAR_Y = 458

# 落款行：aka 艾克 ▪ IK0R.COM
# 分隔方块与上方短线共用画布中轴；左侧“aka 艾克”右贴、右侧“IK0R.COM”左贴，两边留白近似等重。
O_SEP = 8
O_G = 22                          # 方块两侧间距
O_INNER_L = O_CX - O_SEP / 2 - O_G
O_INNER_R = O_CX + O_SEP / 2 + O_G
O_BASE_Y = 544
O_SEP_Y = O_BASE_Y - 24           # 方块垂直中线对齐“艾克”视觉中线

O_AKA_SIZE, O_AKA_TR = 24, 2
O_ZH_SIZE, O_ZH_TR = 60, 8
O_SUB_SIZE, O_SUB_TR = 26, 10
O_AKA_GAP = 16

_zl, _, _zr, _ = ink_bounds("yahei", "艾克", 0, 0, O_ZH_SIZE, O_ZH_TR)
O_ZH_X = O_INNER_L - _zr
_al, _, _ar, _ = ink_bounds("bh500", "aka", 0, 0, O_AKA_SIZE, O_AKA_TR)
O_AKA_X = O_ZH_X + _zl - O_AKA_GAP - _ar
_sl, _, _sr, _ = ink_bounds("bh500", "IK0R.COM", 0, 0, O_SUB_SIZE, O_SUB_TR)
O_SUB_X = O_INNER_R - _sl


def og_svg(t):
    d_aka, _ = B.run_d("bh500", "aka", O_AKA_X, O_BASE_Y, O_AKA_SIZE, O_AKA_TR)
    d_zh, _ = B.run_d("yahei", "艾克", O_ZH_X, O_BASE_Y, O_ZH_SIZE, O_ZH_TR)
    d_sub, _ = B.run_d("bh500", "IK0R.COM", O_SUB_X, O_BASE_Y, O_SUB_SIZE, O_SUB_TR)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {OW} {OH}" width="{OW}" height="{OH}">
  <rect width="{OW}" height="{OH}" fill="{t["bg"]}"/>
{hero_outlined(O_TX, O_TY, O_K, t["fg"], t["zero"])}
  <rect x="{fmt(O_BAR_X)}" y="{O_BAR_Y}" width="{O_BAR_W}" height="{O_BAR_H}" rx="2" fill="{t["bar"]}"/>
  <g fill="{t["dim"]}">
    {d_aka}
  </g>
  <g fill="{t["fg"]}">
    {d_zh}
  </g>
  <rect x="{fmt(O_CX - O_SEP / 2)}" y="{O_SEP_Y}" width="{O_SEP}" height="{O_SEP}" rx="1.5" fill="{t["bar"]}"/>
  <g fill="{t["dim"]}">
    {d_sub}
  </g>
</svg>
'''


def og_live(t):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {OW} {OH}" width="{OW}" height="{OH}">
  <rect width="{OW}" height="{OH}" fill="{t["bg"]}"/>
  <g transform="translate({fmt(O_TX)},{fmt(O_TY)}) scale({fmt(O_K)})" font-family="Bahnschrift, Arial, sans-serif" font-size="190" font-weight="700">
    <text x="{B.MAIN_POS["i"]}" y="0" fill="{t["fg"]}">i</text>
    <text x="{B.MAIN_POS["k"]}" y="0" fill="{t["fg"]}">k</text>
    <rect x="{B.BLOCK[0]}" y="{B.BLOCK[1]}" width="{B.BLOCK[2]}" height="{B.BLOCK[3]}" rx="{B.BLOCK[4]}" fill="{CYAN}"/>
    <text x="{B.ZERO_X}" y="{B.ZERO_Y}" fill="{t["zero"]}">0</text>
    <text x="{B.MAIN_POS["r"]}" y="0" fill="{t["fg"]}">r</text>
  </g>
  <rect x="{fmt(O_BAR_X)}" y="{O_BAR_Y}" width="{O_BAR_W}" height="{O_BAR_H}" rx="2" fill="{t["bar"]}"/>
  <text x="{fmt(O_AKA_X)}" y="{O_BASE_Y}" font-family="Bahnschrift, Arial, sans-serif" font-size="{O_AKA_SIZE}" font-weight="500" letter-spacing="{O_AKA_TR}" fill="{t["dim"]}">aka</text>
  <text x="{fmt(O_ZH_X)}" y="{O_BASE_Y}" font-family="Microsoft YaHei, Noto Sans SC, sans-serif" font-size="{O_ZH_SIZE}" font-weight="700" letter-spacing="{O_ZH_TR}" fill="{t["fg"]}">艾克</text>
  <rect x="{fmt(O_CX - O_SEP / 2)}" y="{O_SEP_Y}" width="{O_SEP}" height="{O_SEP}" rx="1.5" fill="{t["bar"]}"/>
  <text x="{fmt(O_SUB_X)}" y="{O_BASE_Y}" font-family="Bahnschrift, Arial, sans-serif" font-size="{O_SUB_SIZE}" font-weight="500" letter-spacing="{O_SUB_TR}" fill="{t["dim"]}">IK0R.COM</text>
</svg>
'''


def main():
    outputs = {}
    for theme in ("ink", "paper"):
        t = THEMES[theme]
        suffix = "" if theme == "ink" else "-paper"
        base_banner = f"banner-ik0r{suffix}"
        base_og = f"og-ik0r{suffix}"
        outputs[base_banner] = (banner_svg(t), banner_live(t))
        outputs[base_og] = (og_svg(t), og_live(t))

    for name, (outlined, live) in outputs.items():
        # 转曲正式版写到 logo/
        with open(os.path.join(ROOT, name + ".svg"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(outlined)
        # 活字源写到 logo/src/（*.live.svg）
        with open(os.path.join(ROOT, "src", name + ".live.svg"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(live)

    print("社交图 SVG 生成完成：" + "、".join(n + ".svg" for n in outputs))


if __name__ == "__main__":
    main()
