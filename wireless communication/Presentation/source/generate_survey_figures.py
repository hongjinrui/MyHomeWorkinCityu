"""Generate original MA-survey teaching figures, with elementary model checks.

Requires Python 3, NumPy, Matplotlib and Noto Sans CJK SC.
Neither figure reproduces paper data or claims experimental/algorithmic results.
Run from any directory: python source/generate_survey_figures.py
"""

from pathlib import Path
import subprocess

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

NAVY = "#1C4663"
TEAL = "#087E8B"
ORANGE = "#D88B2F"
GREY = "#657483"
# Register the installed font explicitly: a stale Matplotlib cache may predate
# system CJK installation, and a TTC collection can expose the JP family name.
font_path = subprocess.check_output(
    ["fc-match", "-f", "%{file}", "Noto Sans CJK SC"], text=True).strip()
font_manager.fontManager.addfont(font_path)
font_name = font_manager.FontProperties(fname=font_path).get_name()
if "CJK" not in font_name:
    raise RuntimeError("Install Noto CJK fonts before generating Chinese figures.")
plt.rcParams.update({
    "font.family": [font_name, "DejaVu Sans"],
    "font.size": 11,
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.unicode_minus": False,
    "savefig.facecolor": "white",
})


def channel(x):
    """Three static far-field narrowband paths; positions in wavelengths."""
    directions = np.array([-.9, .25, .8])
    gains = np.array([1, .75 * np.exp(.8j), .5 * np.exp(-1.2j)])
    return np.exp(2j * np.pi * np.asarray(x)[..., None] * directions) @ gains


def draw_channel_acquisition():
    x = np.linspace(-2, 2, 2401)
    normalizer = np.max(np.abs(channel(x)) ** 2)
    power = np.abs(channel(x)) ** 2 / normalizer
    sample_x = np.array([-1.88, -1.2, -.63, -.11, .62, 1.15, 1.84])
    sample_power = np.abs(channel(sample_x)) ** 2 / normalizer
    assert np.all(np.isfinite(power))
    assert 0 <= power.min() <= power.max() <= 1 + 1e-12

    fig, axes = plt.subplots(1, 2, figsize=(12.4, 5.8), sharey=True)
    fig.subplots_adjust(left=.075, right=.98, top=.77, bottom=.34, wspace=.13)
    for ax in axes:
        ax.set(xlim=(-2.05, 2.05), ylim=(-.035, 1.15),
               xlabel=r"天线位置 $x/\lambda$", yticks=[0, .25, .5, .75, 1])
        ax.grid(alpha=.16)
        ax.set_axisbelow(True)
    axes[0].plot(x, power, color=TEAL, lw=2.6)
    axes[0].fill_between(x, power, color=TEAL, alpha=.08)
    axes[0].set_title("位置优化的理想输入：已知空间图", pad=15)
    axes[0].set_ylabel("归一化接收功率")
    best = int(np.argmax(power))
    axes[0].scatter([x[best]], [power[best]], color=ORANGE, s=65, zorder=3)
    axes[0].annotate("可以比较不同位置", xy=(x[best], power[best]),
                     xytext=(-1.8, 1.07), color=NAVY,
                     arrowprops={"arrowstyle": "->", "color": GREY})

    axes[1].scatter(sample_x, sample_power, color=ORANGE, s=66,
                    edgecolors="white", linewidths=1, zorder=3)
    axes[1].vlines(sample_x, 0, sample_power, color=ORANGE, alpha=.25, lw=1.4)
    axes[1].set_title("信道获取的起点：有限位置测量", pad=15)
    axes[1].text(.5, .85, "其余位置仍然未知\n需要估计或预测", transform=axes[1].transAxes,
                 ha="center", va="center", color=NAVY, fontsize=14,
                 bbox={"boxstyle": "round,pad=.5", "facecolor": "#F0F5F7", "edgecolor": "none"})
    fig.text(.75, .17, "橙点：7个已测位置；没有展示任何重构算法结果",
             ha="center", color=GREY, fontsize=10)
    fig.suptitle("先有可用的空间信息，才能可靠地选位置", fontsize=17,
                 fontweight="bold", color=NAVY, y=.98)
    fig.text(.5, .055, "合成三径教学模型，同一信道的两种信息状态；无测量噪声。\n"
             "非论文复现、非实测；右图未测位置的真实值被隐藏，不表示可由7点唯一重构。",
             ha="center", color=GREY, fontsize=10)
    fig.savefig(ASSETS / "survey_channel_acquisition.png", dpi=190)
    plt.close(fig)


def steering_correlation(positions, angles_deg, reference_deg=0.):
    """Squared normalized inner product of far-field steering vectors.

    Positions are in wavelengths; angle is measured from array broadside.
    Isotropic, uncoupled elements; no noise, beamformer, or estimator included.
    """
    delta = np.sin(np.deg2rad(angles_deg)) - np.sin(np.deg2rad(reference_deg))
    return np.abs(np.mean(np.exp(2j * np.pi * delta[..., None] * positions), axis=-1)) ** 2


