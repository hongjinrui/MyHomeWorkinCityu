"""Reproducible teaching examples for the CityU wireless presentation.

These calculations illustrate models; they are not measured results, nor a
reproduction of a published paper's performance. The selection experiment
assumes exact complex CSI for every compared candidate and charges no training
or motion overhead. Only the separate bookkeeping example includes overhead.

Run: python generate_data.py
Dependencies: NumPy; the Python standard library.
"""
from pathlib import Path
import csv
import json
import numpy as np

ROOT = Path(__file__).resolve().parent


def save_csv(name, header, data):
    np.savetxt(ROOT / name, data, delimiter=",", header=",".join(header),
               comments="", fmt="%.10g")


def main():
    xi = np.linspace(-2, 2, 401)
    power = 1.64 + 1.60 * np.cos(1.8 * np.pi * xi)
    relative_power = power / 3.24
    save_csv("two_path.csv", ["x_over_lambda", "power", "normalized_power", "normalized_power_db"],
             np.c_[xi, power, relative_power, 10 * np.log10(relative_power)])

    seed, realizations, paths = 2026, 500, 3
    rng = np.random.default_rng(seed)
    alpha = (rng.standard_normal((realizations, paths)) +
             1j * rng.standard_normal((realizations, paths))) / np.sqrt(2 * paths)
    direction_cosines = rng.uniform(-1, 1, (realizations, paths))
    positions = np.linspace(-1, 1, 401)
    h = np.sum(alpha[:, :, None] * np.exp(-2j * np.pi * direction_cosines[:, :, None] * positions), axis=1)
    gains = np.abs(h) ** 2
    fixed_gain = gains[:, 200]
    probe_gain = gains[:, [0, 100, 200, 300, 400]].max(axis=1)
    oracle_gain = gains.max(axis=1)
    snr_db = np.array([-5, 0, 5, 10, 15, 20])
    gain_sets = np.stack([fixed_gain, probe_gain, oracle_gain], axis=1)
    rates = np.log2(1 + 10.0 ** (snr_db[:, None, None] / 10) * gain_sets[None, :, :])
    means = rates.mean(axis=1)
    sem = rates.std(axis=1, ddof=1) / np.sqrt(realizations)
    save_csv("mean_rate_vs_snr.csv", ["snr_db", "fixed_mean", "five_position_mean", "grid_oracle_mean",
                                      "fixed_sem", "five_position_sem", "grid_oracle_sem"],
             np.c_[snr_db, means, sem])
    rates_10db = rates[np.where(snr_db == 10)[0][0]]
    save_csv("rate_realizations_10db.csv", ["realization", "fixed_rate", "five_position_rate", "grid_oracle_rate"],
             np.c_[np.arange(1, realizations + 1), rates_10db])
    probability = np.arange(1, realizations + 1) / realizations
    save_csv("rate_cdf_10db.csv", ["probability", "fixed_rate", "five_position_rate", "grid_oracle_rate"],
             np.c_[probability, np.sort(rates_10db, axis=0)])

    overhead_ms = np.arange(0, 81)
    optimized_gross, fixed_gross, coherence_ms = 5.0, 3.2, 100.0
    optimized_net = np.maximum(1 - overhead_ms / coherence_ms, 0) * optimized_gross
    save_csv("net_rate_vs_overhead.csv", ["overhead_ms", "optimized_net_rate", "fixed_rate"],
             np.c_[overhead_ms, optimized_net, np.full_like(overhead_ms, fixed_gross, dtype=float)])

    layouts = {"compact": [0, .5, 1, 1.5, 2, 2.5],
               "sparse": [0, 1.6, 3.2, 4.8, 6.4, 8],
               "irregular": [0, .65, 2.05, 3.45, 5.85, 8]}
    theta_deg = np.linspace(-60, 60, 1201)
    response_db = []
    for layout in layouts.values():
        steering = np.exp(2j * np.pi * np.asarray(layout)[None, :] * np.sin(np.deg2rad(theta_deg[:, None])))
        response = np.abs(steering.sum(axis=1)) ** 2 / 36
        response_db.append(np.maximum(10 * np.log10(np.maximum(response, 1e-15)), -35))
    save_csv("directional_similarity.csv", ["theta_deg", "compact_db", "sparse_db", "irregular_db"],
             np.c_[theta_deg, *response_db])
    rate10means = means[np.where(snr_db == 10)[0][0]]
    metrics = {
        "provenance": "Author-generated analytical teaching examples and Monte Carlo simulation; not measured or paper performance.",
        "selection_assumptions": {
            "seed": seed, "realizations": realizations, "paths": paths,
            "path_coefficients": "independent CN(0,1/L)", "direction_cosines": "independent uniform[-1,1]",
            "movement_region_x_over_lambda": [-1, 1], "grid_points": 401,
            "fixed_x_over_lambda": 0, "five_candidate_positions": [-1, -.5, 0, .5, 1],
            "csi": "Exact complex CSI at every compared candidate position",
            "overhead": "No training, motion, or control overhead; gross spectral efficiency only",
            "units": "bit/s/Hz", "normalization": "E[|h(x)|^2]=1 at each fixed position"
        },
        "rates_at_10db": dict(zip(["fixed", "five_position", "grid_oracle"], map(float, rate10means))),
        "grid_oracle_gain_at_10db": float(rate10means[2] - rate10means[0]),
        "grid_oracle_relative_gain_at_10db_percent": float(100 * (rate10means[2] / rate10means[0] - 1)),
        "overhead": {"optimized_gross_rate": optimized_gross, "fixed_rate": fixed_gross,
                     "coherence_ms": coherence_ms,
                     "break_even_overhead_ms": coherence_ms * (1 - fixed_gross / optimized_gross),
                     "assumptions": "Training, optimization and movement consume nonoverlapping time before payload; fixed baseline charged no extra adaptation overhead."},
        "two_path": {"min_power_exact": .04, "max_power_exact": 3.24, "spatial_period_over_lambda": 1 / .9,
                     "power_formula": "1.64 + 1.60 cos(1.8 pi x/lambda)", "normalization": "divide by 3.24"},
        "directional_similarity": {"layouts_x_over_lambda": layouts, "sensor_count": 6,
                                   "steering_direction_deg": 0, "db_floor": -35,
                                   "sparse_grating_lobe_angle_deg": float(np.rad2deg(np.arcsin(1 / 1.6))),
                                   "meaning": "Normalized squared steering-vector inner product, not measured MSE or CRB"}
    }
    (ROOT / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
