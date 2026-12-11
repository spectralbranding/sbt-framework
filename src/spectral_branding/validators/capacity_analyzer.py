"""
Capacity Analyzer (related to R4: Sphere Packing, Zharnikov 2026g).

Reports a heuristic estimate of how many distinguishable brand positions fit
in the positive octant of the 7-sphere, and how many of them a set of brands
occupies. R4 argues that this number is finite.

The estimate is NOT the R4 bound. R4 states the bound as (1/eps)^8 for a
separation eps measured as an angle on the sphere. The separation used here
is an Aitchison distance on the simplex, which is a different unit. This
module uses that distance as the angular radius of a spherical cap without
a derived conversion between the two, so the number it prints is a
heuristic estimate of capacity, useful for comparing brand sets under the
same separation, and not a proven upper bound.

What the module computes:
- A heuristic estimate of packing capacity in S^7_+ (see
  ``estimate_packing_capacity``)
- Pairs of brands closer than a minimum Aitchison separation
- The share of the estimated capacity that the brand set uses
"""

from dataclasses import dataclass, field

import numpy as np

from spectral_branding.validators._math import (
    N_DIM,
    aitchison_distance,
    positive_orthant_fraction,
    sphere_surface_area,
    to_signal_array,
    unit_ball_volume,
)

# Constants for n=8
# E8 lattice packing density (densest known in 8D, Viazovska 2017). Reference
# value only; the heuristic estimate below does not use it.
E8_PACKING_DENSITY = np.pi**4 / 384  # ~0.2537

# Heuristic default, not derived from R4: the Aitchison distance below which
# brands are treated as perceptually indistinguishable. It has no calibration
# against observer data in this repository.
MIN_DISTINGUISHABLE_DISTANCE = 0.15

# Label used wherever the estimate is printed.
CAPACITY_ESTIMATE_LABEL = "heuristic estimate, not the R4 bound"


@dataclass
class CapacityReport:
    """
    Report on positioning capacity and white space.

    ``theoretical_max`` is a heuristic estimate of the number of
    distinguishable positions (see ``estimate_packing_capacity``). It is not
    the R4 bound, and ``utilization`` (``n_brands / theoretical_max``) is
    only as meaningful as that estimate. The field name is kept for
    compatibility with existing code and validator-query programs.
    """

    n_brands: int = 0
    theoretical_max: int = 0
    utilization: float = 0.0
    min_pairwise_distance: float = 0.0
    mean_pairwise_distance: float = 0.0
    crowded_pairs: list[tuple[str, str, float]] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def estimate_packing_capacity(
    min_separation: float = MIN_DISTINGUISHABLE_DISTANCE,
) -> int:
    """
    Heuristic estimate of the number of distinguishable brand positions in S^7_+.

    The estimate is Vol(S^7_+) / Vol(cap of angular radius min_separation / 2),
    using the small-angle cap volume. ``min_separation`` is an Aitchison
    distance, and it is used here as if it were an angle on the sphere. No
    conversion between the two is derived, so the result is a heuristic
    estimate and not the R4 bound (1/eps)^8, and not a proven upper bound.
    At the default separation of 0.15 it is about 2 million positions. Use it
    to compare brand sets under one separation, not as an absolute capacity.
    """
    # S^7_+ surface area
    total_sa = sphere_surface_area(N_DIM)
    orthant_sa = total_sa * positive_orthant_fraction(N_DIM)

    # Volume of a spherical cap of angular radius theta = min_separation / 2.
    # Heuristic step: min_separation is an Aitchison distance, taken here as
    # an angle without a derived conversion (see the module docstring).
    # For small theta, cap area ~ V_{n-2} * theta^(n-2)
    theta = min_separation / 2.0
    if theta <= 0:
        return 0

    # Small-angle cap volume approximation for S^(n-1)
    cap_volume = unit_ball_volume(N_DIM - 1) * theta ** (N_DIM - 1)

    if cap_volume <= 0:
        return 0

    return max(1, int(orthant_sa / cap_volume))


def analyze_positioning_capacity(
    profiles: dict[str, list[float] | np.ndarray],
    min_separation: float = MIN_DISTINGUISHABLE_DISTANCE,
) -> CapacityReport:
    """
    Analyze brand positioning density against a heuristic capacity estimate.

    The capacity figure is a heuristic estimate, not the R4 sphere packing
    bound (see the module docstring).

    Parameters
    ----------
    profiles : dict
        Brand name -> 8D signal profile.
    min_separation : float
        Minimum Aitchison distance for distinguishable brands.
    """
    report = CapacityReport()

    # Parse profiles
    arrays = {}
    for name, profile in profiles.items():
        try:
            arrays[name] = to_signal_array(profile)
        except ValueError:
            report.warnings.append(f"Skipping {name}: invalid profile")

    names = list(arrays.keys())
    report.n_brands = len(names)

    if report.n_brands < 2:
        report.warnings.append("Need at least 2 brands for capacity analysis")
        return report

    # Compute pairwise distances
    distances = []
    for i, n1 in enumerate(names):
        for n2 in names[i + 1 :]:
            d = aitchison_distance(arrays[n1], arrays[n2])
            distances.append((n1, n2, d))
            if d < min_separation:
                report.crowded_pairs.append((n1, n2, d))

    all_dists = [d for _, _, d in distances]
    report.min_pairwise_distance = min(all_dists)
    report.mean_pairwise_distance = float(np.mean(all_dists))

    # Heuristic capacity estimate (not the R4 bound)
    report.theoretical_max = estimate_packing_capacity(min_separation)
    if report.theoretical_max > 0:
        report.utilization = report.n_brands / report.theoretical_max

    # Warnings
    if report.crowded_pairs:
        report.warnings.append(
            f"{len(report.crowded_pairs)} brand pair(s) closer than "
            f"minimum separation {min_separation:.3f}. "
            "These brands may be perceptually indistinguishable to observers."
        )

    report.warnings.append(
        f"Capacity ({CAPACITY_ESTIMATE_LABEL}): about "
        f"{report.theoretical_max} distinguishable positions in S^7_+ at "
        f"separation {min_separation:.3f}, using the Aitchison distance as "
        "the cap radius without a derived conversion to an angle. "
        f"Current utilization of the estimate: {report.utilization:.1%} "
        f"({report.n_brands}/{report.theoretical_max})."
    )

    # Effective dimensionality check
    if report.n_brands >= 3:
        all_signals = np.array([arrays[n] for n in names])
        centered = all_signals - all_signals.mean(axis=0)
        _, singular_values, _ = np.linalg.svd(centered, full_matrices=False)
        total_sv = np.sum(singular_values**2)
        if total_sv > 0:
            cumulative = np.cumsum(singular_values**2) / total_sv
            eff_dim = int(np.searchsorted(cumulative, 0.95)) + 1
            if eff_dim < N_DIM:
                report.warnings.append(
                    f"Effective dimensionality: {eff_dim}/{N_DIM}. "
                    f"Brands cluster in a {eff_dim}D subspace. "
                    "Packing capacity in this subspace is lower."
                )

    return report
