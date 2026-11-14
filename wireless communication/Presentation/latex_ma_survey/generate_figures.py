"""Deterministic, original teaching figures for the MA survey.

These are mechanism illustrations, not reproduced paper data or hardware
measurements. The spatial channel is static, narrowband, ideal, and far-field.
The acquisition panel shows power at seven noiseless positions; no channel
reconstruction is run. Practical acquisition generally needs complex CSI.

Sensing uses six isotropic uncoupled elements. Directional similarity is a
squared normalized steering-vector inner product, not CRB or estimator MSE.

The MIMO illustration uses two orthogonal unit-gain transmit spatial modes and
two receive positions. It compares channel mode powers, not a universal capacity
ordering under arbitrary covariance optimization, SNR, or propagation.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'figures'
OUT.mkdir(parents=True, exist_ok=True)
INK = '#21384A'
RED = '#9E1B32'
TEAL = '#087E8B'
NAVY = '#243F79'
LIGHT = '#E9EEF2'
FONT = 'DejaVu Sans'
plt.rcParams.update({
    'font.family': FONT, 'font.size': 12, 'axes.labelsize': 12,
    'axes.titlesize': 12.5, 'xtick.labelsize': 11, 'ytick.labelsize': 11,
    'axes.edgecolor': INK, 'axes.labelcolor': INK, 'text.color': INK,
    'xtick.color': INK, 'ytick.color': INK,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.unicode_minus': False, 'axes.linewidth': .8,
    'pdf.fonttype': 42, 'ps.fonttype': 42,
    'savefig.facecolor': 'white', 'figure.facecolor': 'white',
    'mathtext.fontset': 'dejavusans',
})
TEXT_CHECKS = {}


def finish(fig, name):
    """Check text contrast and figure bounds, then retain vector PDF + PNG."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    bounds = fig.bbox
    bad_bounds = []
    for text in fig.findobj(matplotlib.text.Text):
        if not text.get_visible() or not text.get_text():
            continue
        color = to_rgba(text.get_color())
        rgb = np.array(color[:3])
        assert not (np.ptp(rgb) < .035 and rgb.mean() > .2), (name, text.get_text(), color)
        bb = text.get_window_extent(renderer)
        if bb.width > 0 and bb.height > 0:
            if bb.x0 < bounds.x0 - 1 or bb.y0 < bounds.y0 - 1 or bb.x1 > bounds.x1 + 1 or bb.y1 > bounds.y1 + 1:
                bad_bounds.append(text.get_text())
    # All plot labels should be inside the saved page; this catches clipped
    # vertical axis labels, rather than assuming successful PDF output is enough.
    assert not bad_bounds, (name, 'text outside figure', bad_bounds)
    TEXT_CHECKS[name] = {'all_text_dark': True, 'text_within_figure': True}
    fig.savefig(OUT / f'{name}.pdf')
    fig.savefig(OUT / f'{name}.png', dpi=180)
    plt.close(fig)


def channel(x):
    directions = np.array([-.9, .25, .8])
    gains = np.array([1, .75 * np.exp(.8j), .5 * np.exp(-1.2j)])
    return np.exp(2j * np.pi * np.asarray(x)[..., None] * directions) @ gains


x = np.linspace(-2, 2, 2401)
power_raw = np.abs(channel(x)) ** 2
norm = power_raw.max()
power = power_raw / norm
sample_x = np.array([-1.88, -1.2, -.63, -.11, .62, 1.15, 1.84])
sample_power = np.abs(channel(sample_x)) ** 2 / norm
best = int(np.argmax(power))
bx = float(x[best])
fixed = -1.2
fp = float(np.abs(channel(fixed)) ** 2 / norm)
assert np.all(np.isfinite(power))
assert np.all((power >= 0) & (power <= 1 + 1e-12))


def style_axis(ax):
    ax.grid(axis='y', color=LIGHT, lw=.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=3, pad=4)
    ax.set(xlim=(-2, 2), ylim=(0, 1.20),
           xticks=[-2, -1, 0, 1, 2], yticks=[0, .5, 1])
    ax.set_xlabel(r'Position $x/\lambda$', labelpad=5)


