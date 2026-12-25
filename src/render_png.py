#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 logo/ 下的转曲 SVG 用本机 Edge 无头渲染为同尺寸 PNG。

用法：
  python logo/src/render_png.py banner-ik0r.svg og-ik0r.svg
  python logo/src/render_png.py --scale 2 banner-ik0r.svg   # 输出 @2x（文件名加 -@2x）

仅用于新生成的 SVG；不会改动已有 PNG。临时文件放在 logo/.edge-tmp/，结束后清理。
"""
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EDGE_CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]
TMP = os.path.join(ROOT, ".edge-tmp")


def edge_path():
    for p in EDGE_CANDIDATES:
        if os.path.exists(p):
            return p
    raise SystemExit("找不到 Microsoft Edge，无法渲染 PNG")


def svg_size(path):
    with open(path, "r", encoding="utf-8") as fh:
        head = fh.read(400)
    m = re.search(r'viewBox="0 0 (\d+(?:\.\d+)?) (\d+(?:\.\d+)?)"', head)
    if not m:
        raise SystemExit(f"无法读取 viewBox：{path}")
    return float(m.group(1)), float(m.group(2))


def render(svg_path, scale=1.0):
    w, h = svg_size(svg_path)
    name = os.path.splitext(os.path.basename(svg_path))[0]
    html = os.path.join(TMP, name + ".html")
    shot = os.path.join(TMP, name + ".png")
    tmp_svg = os.path.join(TMP, name + ".svg")
    shutil.copyfile(svg_path, tmp_svg)
    with open(html, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(
            '<!doctype html><meta charset="utf-8">'
            '<style>html,body{margin:0;padding:0;overflow:hidden;background:#000}'
            f'img{{display:block;width:{w:g}px;height:{h:g}px}}</style>'
            f'<img src="{name}.svg">'
        )
    px_w = "" if scale == 1 else f" --force-device-scale-factor={scale:g}"
    win_w, win_h = int(round(w)), int(round(h))
    cmd = [
        edge_path(),
        "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--window-size=%d,%d" % (win_w, win_h),
        "--screenshot=" + shot,
    ]
    if scale != 1:
        cmd.append(f"--force-device-scale-factor={scale:g}")
    cmd.append("file:///" + html.replace("\\", "/"))
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    suffix = "" if scale == 1 else f"-@{scale:g}x"
    out = os.path.join(ROOT, f"{name}{suffix}.png")
    shutil.move(shot, out)
    return out


def main():
    args = sys.argv[1:]
    scale = 1.0
    if "--scale" in args:
        i = args.index("--scale")
        scale = float(args[i + 1])
        del args[i:i + 2]
    if not args:
        raise SystemExit("用法：python logo/src/render_png.py [--scale 2] a.svg [b.svg ...]")
    os.makedirs(TMP, exist_ok=True)
    try:
        for name in args:
            svg = name if os.path.isabs(name) else os.path.join(ROOT, name)
            out = render(svg, scale)
            print("PNG:", os.path.relpath(out, ROOT), os.path.getsize(out), "bytes")
    finally:
        shutil.rmtree(TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
