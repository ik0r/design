<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="banner-ik0r.png">
    <source media="(prefers-color-scheme: light)" srcset="banner-ik0r-paper.png">
    <img src="banner-ik0r.png" alt="ik0r · 艾克 — Selected Zero" width="100%">
  </picture>
</p>

<p align="center">
  <b>ik0r · 艾克</b> —「选中态零 Selected Zero」视觉设计<br>
  <sub>一个名字就是图形：用编辑器选中文本的青色高亮块套住 <b>0</b> 并反白。</sub>
</p>

---

## 设计概念

不再给 `0` 造新的孤立几何符号（圆环会被读成禁止牌、方块会被读成滚轮/鼠标）。整套视觉只做一件事：**让名字本身当图形**。

`ik0r` 四个字符里，只有 `0` 被一块青色圆角矩形「选中」并反白——像在编辑器里按了一下高亮。高亮天生是平的：没有体积、没有光影、没有歧义，一眼是字，不会再看成物件。

- **主符号**：`ik0r`（Bahnschrift 700）
- **中文名**：艾克（微软雅黑 Bold）——被叫出口的名字
- **落款**：`ik0r, aka 艾克` / `IK0R.COM`

## 三种头像

<p align="center">
  <img src="avatar-selected-zero.png" width="200" alt="墨底头像">
  &nbsp;
  <img src="avatar-selected-zero-paper.png" width="200" alt="暖纸底头像">
  &nbsp;
  <img src="avatar-selected-zero-cyan.png" width="200" alt="青底头像">
</p>

<p align="center">
  <sub><b>墨底</b> · 主头像 &nbsp;|&nbsp; <b>暖纸底</b> · 浅色场景 / GitHub 头像 &nbsp;|&nbsp; <b>青底</b> · 反相</sub>
</p>

1024×1024，墨迹严格居中（墨底/暖纸版留白约 L73 / R72 / T306 / B306），圆形裁切后 `0` 仍在安全区内。GitHub 个人主页当前使用暖纸底版。

## 字标

<p align="center">
  <img src="wordmark-ik0r.png" width="400" alt="墨底字标">
  &nbsp;
  <img src="wordmark-ik0r-paper.png" width="400" alt="暖纸底字标">
</p>

横版组合：`ik0r`（选中态零）+ 右侧 `艾克` / `IK0R.COM`。viewBox `575 × 204`，PNG 为 1150×408。

## 横幅与分享卡

<p align="center">
  <img src="banner-ik0r.png" width="100%" alt="墨底 banner">
</p>

<p align="center">
  <img src="og-ik0r.png" width="400" alt="墨底分享卡">
  &nbsp;
  <img src="og-ik0r-paper.png" width="400" alt="暖纸底分享卡">
</p>

- **Banner** `banner-ik0r.svg / .png`（墨底）· `banner-ik0r-paper.svg / .png`（暖纸底）—— 1280×320，Profile README 顶部横幅；主字标居左，右侧落款 `aka 艾克` + `IK0R.COM` 贴右，留白 L72 / R72 / T63 / B63。
- **OG 分享卡** `og-ik0r.svg / .png`（墨底）· `og-ik0r-paper.svg / .png`（暖纸底）—— 1280×640；主字标居中，青色短线、落款分隔方块与字标共用中轴。

## 站点图标 Favicon

<p align="center">
  <img src="favicon/icon-square.svg" width="72" alt="方角图标">
  &nbsp;
  <img src="favicon/favicon.svg" width="72" alt="圆角图标">
  &nbsp;
  <img src="favicon/favicon-48.png" width="48" alt="48px 图标">
  &nbsp;
  <img src="favicon/favicon-32.png" width="32" alt="32px 图标">
  &nbsp;
  <img src="favicon/favicon-16.png" width="16" alt="16px 图标">
</p>

概念是把头像里的「高亮块」本身当作 App 底板：青色圆角方块 + 居中的墨色 `0`，16px 下仍可辨认。

| 文件 | 尺寸 | 说明 |
|---|---|---|
| `favicon/favicon.ico` | 16 / 24 / 32 / 48 | 多尺寸 ICO，兼容旧环境 |
| `favicon/favicon.svg` | 矢量 | 圆角透明底，现代浏览器 |
| `favicon/icon-square.svg` | 矢量 | 方角满底 |
| `favicon/favicon-16/32/48.png` | 16 / 32 / 48 | 备用 PNG |
| `favicon/apple-touch-icon.png` | 180×180 | iOS 主屏，满青底 |
| `favicon/icon-192.png` / `icon-512.png` | 192 / 512 | PWA / Android |