def draw_position():
    fig, ax = plt.subplots(figsize=(6.5, 2.8))
    fig.subplots_adjust(left=.14, right=.98, bottom=.25, top=.94)
    style_axis(ax)
    ax.tick_params(labelsize=14, length=3, pad=3)
    ax.set_xlabel(r'Position $x/\lambda$', fontsize=15, labelpad=5)
    ax.plot(x, power, color=TEAL, lw=2.2)
    ax.fill_between(x, power, color=TEAL, alpha=.055)
    ax.set_ylabel('Normalized power', fontsize=15, labelpad=7)
    ax.scatter([fixed], [fp], s=52, color=NAVY, zorder=5)
    ax.scatter([bx], [1], s=65, color=RED, zorder=5)
    ax.vlines([fixed, bx], 0, [fp, 1], colors=[NAVY, RED], linestyles=':', lw=1)
    ax.annotate('Fixed position', xy=(fixed, fp), xytext=(-1.9, 1.07),
                fontsize=14.5, color=NAVY,
                arrowprops={'arrowstyle': '-', 'color': NAVY, 'lw': .9})
    ax.annotate('Best in region', xy=(bx, 1), xytext=(.20, 1.13),
                ha='center', fontsize=14.5, color=RED,
                arrowprops={'arrowstyle': '-', 'color': RED, 'lw': .9})
    finish(fig, 'channel_position')


def draw_acquisition():
    # Flat, high-label-size layout for a half-slide column (~86 x 28 mm).
    fig, axs = plt.subplots(1, 2, figsize=(6.5, 2.1), sharey=True)
    fig.subplots_adjust(left=.13, right=.985, bottom=.29, top=.81, wspace=.24)
    for ax in axs:
        style_axis(ax)
        ax.set(xlim=(-2, 2), ylim=(0, 1.16), xticks=[-2, 0, 2], yticks=[0, .5, 1])
        ax.set_xlabel(r'$x/\lambda$', labelpad=1, fontsize=16)
        ax.tick_params(labelsize=15, pad=2, length=3)
    axs[0].set_ylabel('Norm. power', fontsize=15, labelpad=5)
    axs[0].plot(x, power, color=TEAL, lw=2.1)
    axs[0].set_title('Full response', fontsize=16, pad=4)
    axs[1].scatter(sample_x, sample_power, s=35, color=RED, zorder=4)
    axs[1].vlines(sample_x, 0, sample_power, color=RED, lw=.9, alpha=.32)
    axs[1].set_title('7 measurements', fontsize=16, pad=4)
    axs[1].text(.5, .89, 'Unknown elsewhere',
                transform=axs[1].transAxes, ha='center', fontsize=14.5, color=INK)
    finish(fig, 'acquisition')


def correlation(pos, angles):
    return np.abs(np.mean(np.exp(2j * np.pi * np.sin(np.deg2rad(angles))[..., None] * pos), axis=-1)) ** 2


