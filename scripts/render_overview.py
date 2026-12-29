"""Render every generated profile graphic; no research files are read.

Run with Python + NumPy + Matplotlib. Assets are written relative to this file.
This script does not benchmark or claim to call the portfolio's libraries.

Outputs in docs/assets:
  portfolio-overview.{png,svg}          three linked synthetic panels
  hero[-zh]-{light,dark}.svg            header with exact exceptional-point contours
  architecture[-zh]-{light,dark}.svg    layered diagram of the public tools
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from xml.sax.saxutils import escape

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import BoundaryNorm, LinearSegmentedColormap, ListedColormap
from matplotlib.patches import ConnectionPatch
from matplotlib.textpath import TextPath

BLUE, RED = "#1D5B9B", "#C0392B"
GREY, PALE = "#666666", "#E3E6EA"

# ---------------------------------------------------------------- overview figure


def eigenvalues(k, g, kappa=1.0, alpha=1.0):
    """Eigenvalues of [[a k + i g, kappa], [kappa, -a k - i g]], mean removed.

    This is H(k) with omega_0 + i (gamma_1 + gamma_2) / 2 subtracted and
    g = (gamma_1 - gamma_2) / 2. The exceptional point sits at k = 0, g = kappa.
    """
    root = np.sqrt((alpha * np.asarray(k) + 1j * g) ** 2 + kappa**2 + 0j)
    return root, -root


def vortex_interference(x, y, d=1.5, core=.42, period=.4):
    """Opposite unit vortices at x = -d and x = +d plus a tilted reference wave."""
    left, right = (x + d) + 1j * y, (x - d) - 1j * y
    amplitude = np.tanh(abs(left) / core) * np.tanh(abs(right) / core)
    envelope = np.exp(-(x / 3.3) ** 2 - (y / 2.2) ** 2)
    signal = amplitude * np.exp(1j * (np.angle(left) + np.angle(right)))
    intensity = envelope**2 * abs(signal + np.exp(2j * np.pi * x / period)) ** 2 / 4
    bounds = [envelope**2 * (amplitude + s) ** 2 / 4 for s in (-1, 1)]
    return intensity, bounds


def intensity_map():
    """Weak black to strong white, with luminance checked to rise monotonically."""
    cmap = LinearSegmentedColormap.from_list(
        "ink_to_white", ["#000000", "#0A1C40", "#1D5B9B", "#8FC1E8", "#FFFFFF"])
    rgb = cmap(np.linspace(0, 1, 256))[:, :3]
    if np.any(np.diff(rgb @ [.2126, .7152, .0722]) <= 0):
        raise ValueError("intensity colormap is not monotonic in luminance")
    return cmap


def text_along(ax, xs, ys, start, string, offset, **style):
    """Set glyphs one by one along a curve, by arc length on the final canvas."""
    size = style.setdefault("fontsize", 10)
    px = ax.figure.dpi / 72
    points = ax.transData.transform(np.column_stack([xs, ys]))
    arc = np.r_[0, np.cumsum(np.hypot(*np.diff(points, axis=0).T))]
    origin = np.interp(start, xs, arc)
    advance = lambda s: TextPath((0, 0), s + ".", size=size).get_extents().x1 * px
    for i, char in enumerate(string):
        s = origin + (advance(string[:i]) + advance(string[:i + 1])) / 2
        here = np.array([np.interp(s, arc, c) for c in points.T])
        ahead = np.array([np.interp(s + 3 * px, arc, c) for c in points.T])
        angle = np.arctan2(*(ahead - here)[::-1])
        spot = here + offset * px * np.array([-np.sin(angle), np.cos(angle)])
        ax.text(*ax.transData.inverted().transform(spot), char, rotation=np.degrees(angle),
                rotation_mode="anchor", ha="center", va="center_baseline", **style)


def render_overview(output: Path) -> dict:
    plt.rcParams.update({
        "font.family": "Arial", "mathtext.fontset": "custom", "mathtext.rm": "Arial",
        "mathtext.it": "Arial:italic", "font.size": 10, "axes.labelsize": 10,
        "xtick.labelsize": 9.5, "ytick.labelsize": 9.5, "axes.linewidth": .7,
        "xtick.direction": "in", "ytick.direction": "in", "axes.unicode_minus": True,
        "svg.fonttype": "none", "svg.hashsalt": "portfolio-overview-v2",
    })
    fig = plt.figure(figsize=(32 / 3, 20 / 3), dpi=225, facecolor="white")
    ax_field = fig.add_axes([.058, .372, .525, .583])
    ax_cut = fig.add_axes([.058, .115, .525, .2])
    ax_bar = fig.add_axes([.591, .372, .008, .583])
    ax_re = fig.add_axes([.69, .662, .275, .293])
    ax_im = fig.add_axes([.69, .515, .275, .132])
    ax_scan = fig.add_axes([.69, .115, .275, .305])

    # Panel a: intensity map and the cut that passes through both vortex cores.
    x, y = np.linspace(-4, 4, 1201), np.linspace(-1.85 * 2 / 1.332, 1.85 * 2 / 1.332, 833)
    field, _ = vortex_interference(*np.meshgrid(x, y))
    image = ax_field.imshow(field, extent=[x[0], x[-1], y[0], y[-1]], origin="lower",
                            cmap=intensity_map(), vmin=0, vmax=1, aspect="auto",
                            interpolation="nearest")
    ax_field.set(ylabel=r"$y$ (arb. length)", xticks=range(-4, 5, 2), yticks=(-2, -1, 0, 1, 2))
    ax_field.tick_params(color="white", labelbottom=False)
    arrow = dict(arrowstyle="-|>,head_width=.18,head_length=.4", color="white", lw=1,
                 shrinkA=2, shrinkB=9)
    for core, sign, tx, ha, bend in ((-1.5, "+1", -3.85, "left", .28), (1.5, "\N{MINUS SIGN}1", 3.85, "right", -.28)):
        ax_field.annotate(f"vortex core, charge {sign}", (core, 0), (tx, 2.42), color="white",
                          ha=ha, va="center",
                          arrowprops=dict(arrow, connectionstyle=f"arc3,rad={bend}",
                                          relpos=(.35 if core < 0 else .65, 0)))
    ax_field.text(0, -2.5, "fork: one extra fringe", color="white", ha="center", va="center")
    ax_field.plot([-4, -3.55], [0, 0], color="white", lw=1)
    ax_field.plot([3.55, 4], [0, 0], color="white", lw=1)
    ax_field.text(3.95, .1, "cut", color="white", ha="right", va="bottom")
    bar = fig.colorbar(image, cax=ax_bar, ticks=[0, .5, 1])
    bar.ax.set_yticklabels(["0", ".5", "1"])
    bar.ax.tick_params(length=2, pad=2)
    bar.ax.set_title(r"$I/I_{\rm max}$", fontsize=9.5, pad=11)

    fine = np.linspace(-4, 4, 4001)
    cut, (low, high) = vortex_interference(fine, 0 * fine)
    ax_cut.fill_between(fine, low, high, color="#C9DCEF", lw=0)
    ax_cut.plot(fine, cut, color="black", lw=.8)
    ax_cut.set(xlim=(-4, 4), ylim=(0, 1.05), xticks=range(-4, 5, 2), yticks=(0, .5, 1),
               xlabel=r"$x$ (arb. length)", ylabel=r"$I(x,\,y{=}0)$")
    ax_cut.set_yticklabels(["0", ".5", "1"])
    ax_cut.annotate("contrast vanishes\nat each core", (-1.5, .22), (-3.85, .8), va="center",
                    arrowprops=dict(arrow, color="black", connectionstyle="arc3,rad=-.2", shrinkB=3))
    for core in (-1.5, 1.5):
        fig.add_artist(ConnectionPatch((core, -.32), (core, 0), "data", "data", axesA=ax_field,
                                       axesB=ax_cut, color=GREY, lw=.7, ls=(0, (3, 3)), alpha=.75))

    # One synthetic scan feeds b and c. State: 0 missing, 1 present, 2 conflicting duplicate.
    k = np.round(np.arange(-12, 13) * .1, 10)
    g = np.round(np.arange(2, 9) * .2, 10)
    state = np.ones((g.size, k.size), dtype=int)
    state[2:5, 15:19] = 0
    state[5, 16:18] = 0
    state[0, 3:5] = 0
    state[1, 6:9] = 2
    state[5, 4:6] = 2
    row = int(np.flatnonzero(g == 1)[0])
    present = state[row] == 1
    gap = k[~present][[0, -1]] + [-.05, .05]

    # Panel b: the g = kappa row of that scan over the exact model curves.
    dense = np.linspace(-1.25, 1.25, 2001)
    dense_gap = (dense > gap[0]) & (dense < gap[1])
    for ax, part in ((ax_re, np.real), (ax_im, np.imag)):
        ax.axvspan(*gap, color=PALE, lw=0)
        ax.axvline(0, color=GREY, lw=.7, ls=(0, (3, 3)))
        for curve, sampled, color in zip(eigenvalues(dense, 1), eigenvalues(k, 1), (BLUE, RED)):
            ax.plot(dense, np.where(dense_gap, np.nan, part(curve)), color=color, lw=1.3)
            ax.plot(k[present], part(sampled)[present], "o", color=color, ms=3.4, mew=0)
        ax.set(xlim=(-1.25, 1.25), xticks=(-1, -.5, 0, .5, 1))
        ax.tick_params(labelbottom=False)
    for ax in (ax_re, ax_im):
        ax.plot(0, 0, "o", color="black", ms=4.6, mew=0, zorder=5)
    ax_re.set(ylim=(-1.75, 1.75), yticks=(-1, 0, 1), ylabel=r"Re $E/\kappa$")
    ax_im.set(ylim=(-1.1, 1.1), yticks=(-1, 0, 1), ylabel=r"Im $E/\kappa$")
    fig.align_ylabels([ax_re, ax_im, ax_scan])
    upper, lower = eigenvalues(dense, 1)
    text_along(ax_re, dense, upper.real, -1.05, "upper branch", 10, color=BLUE)
    text_along(ax_re, dense, lower.real, -1.05, "lower branch", -14, color=RED)
    ax_re.annotate("exceptional\npoint", (0, 0), (-.72, 0), ha="center", va="center",
                   arrowprops=dict(arrow, color="black", shrinkB=4))
    ax_re.text(np.mean(gap), 0, "missing samples\nnot interpolated", ha="center", va="center",
               rotation=90, fontsize=9)

    # Panel c: the full scan, one flat cell per grid point.
    cmap = ListedColormap([PALE, "#5F92C6", RED])
    edges_k, edges_g = np.r_[k - .05, k[-1] + .05], np.r_[g - .1, g[-1] + .1]
    ax_scan.imshow(state, origin="lower", cmap=cmap, norm=BoundaryNorm([-.5, .5, 1.5, 2.5], 3),
                   extent=[edges_k[0], edges_k[-1], edges_g[0], edges_g[-1]],
                   aspect="auto", interpolation="nearest")
    ax_scan.vlines(edges_k[1:-1], edges_g[0], edges_g[-1], color="white", lw=.9)
    ax_scan.hlines(edges_g[1:-1], edges_k[0], edges_k[-1], color="white", lw=.9)
    ax_scan.set(xlim=(-1.25, 1.25), xticks=(-1, -.5, 0, .5, 1), yticks=g[1::2],
                xlabel=r"$\alpha k/\kappa$", ylabel=r"$g/\kappa$")
    ax_scan.tick_params(length=0)
    for spine in ax_scan.spines.values():
        spine.set_visible(False)
    top = edges_g[-1]
    leader = dict(arrowstyle="-", lw=.8, shrinkA=1, shrinkB=0)
    ax_scan.annotate("conflicting duplicate", (-.75, 1.42), (-1.25, top + .13), color=RED,
                     va="center", arrowprops=dict(leader, color=RED, relpos=(.24, 0)))
    ax_scan.annotate("missing", (.5, 1.42), (.5, top + .13), ha="center", va="center",
                     arrowprops=dict(leader, color="black", relpos=(.5, 0)))
    ax_scan.text(1.25, top + .13, "present", color=BLUE, ha="right", va="center")
    ax_scan.annotate("b", (1.25, 1), (1.42, 1), ha="center", va="center", weight="bold",
                     annotation_clip=False, arrowprops=dict(arrow, color="black", shrinkB=1))

    for ax, letter, dx in ((ax_field, "a", -.046), (ax_re, "b", -.054), (ax_scan, "c", -.054)):
        box = ax.get_position()
        fig.text(box.x0 + dx, box.y1 + .004, letter, fontsize=14, weight="bold", va="bottom")
    fig.text(.058, .016, "Independent synthetic analytical illustrations (scripts/render_overview.py)"
             "  \N{MIDDLE DOT}  No unpublished research data", fontsize=9, color=GREY)

    for suffix in ("png", "svg"):
        target = output / f"portfolio-overview.{suffix}"
        fig.savefig(target, dpi=225, **({"metadata": {"Date": None}} if suffix == "svg" else {}))
        if suffix == "svg":
            lines = target.read_text(encoding="utf-8").splitlines()
            write_text(target, "\n".join(line.rstrip() for line in lines) + "\n")
    plt.close(fig)
    return {"scan_points": state.size, "missing": int((state == 0).sum()),
            "conflicting": int((state == 2).sum()), "panel_b_missing": int((~present).sum())}


# ---------------------------------------------------------------- theme-aware SVGs

THEMES = {
    "light": dict(ink="#000000", text="#1F2328", muted="#59636E", line="#D1D9E0",
                  blue=BLUE, red=RED, cell="#7FA9D3", void="#E3E6EA"),
    "dark": dict(ink="#F0F6FC", text="#D1D7E0", muted="#9198A1", line="#3D444D",
                 blue="#6CA8E8", red="#F07A6E", cell="#41699A", void="#2A313C"),
}
SANS = "'Segoe UI', 'Helvetica Neue', Arial, 'PingFang SC', 'Microsoft YaHei', sans-serif"
MONO = "'Cascadia Mono', 'SFMono-Regular', Consolas, monospace"


def write_text(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8", newline="\n")


def tag(name, content=None, **attrs):
    body = "".join(f' {key.rstrip("_").replace("_", "-")}="{escape(str(value), {chr(34): "&quot;"})}"'
                   for key, value in attrs.items() if value is not None)
    return f"<{name}{body}/>" if content is None else f"<{name}{body}>{content}</{name}>"


def label(x, y, string, size, fill, **attrs):
    return tag("text", escape(string), x=x, y=y, font_size=size, fill=fill, **attrs)


def path(points, **attrs):
    return tag("path", d="M" + "L".join(f"{px:.1f} {py:.1f}" for px, py in points), fill="none", **attrs)


def document(width, height, title, desc, parts):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}" role="img" aria-labelledby="t d" font-family="{SANS}">')
    return "\n".join([head, tag("title", escape(title), id="t"), tag("desc", escape(desc), id="d"),
                      *parts, "</svg>"]) + "\n"


def contour_net(c, cx, cy, gamma, extent):
    """Contours of E = sqrt((k_x + i gamma)^2 + k_y^2), with k_y drawn horizontally.

    Elliptic coordinates k_y = gamma cosh(u) cos(v), k_x = gamma sinh(u) sin(v) give
    Re E = gamma sinh(u) and Im E = gamma sin(v) up to sheet sign. Equal steps of
    Re E are therefore ellipses, equal steps of Im E hyperbolas, all confocal at
    the two exceptional points k_y = +gamma and k_y = -gamma.
    """
    parts = []
    for n in range(1, 17):
        level = .2 * n
        parts.append(tag("ellipse", cx=cx, cy=cy, rx=round(gamma * np.hypot(1, level), 1),
                         ry=round(gamma * level, 1), fill="none", stroke=c["blue"],
                         stroke_width=1.1, stroke_opacity=round(max(.22, .95 - .055 * n), 2)))
    u = np.linspace(0, np.arcsinh(extent / gamma), 60)
    for n in range(1, 6):
        level = .2 * n
        reach, rise = gamma * np.cosh(u) * np.sqrt(max(0, 1 - level**2)), gamma * np.sinh(u) * level
        for sx in ((1, -1) if n < 5 else (1,)):
            for sy in (1, -1):
                parts.append(path(zip(cx + sx * reach, cy + sy * rise), stroke=c["red"],
                                  stroke_width=1.1, stroke_opacity=.75))
    for sx in (1, -1):
        parts.append(path([(cx + sx * gamma, cy), (cx + sx * extent, cy)], stroke=c["red"], stroke_width=2.6))
    parts.append(path([(cx - gamma, cy), (cx + gamma, cy)], stroke=c["blue"], stroke_width=3.4))
    parts += [tag("circle", cx=cx + sx * gamma, cy=cy, r=6.5, fill=c["ink"]) for sx in (1, -1)]
    return parts


HERO = {
    "en": dict(name="Keren Wang", other="王柯人",
               line="Non-Hermitian Nanophotonics · AI-Native Research Infrastructure",
               pills=[[("Sole first-author PRL, accepted", 268), ("10 published papers + 1 accepted", 288)],
                      [("7 under review", 140), ("SCU Physics ’27, incoming Ph.D.", 278)]]),
    "zh": dict(name="王柯人", other="Keren Wang", line="非厄米微纳光子学 · AI 原生科研基础设施",
               pills=[[("PRL 唯一一作，已接收", 204), ("已发表 10 篇 + 已接收 1 篇", 240)],
                      [("7 篇在审", 104), ("四川大学物理学，2027 级直博拟录取", 316)]]),
}


def hero(c, lang):
    words = HERO[lang]
    # Fade on every side, so the net never ends at a hard image edge.
    fade = tag("radialGradient", tag("stop", offset=.45, stop_color="#fff")
               + tag("stop", offset=1, stop_color="#fff", stop_opacity=0), id="fade",
               gradientUnits="userSpaceOnUse", cx=0, cy=0, r=1,
               gradientTransform="translate(922 140) scale(278 150)")
    mask = tag("mask", tag("rect", x=640, y=0, width=560, height=280, fill="url(#fade)"),
               id="m", maskUnits="userSpaceOnUse", x=640, y=0, width=560, height=280)
    name = escape(words["name"]) + tag("tspan", escape(words["other"]), dx=20, font_size=32,
                                       font_weight=400, fill=c["muted"])
    parts = [tag("defs", fade + mask),
             tag("g", "\n".join(contour_net(c, 922, 140, 118, 420)), mask="url(#m)"),
             tag("text", name, x=2, y=84, font_size=60, font_weight=700, letter_spacing=-.5, fill=c["ink"]),
             label(4, 128, words["line"], 22, c["text"])]
    for row, pills in enumerate(words["pills"]):
        left = 4
        for column, (string, width) in enumerate(pills):
            first = row == column == 0
            y = 164 + 48 * row
            parts.append(tag("rect", x=left + .75, y=y, width=width, height=36, rx=18, fill="none",
                             stroke=c["red"] if first else c["line"], stroke_width=1.5))
            parts.append(label(left + width / 2, y + 24, string, 17, c["red"] if first else c["text"],
                               text_anchor="middle", font_weight=600 if first else None))
            left += width + 12
    return document(1200, 280, f"{words['name']} · {words['other']}",
                    "Blue ellipses are contours of Re E and red hyperbolas are contours of Im E for "
                    "E^2 = (kx + i gamma)^2 + ky^2. Both families share two exceptional points as foci.", parts)


ARCH = {
    "en": dict(
        title="Architecture of the research stack",
        layers=[("Panorama", "what stands where"), ("Compute", "the owner decides"),
                ("Physics", "quantities ×", "parameter spaces"), ("Figures", "data space first,", "then the view")],
        atlas="Atlas for dozens of concurrent topics",
        lenses=["terrain", "network", "river", "timeline", "semantic"],
        spec=["Spec as software", "Ship the specification.", "Each reader’s agent grows", "its own tool on local data."],
        rcn=["Lab members pool idle PCs and keep control of their own", "Budgets, pause and drain, recovery, hashed run manifests"],
        hosts=["running", "running", "draining", "paused", "idle"],
        tools=[("MyOptics", "CUDA/CuPy GPU Fourier optics"), ("gds-layout-kit", "parametric GDSII, read-back checks"),
               ("campaign-data", "coverage and mesh-conflict audit"), ("eigenmode-analysis", "complex-mode tracking, gaps kept")],
        axes=("parameters", "quantities"),
        plot=["One dataset, never smoothed for display", "Journal views at final column width"],
        flow=["jobs", "results", "arrays"], back="state read back from notes, Git and data"),
    "zh": dict(
        title="科研工具链架构",
        layers=[("全景", "课题各自走到哪一步"), ("算力", "谁的机器，谁做主"),
                ("物理计算", "物理量 ×", "参数空间"), ("成图", "先定数据维度", "再选可视化视图")],
        atlas="大量并发课题的科研全景",
        lenses=["领域地形", "合作网络", "进度河流", "时间轴", "语义地图"],
        spec=["规范即软件", "发布的是规范本身", "由各自的 Agent 在本地数据上", "长出定制工具"],
        rcn=["课题组成员共享闲置 PC，本机控制权不交出", "自主预算、暂停排空、容错恢复、结果哈希溯源"],
        hosts=["运行", "运行", "排空中", "暂停", "空闲"],
        tools=[("MyOptics", "CUDA/CuPy GPU 傅里叶光学"), ("gds-layout-kit", "参数化 GDSII，导出回读核验"),
               ("campaign-data", "扫参覆盖与网格冲突审计"), ("eigenmode-analysis", "复本征模追踪，保留缺失采样")],
        axes=("参数空间", "物理量"),
        plot=["同一份数据，不用显示插值修饰", "按终稿栏宽直出期刊视图"],
        flow=["任务", "结果", "数组"], back="从笔记、Git 与数据读回课题状态"),
}


def lens_glyphs(c, x, y, names):
    """Five small drawings, one per Research Atlas lens."""
    parts, step = [], 98
    dot = lambda px, py, r, color: tag("circle", cx=px, cy=py, r=r, fill=color)
    line = dict(stroke=c["blue"], stroke_width=1.8, stroke_linecap="round", stroke_linejoin="round")
    for r in (24, 16, 8):
        parts.append(tag("ellipse", cx=x + 30, cy=y + 22, rx=r * 1.2, ry=r * .85, fill="none", **line))
    ox, nodes = x + step, [(8, 32), (24, 8), (34, 30), (54, 14)]
    parts += [path([(ox + nodes[a][0], y + nodes[a][1]), (ox + nodes[b][0], y + nodes[b][1])], **line)
              for a, b in ((0, 1), (0, 2), (1, 2), (2, 3), (1, 3))]
    parts += [dot(ox + px, y + py, 5, c["red"] if i == 2 else c["blue"]) for i, (px, py) in enumerate(nodes)]
    t = np.linspace(0, 1, 30)
    for shift in (0, 12, 24):
        wave = y + 10 + shift + 6 * np.sin(5.5 * t + shift / 14) * (1 - .4 * t)
        parts.append(path(zip(x + 2 * step + 60 * t, wave), **line))
    ox = x + 3 * step
    for row, (a, b) in enumerate(((0, 30), (16, 44), (34, 60))):
        parts.append(path([(ox + a, y + 8 + 14 * row), (ox + b, y + 8 + 14 * row)],
                          **dict(line, stroke_width=6, stroke=c["red"] if row == 1 else c["blue"])))
    ox = x + 4 * step
    for px, py, group in ((8, 10, 0), (18, 16, 0), (10, 22, 0), (42, 8, 0), (52, 14, 0), (32, 34, 1), (43, 38, 1), (40, 28, 1)):
        parts.append(dot(ox + px, y + py, 4, c["red"] if group else c["blue"]))
    parts += [label(x + i * step + 30, y + 66, name, 16, c["muted"], text_anchor="middle") for i, name in enumerate(names)]
    return parts


def host_glyphs(c, x, y, names):
    parts = []
    for i, name in enumerate(names):
        ox = x + 66 * i
        active = i < 2
        parts.append(tag("rect", x=ox + 11, y=y, width=44, height=29, rx=3, fill=c["cell"] if active else "none",
                         stroke=c["blue"] if i < 3 else c["muted"], stroke_width=1.8))
        parts.append(path([(ox + 23, y + 36), (ox + 43, y + 36)], stroke=c["blue"] if i < 3 else c["muted"], stroke_width=1.8))
        if i == 2:
            parts.append(tag("rect", x=ox + 11, y=y + 18, width=44, height=11, rx=2, fill=c["cell"]))
        if i == 3:
            parts += [path([(ox + px, y + 9), (ox + px, y + 20)], stroke=c["red"], stroke_width=3.4) for px in (29, 37)]
        parts.append(label(ox + 33, y + 58, name, 16, c["muted"], text_anchor="middle"))
    return parts


def cells(c, x, y, size, pitch, rows):
    colors = {"1": c["cell"], "0": c["void"], "2": c["red"]}
    return [tag("rect", x=x + pitch * i, y=y + pitch * j, width=size, height=size, fill=colors[v])
            for j, row in enumerate(rows) for i, v in enumerate(row)]


def architecture(c, lang):
    w = ARCH[lang]
    rail, body, lane = 200, 236, 1160
    tops = [14, 176, 300, 484]
    parts = [tag("defs", tag("marker", tag("path", d="M0 0L9 4.5L0 9Z", fill=c["red"]), id="up", markerWidth=9,
                             markerHeight=9, refX=7, refY=4.5, orient="auto", markerUnits="userSpaceOnUse")
                 + tag("marker", tag("path", d="M0 0L11 5.5L0 11Z", fill=c["blue"]), id="down", markerWidth=11,
                       markerHeight=11, refX=9, refY=5.5, orient="auto", markerUnits="userSpaceOnUse"))]
    for top in tops[1:]:
        parts.append(path([(0, top), (lane - 30, top)], stroke=c["line"], stroke_width=1))
    for top, (name, *subs) in zip(tops, w["layers"]):
        parts.append(label(0, top + 36, name, 24, c["ink"], font_weight=700))
        parts += [label(0, top + 60 + 20 * i, sub, 16, c["muted"]) for i, sub in enumerate(subs)]
        parts.append(tag("circle", cx=rail, cy=top + 28, r=6, fill=c["blue"]))
    for a, b, word in zip(tops, tops[1:], w["flow"]):
        parts.append(path([(rail, a + 40), (rail, b + 17)], stroke=c["blue"], stroke_width=2.4, marker_end="url(#down)"))
        parts.append(label(rail - 12, b - 12, word, 16, c["blue"], text_anchor="end"))

    code = dict(font_family=MONO, font_weight=600)
    # Panorama
    y = tops[0]
    parts.append(tag("text", tag("tspan", "research-state", **code) + tag("tspan", escape(w["atlas"]), dx=16, font_size=17, fill=c["text"]),
                     x=body, y=y + 35, font_size=20, fill=c["ink"]))
    parts += lens_glyphs(c, body, y + 62, w["lenses"])
    split = 800
    parts.append(path([(split - 32, y + 16), (split - 32, y + 132)], stroke=c["line"], stroke_width=1))
    head, *rest = w["spec"]
    parts.append(label(split, y + 35, head, 19, c["ink"], font_weight=600))
    parts += [label(split, y + 66 + 24 * i, s, 17, c["text"]) for i, s in enumerate(rest)]
    # Compute
    y = tops[1]
    parts.append(label(body, y + 35, "rcn", 20, c["ink"], **code))
    parts += [label(body, y + 65 + 24 * i, s, 17, c["text"]) for i, s in enumerate(w["rcn"])]
    parts += host_glyphs(c, split - 11, y + 28, w["hosts"])
    # Physics: the grid keeps its missing and conflicting cells
    y = tops[2]
    parts += cells(c, body + 26, y + 26, 21, 24, ["111111", "111001", "121001", "111111"])
    parts.append(label(body + 97, y + 146, w["axes"][0], 16, c["muted"], text_anchor="middle"))
    parts.append(label(0, 0, w["axes"][1], 16, c["muted"], text_anchor="middle",
                       transform=f"translate({body + 14} {y + 73}) rotate(-90)"))
    for i, (name, what) in enumerate(w["tools"]):
        px, py = (470, split)[i % 2], y + 38 + 70 * (i // 2)
        parts.append(label(px, py, name, 20, c["ink"], **code))
        parts.append(label(px, py + 26, what, 17, c["text"]))
    # Figures
    y = tops[3]
    parts.append(tag("text", tag("tspan", "plot-foundation", **code) + tag("tspan", "+", dx=10, fill=c["muted"])
                     + tag("tspan", "plot-workflows", dx=10, **code), x=body, y=y + 35, font_size=20, fill=c["ink"]))
    parts += [label(body, y + 65 + 24 * i, s, 17, c["text"]) for i, s in enumerate(w["plot"])]
    parts += cells(c, split, y + 22, 13, 15, ["11111", "11001", "12001", "11111", "11111"])
    parts.append(path([(split + 90, y + 58), (split + 124, y + 58)], stroke=c["blue"], stroke_width=2.4, marker_end="url(#down)"))
    k = np.linspace(-1, 1, 81)
    keep = [(-1.01, .3), (.52, 1.01)]
    for branch, color in zip(eigenvalues(k, 1), (c["blue"], c["red"])):
        for lo, hi in keep:
            inside = (k > lo) & (k < hi)
            parts.append(path(zip(split + 206 + 62 * k[inside], y + 58 - 26 * branch.real[inside]), stroke=color, stroke_width=2.4))
    parts.append(path([(split + 138, y + 20), (split + 138, y + 97), (split + 274, y + 97)], stroke=c["muted"], stroke_width=1.2))
    # Return lane
    parts.append(path([(lane - 30, y + 58), (lane, y + 58), (lane, tops[0] + 28), (lane - 28, tops[0] + 28)],
                      stroke=c["red"], stroke_width=1.8, stroke_dasharray="5 5", marker_end="url(#up)"))
    parts.append(label(0, 0, w["back"], 16, c["red"], text_anchor="middle",
                       transform=f"translate({lane + 24} {(tops[0] + y + 86) / 2:.0f}) rotate(-90)"))
    return document(1200, 600, w["title"], " / ".join(
        ["research-state", "rcn", *(name for name, _ in w["tools"]), "plot-foundation", "plot-workflows"]), parts)


# ---------------------------------------------------------------- entry point


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    output = root / "docs" / "assets"
    output.mkdir(parents=True, exist_ok=True)
    counts = render_overview(output)
    for kind, build in (("hero", hero), ("architecture", architecture)):
        for lang in ("en", "zh"):
            for theme, colors in THEMES.items():
                stem = kind if lang == "en" else f"{kind}-{lang}"
                write_text(output / f"{stem}-{theme}.svg", build(colors, lang))
    assets = [{"path": item.relative_to(root).as_posix(), "sha256": hashlib.sha256(item.read_bytes()).hexdigest()}
              for item in sorted(output.iterdir()) if item.suffix in (".png", ".svg")]
    manifest = {
        "source_kind": "independent synthetic numerical illustration",
        "source": "scripts/render_overview.py", "seed": None,
        "read_external_data": False,
        "method": {
            "overview_a": "Closed-form interference of a tilted plane wave with two opposite unit vortices, and its y = 0 cut with analytic fringe bounds.",
            "overview_b": "Exact eigenvalues of a 2x2 non-Hermitian Hamiltonian at the exceptional point, with a deliberately unsampled interval.",
            "overview_c": "Explicitly constructed scan states on the grid that panel b samples, drawn without interpolation.",
            "hero": "Exact confocal contours of Re E and Im E for E^2 = (kx + i gamma)^2 + ky^2.",
            "architecture": "Hand-composed conceptual diagram of public repositories.",
        },
        "scan": counts,
        "not_a_claim": "Not Maxwell simulation, unpublished research, tracking-algorithm output, or performance benchmark.",
        "versions": {"numpy": np.__version__, "matplotlib": matplotlib.__version__},
        "canvas": {"portfolio-overview": {"width_px": 2400, "height_px": 1500, "aspect": "8:5"},
                   "hero": {"viewBox": "0 0 1200 280"}, "architecture": {"viewBox": "0 0 1200 600"}},
        "assets": assets,
    }
    write_text(output / "manifest.json", json.dumps(manifest, indent=2) + "\n")
    print(json.dumps({"generated": assets, "scan": counts}, indent=2))


if __name__ == "__main__":
    main()