```html
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
```

## 色板

| 名称 | 色值 | 用途 |
|---|---|---|
| Ink | `#0A0E13` | 墨底、墨色文字、青块上的 `0` |
| Panel | `#0F141B` | 深色界面卡片/次级背景 |
| Cyan | `#22D3EE` | 选中高亮块、强调短线 |
| Paper | `#F4EFE5` | 暖象牙浅色底 |
| Chalk | `#E9EEF3` | 仅用于墨底上的亮色文字 |
| Dim | `#6E7C8D` | 墨底上的辅助文字（如 `IK0R.COM`） |
| Paper Dim | `#566574` | 暖纸底上的辅助文字 |
| Cyan Ink | `#081014` | 青底上的反相文字 |

## 字体与转曲

| 用途 | 字体 | 处理 |
|---|---|---|
| `ik0r`、`0`、`IK0R.COM`、`aka` | Bahnschrift（可变字重 700 / 500，wdth 100） | 实例化后转曲 |
| `艾克` | Microsoft YaHei Bold（`msyhbd.ttc`） | 转曲 |

所有正式 SVG **不含 `<text>`**，字形已由 fontTools 转为路径，任何机器打开都完全一致。`src/` 下的 `*.live.svg` 是活字可编辑源（相同位置、相同颜色），与根目录转曲版同名对应；改文案时改活字源再重生成。

## 使用片段

**Profile README 顶部横幅（深浅色自动切换）**

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-ik0r.png">
  <source media="(prefers-color-scheme: light)" srcset="banner-ik0r-paper.png">
  <img src="banner-ik0r.png" alt="ik0r · 艾克" width="100%">
</picture>
```

**社交分享（`og-ik0r.png`，1280×640）**

```html
<meta property="og:title" content="ik0r · 艾克">
<meta property="og:description" content="Selected Zero. Don't panic.">
<meta property="og:url" content="https://ik0r.com/">
<meta property="og:image" content="https://ik0r.com/og-ik0r.png">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://ik0r.com/og-ik0r.png">
```

GitHub 仓库分享预览：仓库 **Settings → General → Social preview → Edit → Upload an image…**，上传 `og-ik0r.png`（仅手动，无 API）。

## 文件结构

```text
.
├── avatar-selected-zero{,-paper,-cyan}.svg / .png   三种头像    1024×1024
├── wordmark-ik0r{,-paper}.svg / .png                横版字标    575×204（PNG 1150×408）
├── banner-ik0r{,-paper}.svg / .png                  README 横幅 1280×320
├── og-ik0r{,-paper}.svg / .png                      分享卡      1280×640
├── favicon/                                        站点图标全套
├── src/
│   ├── *.live.svg                                  活字可编辑源（与根目录同名对应）
│   ├── build_svg.py                                头像/字标/favicon 转曲生成
│   ├── build_social.py                             banner/OG 转曲生成
│   └── render_png.py                               SVG → PNG（Edge 无头）
├── preview.html                                    身份规范预览（浏览器打开）
├── preview-social.html                             社交图预览与用法（浏览器打开）
└── README.md
```

- 规范预览：`preview.html` —— 头像、字标、favicon、色板与用法禁区
- 社交图预览：`preview-social.html` —— README 浅/深色模拟、信息流卡片、代码片段

## 重新生成

脚本面向 Windows（依赖系统字体 `C:\Windows\Fonts\bahnschrift.ttf` 与 `msyhbd.ttc`、Python `fontTools` + `Pillow`、Microsoft Edge 无头截图）：

```bash
python src/build_svg.py      # 生成头像、字标、favicon 的转曲 SVG 与活字源
python src/build_social.py   # 生成 banner、OG 的转曲 SVG 与活字源
python src/render_png.py banner-ik0r.svg banner-ik0r-paper.svg og-ik0r.svg og-ik0r-paper.svg
```

> 仅改文案时编辑 `src/*.live.svg`（活字版）；正式交付与外链请使用根目录下的转曲 SVG / PNG。

## 关联

- GitHub Profile README：[`ik0r/ik0r`](https://github.com/ik0r/ik0r)
- 域名：`ik0r.com` · 联系：`i@ik0r.com`

---

## License

**© 2026 ik0r. All rights reserved.**

本仓库中的名称（`ik0r`、`艾克`）、标志、头像、站点图标、横幅、分享图及整套「选中态零」视觉资产归 ik0r 所有。公开本仓库仅供展示与注明出处的引用；未经许可，请勿商用、冒充、注册为商标或二次分发。生成脚本仅为方便维护与复现本套资产而公开，不附带开源许可。