def draw_sensing():
    arrays = [np.arange(6) * .5, np.arange(6) * 1.6,
              np.array([0, .65, 2.05, 3.45, 5.85, 8])]
    names = ['Compact uniform', 'Sparse uniform', 'Nonuniform example']
    descriptions = [r'$N=6,\ d=0.5\lambda,\ D=2.5\lambda$',
                    r'$N=6,\ d=1.6\lambda,\ D=8\lambda$',
                    r'$N=6,\ D=8\lambda$']
    colors = [NAVY, RED, TEAL]
    angles = np.linspace(-80, 80, 6401)
    ambiguity = float(np.rad2deg(np.arcsin(1 / 1.6)))
    assert all(np.isclose(correlation(a, np.array([0]))[0], 1) for a in arrays)
    assert np.isclose(correlation(arrays[1], np.array([ambiguity]))[0], 1)
    assert np.ptp(arrays[1]) == np.ptp(arrays[2]) == 8
    irregular_ambiguity = float(correlation(arrays[2], np.array([ambiguity]))[0])
    assert irregular_ambiguity < .999
    fig = plt.figure(figsize=(11.5, 2.3))
    axes = []
    for i, (pos, name, desc, col) in enumerate(zip(arrays, names, descriptions, colors)):
        left = .065 + i * .313
        a = fig.add_axes([left, .70, .275, .10])
        a.plot([0, 8], [0, 0], color=LIGHT, lw=2.2)
        a.scatter(pos, np.zeros(6), color=col, s=34, zorder=3)
        a.set(xlim=(-.3, 8.3), ylim=(-.65, .65),
              xticks=[0, 2, 4, 6, 8], yticks=[])
        for sp in a.spines.values():
            sp.set_visible(False)
        a.set_title(name + '\n' + desc, fontsize=12.5, pad=2, color=INK)
        a.tick_params(axis='x', labelsize=12, length=0, pad=1, colors=INK)
        a.text(1.02, .5, r'$r_n/\lambda$', transform=a.transAxes,
               fontsize=12, va='center', color=INK)
        ax = fig.add_axes([left, .20, .275, .35])
        axes.append(ax)
        v = correlation(pos, angles)
        assert np.all((v >= 0) & (v <= 1 + 1e-12))
        ax.plot(angles, v, color=col, lw=2.1)
        ax.set(xlim=(-80, 80), ylim=(0, 1.27),
               xticks=[-60, -30, 0, 30, 60], yticks=[0, .5, 1])
        ax.set_xlabel('Angle / deg', labelpad=2, fontsize=13)
        ax.tick_params(labelsize=12, pad=2, length=3)
        ax.grid(axis='y', color=LIGHT, lw=.8)
        if i:
            ax.set_yticklabels([])
    axes[0].set_ylabel(r'Similarity $\rho$', fontsize=13, labelpad=7)
    axes[0].text(.04, .92, 'Wider main peak', transform=axes[0].transAxes,
                 fontsize=12, color=NAVY)
    axes[1].scatter([-ambiguity, ambiguity], [1, 1], s=21, color=RED, zorder=4)
    axes[1].text(.5, .94, r'Repeated peaks: $\pm38.7^\circ$',
                 transform=axes[1].transAxes, fontsize=12, ha='center', color=RED)
    axes[2].text(.04, .92, 'Changed sidelobes', transform=axes[2].transAxes,
                 fontsize=12, color=TEAL)
    finish(fig, 'sensing')
    return {'sparse_ambiguity_deg': ambiguity,
            'sparse_correlation_at_ambiguity': 1.,
            'irregular_correlation_at_ambiguity': irregular_ambiguity,
            'sensing_positions_wavelengths': [a.tolist() for a in arrays],
            'sensing_element_count': 6}


def draw_tradeoff():
    # Qualitative illustration only. Relaxing a bound expands the feasible set;
    # neither strict improvement nor this curve's concavity is asserted as data.
    fig, ax = plt.subplots(figsize=(5.0, 1.8))
    fig.subplots_adjust(left=.13, right=.98, bottom=.34, top=.96)
    t = np.linspace(.08, .94, 300)
    v = .18 + .7 * (1 - np.exp(-3 * t))
    ax.plot(t, v, color=TEAL, lw=2.2)
    left, right = .14, .87
    ly = .18 + .7 * (1 - np.exp(-3 * left))
    ry = .18 + .7 * (1 - np.exp(-3 * right))
    ax.scatter([left, right], [ly, ry], s=32, color=[RED, TEAL], zorder=4)
    ax.annotate('Stricter sensing', xy=(left, ly), xytext=(.03, .82),
                fontsize=13.5, color=RED,
                arrowprops={'arrowstyle': '-', 'color': RED, 'lw': .9})
    ax.annotate('Relaxed bound', xy=(right, ry), xytext=(.40, .18),
                fontsize=13.5, color=TEAL,
                arrowprops={'arrowstyle': '-', 'color': TEAL, 'lw': .9})
    ax.set(xlim=(0, 1), ylim=(0, 1), xticks=[], yticks=[])
    ax.set_xlabel(r'CRB bound $\eta$', fontsize=15, labelpad=6)
    ax.set_ylabel('User rate', fontsize=15, labelpad=7)
    finish(fig, 'tradeoff')