def draw_sensing_geometry():
    arrays = [np.arange(6) * .5, np.arange(6) * 1.6,
              np.array([0, .65, 2.05, 3.45, 5.85, 8.])]
    names = ["紧密均匀阵列", "稀疏均匀阵列", "非均匀布局示例"]
    colors = [GREY, ORANGE, TEAL]
    angles = np.linspace(-80, 80, 6401)
    ambiguity_angle = np.rad2deg(np.arcsin(1 / 1.6))
    assert np.isclose(steering_correlation(arrays[1], np.array([ambiguity_angle]))[0], 1.)
    assert all(np.isclose(steering_correlation(p, np.array([0.]))[0], 1.) for p in arrays)
    assert np.ptp(arrays[1]) == np.ptp(arrays[2]) == 8
    curves = [steering_correlation(p, angles) for p in arrays]
    assert all(np.all((c >= 0) & (c <= 1 + 1e-12)) for c in curves)
    # At this ambiguous direction the irregular example breaks the exact match;
    # this is not a claim about global sidelobes or estimation-error optimality.
    irregular_at_ambiguity = steering_correlation(arrays[2], np.array([ambiguity_angle]))[0]
    assert irregular_at_ambiguity < 1 - 1e-3

    fig = plt.figure(figsize=(13.4, 6.5))
    grid = fig.add_gridspec(2, 3, height_ratios=[.65, 2.7],
                           left=.065, right=.985, bottom=.31, top=.79,
                           wspace=.16, hspace=.22)
    bottom_axes = []
    for i, (positions, name, color, curve) in enumerate(zip(arrays, names, colors, curves)):
        layout = fig.add_subplot(grid[0, i])
        layout.plot([0, 8], [0, 0], color="#DDE4E8", lw=2)
        layout.scatter(positions, np.zeros_like(positions), color=color, s=55, zorder=3)
        layout.set(xlim=(-.3, 8.3), ylim=(-.6, .6), xticks=[0, 2, 4, 6, 8], yticks=[])
        layout.tick_params(axis="x", labelsize=9, length=0)
        layout.spines[["left", "bottom"]].set_visible(False)
        layout.set_title(f"{name}\n孔径 {np.ptp(positions):g}λ", fontsize=12, pad=10)

        ax = fig.add_subplot(grid[1, i])
        bottom_axes.append(ax)
        ax.plot(angles, curve, color=color, lw=2.3)
        ax.axvline(0, color=NAVY, ls=":", lw=1, alpha=.4)
        ax.set(xlim=(-80, 80), ylim=(-.02, 1.16), xticks=[-60, -30, 0, 30, 60],
               yticks=[0, .5, 1], xlabel="待比较方向（度）")
        ax.grid(alpha=.16)
        if i:
            ax.set_yticklabels([])
    bottom_axes[0].set_ylabel("与目标方向的归一化相关度")
    bottom_axes[0].annotate("主峰较宽", xy=(9, steering_correlation(arrays[0], np.array([9]))[0]),
                            xytext=(-67, .91), color=NAVY, fontsize=10,
                            arrowprops={"arrowstyle": "->", "color": GREY})
    bottom_axes[1].annotate("角度模糊：出现重复峰", xy=(ambiguity_angle, 1),
                            xytext=(-66, 1.075), color=NAVY, fontsize=10,
                            arrowprops={"arrowstyle": "->", "color": GREY})
    bottom_axes[2].annotate("改变布局，改变旁瓣结构", xy=(ambiguity_angle, irregular_at_ambiguity),
                            xytext=(-70, 1.075), color=NAVY, fontsize=10,
                            arrowprops={"arrowstyle": "->", "color": GREY})
    fig.suptitle("感知不仅看信号强度，也看阵列怎样分布", fontsize=17,
                 color=NAVY, fontweight="bold", y=.98)
    fig.text(.5, .875, "每种布局均为6个阵元，目标方向为0°；上：阵元位置（单位λ），下：方向响应的相似程度。",
             ha="center", color=GREY, fontsize=11)
    fig.text(.5, .11, "归一化相关度为导向向量内积的模平方；接近1表示方向响应相似，可能造成角度区分困难。\n"
             "理想远场、各向同性且无互耦的教学计算，非实测、非论文复现；右侧布局未经优化。\n"
             "紧密阵列孔径较小；后两种孔径相同。曲线不是估计误差或CRB，也不证明某一布局普遍最优。",
             ha="center", color=GREY, fontsize=10, linespacing=1.65)
    fig.savefig(ASSETS / "survey_sensing_geometry.png", dpi=190)
    plt.close(fig)
    print(f"Sensing checks: sparse-array ambiguity at ±{ambiguity_angle:.3f}°; "
          f"correlation = 1. Irregular example there: {irregular_at_ambiguity:.4f}.")


if __name__ == "__main__":
    draw_channel_acquisition()
    draw_sensing_geometry()
    print("Generated two original survey figures; finite values, normalization, "
          "target-direction peak and uniform-array ambiguity verified.")