def draw_mimo():
    directions = np.array([-.5, .5])
    spacings = [.1, .5]
    powers = []
    channels = []
    for d in spacings:
        positions = np.array([0., d])
        H = np.exp(2j * np.pi * np.outer(positions, directions))
        eigenpowers = np.linalg.svd(H, compute_uv=False) ** 2
        expected = np.array([2 + 2 * np.cos(np.pi * d),
                             2 - 2 * np.cos(np.pi * d)])
        assert np.allclose(eigenpowers, expected, rtol=1e-11, atol=1e-11)
        assert np.isclose(eigenpowers.sum(), 4.)
        assert np.linalg.matrix_rank(H) == 2
        channels.append(H)
        powers.append(eigenpowers)
    fig = plt.figure(figsize=(6.5, 3.0))
    labels = ['Closely spaced', 'Separated']
    for i, (d, vals, label, col) in enumerate(zip(spacings, powers, labels, [NAVY, TEAL])):
        left = [.13, .61][i]
        a = fig.add_axes([left, .73, .35, .08])
        a.plot([0, .5], [0, 0], color=LIGHT, lw=2)
        a.scatter([0, d], [0, 0], color=col, s=48, zorder=4)
        a.set(xlim=(-.04, .54), ylim=(-.7, .7), yticks=[],
              xticks=[0, .1, .5])
        a.tick_params(axis='x', length=0, labelsize=14, pad=1, colors=INK)
        for sp in a.spines.values():
            sp.set_visible(False)
        a.set_title(label + '\n' + r'$r/\lambda=[0,' + f'{d:g}' + r']$',
                    fontsize=15, color=INK, pad=4)
        ax = fig.add_axes([left, .17, .35, .42])
        bars = ax.bar([0, 1], vals, width=.58, color=[col, RED], zorder=3)
        ax.set(xlim=(-.65, 1.65), ylim=(0, 4.55),
               xticks=[0, 1], xticklabels=[r'Mode 1', r'Mode 2'],
               yticks=[0, 1, 2, 3, 4])
        ax.grid(axis='y', color=LIGHT, lw=.8)
        ax.set_axisbelow(True)
        ax.tick_params(labelsize=14, length=3, pad=3)
        if i == 0:
            ax.set_ylabel(r'Mode power $\sigma_i^2$', fontsize=15, labelpad=6)
        else:
            ax.set_yticklabels([])
        for bar, val in zip(bars, vals):
            ax.text(bar.get_x() + bar.get_width() / 2,
                    val + .12, f'{val:.2f}', ha='center', va='bottom',
                    fontsize=14.5, color=INK)
    finish(fig, 'mimo_modes')
    return {'mimo_directions_cosines': directions.tolist(),
            'mimo_spacings_wavelengths': spacings,
            'mimo_mode_powers': [a.tolist() for a in powers],
            'mimo_rank_each_layout': [2, 2],
            'mimo_total_channel_power_each_layout': [4., 4.],
            'mimo_transmit_modes': 'two orthogonal unit-gain spatial modes',
            'mimo_model': 'H[n,i] = exp(j*2*pi*r[n]*u[i]/lambda)'}


if __name__ == '__main__':
    draw_position()
    draw_acquisition()
    sense = draw_sensing()
    draw_tradeoff()
    mimo = draw_mimo()
    checks = {'model': 'static ideal far-field narrowband three-path teaching model',
              'power_normalizer': float(norm),
              'best_position_wavelengths': bx,
              'fixed_position_wavelengths': fixed,
              'fixed_normalized_power': fp,
              'power_min': float(power.min()), 'power_max': float(power.max()),
              'measured_positions_count': len(sample_x),
              'reconstruction_algorithm_run': False,
              **sense, **mimo, 'figure_text_checks': TEXT_CHECKS}
    (OUT / 'model_checks.json').write_text(json.dumps(checks, indent=2) + '\n')
    print(json.dumps(checks, indent=2))
