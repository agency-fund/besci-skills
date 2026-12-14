#!/usr/bin/env python3
"""power_calc.py: sample size, minimum detectable effect, and Type S/M risk
for trials of two or more arms, with the results restated in plain words.

Standard normal-approximation formulas for equal-allocation comparisons with
individual or cluster randomization and a binary or continuous outcome. With
more than two arms, every comparison (each arm against control, or every
pair) is powered on its own, and alpha is divided among the comparisons
(Bonferroni) unless --correction none. Inflates the sample for imperfect
take-up and for attrition, deflates it for covariate adjustment, and reports
Gelman and Carlin's Type S (wrong sign) and Type M (exaggeration) risk.
Standard library only; Python 3.8+.

Formulas (z_a = upper alpha/2 normal quantile, z_b = power quantile):
  comparisons c: arms - 1 (each arm against control)
                 or arms * (arms - 1) / 2 (every pair)
  alpha per comparison: alpha / c with Bonferroni, otherwise alpha
  continuous:  n_ind = 2 * (z_a + z_b)^2 / d^2                  per arm
  binary:      n_ind = (z_a * sqrt(2 * pbar * qbar)
                        + z_b * sqrt(p0*q0 + p1*q1))^2 / (p1 - p0)^2
  design effect: DE = 1 + (m - 1) * icc, m = people measured per cluster
  per-arm enrollment: n = n_ind * (1 - r2) * DE / takeup_diff^2 / (1 - attrition)
  clusters per arm: ceil(n / m)
The minimum detectable effect for a fixed sample inverts the same formulas
(closed form for a continuous outcome, bisection for a binary one). A fixed
total (--total-n, --total-clusters) is split equally across the arms,
rounding down.

Self-test (python power_calc.py --self-test):
  Continuous outcome, d = 0.20, alpha = 0.05 two-sided, power = 0.80,
  individual randomization: 2 * (1.960 + 0.842)^2 / 0.04 = 392.4, so the
  script returns 393 per arm. Textbook tables that use the t distribution
  give 394 for the same case.
  Binary outcome, p0 = 0.30, p1 = 0.40, same alpha and power: 356 per arm,
  the standard uncorrected two-proportion result.
  Cluster check: d = 0.20 with m = 40 and icc = 0.10 gives DE = 4.9,
  1923 enrolled per arm (392.4 x 4.9 = 1922.8), 49 clusters per arm.
  Four arms, each against control, Bonferroni: alpha 0.05 / 3 = 0.0167 per
  comparison, z = 2.394, so d = 0.20 needs 2 * (2.394 + 0.842)^2 / 0.04
  = 523.5, or 524 per arm.

Examples:
  python power_calc.py --outcome continuous --effect 0.20
  python power_calc.py --outcome binary --p0 0.35 --p1 0.41 --icc 0.05 \
      --cluster-size 40 --attrition 0.10 --r2 0.10
  python power_calc.py --outcome binary --p0 0.35 --p1 0.41 --icc 0.05 \
      --cluster-size 40 --attrition 0.10 --r2 0.10 --clusters-per-arm 30 \
      --sensitivity --true-effect 0.08
  python power_calc.py --outcome binary --p0 0.20 --p1 0.22 --arms 4 \
      --per-period 6000 --periods 1 --true-effect 0.01 --reach 80000
"""
from __future__ import annotations

import argparse
import math
import sys
from typing import List, Optional, Tuple


# ---------------------------------------------------------------------------
# Normal distribution helpers (no scipy)
# ---------------------------------------------------------------------------

def norm_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def norm_pdf(x: float) -> float:
    return math.exp(-0.5 * x * x) / math.sqrt(2.0 * math.pi)


def norm_ppf(p: float) -> float:
    """Inverse normal CDF by bisection; accurate to about 1e-10."""
    if not 0.0 < p < 1.0:
        raise ValueError("probability must be strictly between 0 and 1")
    lo, hi = -40.0, 40.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if norm_cdf(mid) < p:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------------------
# Core formulas
# ---------------------------------------------------------------------------

def n_ind_continuous(d: float, z_a: float, z_b: float) -> float:
    return 2.0 * (z_a + z_b) ** 2 / (d * d)


def n_ind_binary(p0: float, p1: float, z_a: float, z_b: float) -> float:
    pbar = 0.5 * (p0 + p1)
    num = z_a * math.sqrt(2.0 * pbar * (1.0 - pbar)) + z_b * math.sqrt(p0 * (1.0 - p0) + p1 * (1.0 - p1))
    return num * num / (p1 - p0) ** 2


def design_effect(m: float, icc: float) -> float:
    return 1.0 + (m - 1.0) * icc


def inflate(n_ind: float, r2: float, de: float, takeup_diff: float, attrition: float) -> float:
    """Per-arm enrollment needed so the analyzed sample delivers n_ind of information."""
    return n_ind * (1.0 - r2) * de / (takeup_diff ** 2) / (1.0 - attrition)


def deflate(n_enrolled: float, r2: float, de: float, takeup_diff: float, attrition: float) -> float:
    """Information-equivalent individual-level n from an enrolled per-arm sample."""
    return n_enrolled * (takeup_diff ** 2) * (1.0 - attrition) / ((1.0 - r2) * de)


def mdes_continuous(n_eff: float, z_a: float, z_b: float) -> float:
    return (z_a + z_b) * math.sqrt(2.0 / n_eff)


def mdes_binary(p0: float, n_eff: float, z_a: float, z_b: float, direction: str) -> float:
    """Smallest |p1 - p0| detectable with n_eff per arm, by bisection."""
    sign = 1.0 if direction == "increase" else -1.0
    lo, hi = 1e-6, (1.0 - p0 - 1e-6) if sign > 0 else (p0 - 1e-6)
    if hi <= lo:
        return float("nan")
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if n_ind_binary(p0, p0 + sign * mid, z_a, z_b) > n_eff:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def retrodesign(true_effect: float, se: float, z_a: float) -> dict:
    """Gelman and Carlin (2014): power, Type S, and Type M for a true effect and SE.

    The quantities are symmetric in the sign of the effect, so a decrease is
    handled by working with its size."""
    true_effect = abs(true_effect)
    t = true_effect / se
    p_hi = 1.0 - norm_cdf(z_a - t)
    p_lo = norm_cdf(-z_a - t)
    power = p_hi + p_lo
    type_s = p_lo / power if power > 0 else float("nan")
    # E[|estimate| | significant] in closed form from truncated-normal moments.
    a_hi = (z_a * se - true_effect) / se
    a_lo = (-z_a * se - true_effect) / se
    e_hi = true_effect * (1.0 - norm_cdf(a_hi)) + se * norm_pdf(a_hi)
    e_lo = -true_effect * norm_cdf(a_lo) + se * norm_pdf(a_lo)
    exaggeration = (e_hi + e_lo) / (power * true_effect) if power > 0 and true_effect != 0 else float("nan")
    return {"power": power, "type_s": type_s, "type_m": exaggeration}


def n_comparisons(arms: int, comparisons: str) -> int:
    return arms - 1 if comparisons == "control" else arms * (arms - 1) // 2


def alpha_per_comparison(alpha: float, arms: int, comparisons: str, correction: str) -> float:
    c = n_comparisons(arms, comparisons)
    return alpha / c if correction == "bonferroni" and c > 1 else alpha


def times_in_10(p: float) -> str:
    """A probability as a program team would say it."""
    if p >= 0.95:
        return "more than 9 times in 10"
    if p < 0.1:
        return f"about 1 time in {round(1 / p)}" if p > 0 else "almost never"
    n = round(p * 10)
    return f"about {n} time{'' if n == 1 else 's'} in 10"


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------

def fmt_effect(args, value: float) -> str:
    if args.outcome == "binary":
        return f"{100 * value:.1f} pp"
    if args.sd:
        return f"{value * args.sd:.3f} raw ({value:.3f} SD)"
    return f"{value:.3f} SD"


def plain_effect(args, value: float) -> str:
    v = abs(value)
    if args.outcome == "binary":
        return f"{100 * v:.1f} in 100"
    if args.sd:
        return f"{v * args.sd:.3g} on the outcome's own scale ({v:.2f} SD)"
    return f"{v:.2f} SD"


def planned_effect(args) -> float:
    if args.outcome == "binary":
        return args.p1 - args.p0
    return args.effect / args.sd if args.sd else args.effect


def n_ind_for(args, effect: float, z_a: float, z_b: float) -> float:
    if args.outcome == "binary":
        return n_ind_binary(args.p0, args.p0 + effect, z_a, z_b)
    return n_ind_continuous(effect, z_a, z_b)


def required_sample(args, effect: float, icc: float, z_a: float, z_b: float) -> dict:
    de = design_effect(args.cluster_size, icc)
    n_ind = n_ind_for(args, effect, z_a, z_b)
    n = inflate(n_ind, args.r2, de, args.takeup - args.control_takeup, args.attrition)
    return {
        "n_ind": n_ind,
        "de": de,
        "n_per_arm": math.ceil(n),
        "clusters_per_arm": math.ceil(n / args.cluster_size),
    }


def mdes_for(args, n_enrolled: float, icc: float, z_a: float, z_b: float) -> float:
    de = design_effect(args.cluster_size, icc)
    n_eff = deflate(n_enrolled, args.r2, de, args.takeup - args.control_takeup, args.attrition)
    if args.outcome == "binary":
        return mdes_binary(args.p0, n_eff, z_a, z_b, args.direction)
    return mdes_continuous(n_eff, z_a, z_b)


def se_for(args, effect: float, n_enrolled: float, icc: float) -> float:
    de = design_effect(args.cluster_size, icc)
    n_eff = deflate(n_enrolled, args.r2, de, args.takeup - args.control_takeup, args.attrition)
    if args.outcome == "binary":
        p1 = args.p0 + effect
        return math.sqrt((args.p0 * (1 - args.p0) + p1 * (1 - p1)) / n_eff)
    return math.sqrt(2.0 / n_eff)


def fixed_design(args) -> Tuple[Optional[float], Optional[float]]:
    """(people enrolled per arm, clusters per arm or None) for a fixed sample."""
    m = args.cluster_size
    if args.n_per_arm:
        return args.n_per_arm, None
    if args.clusters_per_arm:
        return args.clusters_per_arm * m, args.clusters_per_arm
    if args.total_n:
        return float(math.floor(args.total_n / args.arms)), None
    if args.total_clusters:
        c = math.floor(args.total_clusters / args.arms)
        return c * m, c
    return None, None


def parse_grid(text: Optional[str], default: List[float]) -> List[float]:
    if not text:
        return default
    return [float(x) for x in text.split(",") if x.strip()]


def run(args) -> int:
    comps = n_comparisons(args.arms, args.comparisons)
    alpha_c = alpha_per_comparison(args.alpha, args.arms, args.comparisons, args.correction)
    z_a = norm_ppf(1.0 - alpha_c / 2.0)
    z_b = norm_ppf(args.power)
    effect = planned_effect(args)
    takeup_diff = args.takeup - args.control_takeup
    if takeup_diff <= 0:
        sys.stderr.write("take-up in treatment must exceed take-up in control\n")
        return 2
    fixed, fixed_clusters = fixed_design(args)
    grouped = args.cluster_size > 1
    true_effect = None
    if args.true_effect is not None:
        te = args.true_effect / args.sd if (args.outcome == "continuous" and args.sd) else args.true_effect
        true_effect = math.copysign(abs(te), effect)

    if alpha_c != args.alpha:
        print(f"outcome: {args.outcome}; alpha {args.alpha} two-sided, divided among {comps} comparisons "
              f"(Bonferroni): {alpha_c:.4f} each (z = {z_a:.3f}); power {args.power} (z = {z_b:.3f})")
    else:
        print(f"outcome: {args.outcome}; alpha {args.alpha} two-sided (z = {z_a:.3f}); power {args.power} (z = {z_b:.3f})")
    which = "each arm against control" if args.comparisons == "control" else "every pair of arms"
    print(f"arms: {args.arms}; comparisons: {comps}" + (f" ({which})" if args.arms > 2 else ""))
    if args.outcome == "binary":
        print(f"baseline p0 = {args.p0:.3f}; planned p1 = {args.p1:.3f}; planned effect = {fmt_effect(args, effect)}")
    else:
        print(f"planned effect = {fmt_effect(args, effect)}")
    print(f"cluster size m = {args.cluster_size:g}; icc = {args.icc}; design effect = {design_effect(args.cluster_size, args.icc):.3f}")
    print(f"take-up diff = {takeup_diff:.2f}; attrition = {args.attrition:.2f}; covariate r2 = {args.r2:.2f}")
    print()

    req = required_sample(args, effect, args.icc, z_a, z_b)
    print("REQUIRED SAMPLE for the planned effect" + (", in every comparison" if comps > 1 else ""))
    print(f"  individual-level n per arm (no adjustments): {req['n_ind']:.1f}")
    print(f"  x (1 - r2) = {1 - args.r2:.2f}; x DE = {req['de']:.3f}; / takeup_diff^2 = {takeup_diff ** 2:.3f}; / (1 - attrition) = {1 - args.attrition:.2f}")
    print(f"  enrolled per arm: {req['n_per_arm']} (total across {args.arms} arms: {args.arms * req['n_per_arm']})")
    if grouped:
        print(f"  clusters per arm: {req['clusters_per_arm']} (total across {args.arms} arms: {args.arms * req['clusters_per_arm']})")
    if args.per_period:
        print(f"  at {args.per_period:,.0f} enrolled per period, the total takes {args.arms * req['n_per_arm'] / args.per_period:.1f} periods")
    print()

    if fixed:
        md = mdes_for(args, fixed, args.icc, z_a, z_b)
        rd_plan = retrodesign(effect, se_for(args, effect, fixed, args.icc), z_a)
        print(f"MINIMUM DETECTABLE EFFECT for {fixed:.0f} enrolled per arm"
              + (f" ({fixed_clusters:g} clusters per arm)" if fixed_clusters else "")
              + (", in every comparison" if comps > 1 else ""))
        print(f"  MDES = {fmt_effect(args, md)}")
        if args.outcome == "binary":
            sd0 = math.sqrt(args.p0 * (1 - args.p0))
            print(f"  = {md / sd0:.3f} SD of the baseline outcome (sd = sqrt(p0(1-p0)) = {sd0:.3f})")
        print(f"  power at the planned effect of {fmt_effect(args, effect)}: {rd_plan['power']:.2f}")
        verdict = "CAN" if md <= abs(effect) + 1e-12 else "CANNOT"
        print(f"  verdict: the fixed sample {verdict} detect the planned effect of {fmt_effect(args, effect)} at the stated power")
        print()

        mults = parse_grid(args.sample_grid, [1.0, 2.0, 3.0])
        m = args.cluster_size
        if fixed_clusters:
            base_total, unit = (args.total_clusters or fixed_clusters * args.arms), "clusters"
        else:
            base_total, unit = (args.total_n or fixed * args.arms), "enrolled"
        print(f"OPTIONS: minimum detectable effect in every comparison, by number of arms (rows) and total sample (columns)")
        def col(k: float) -> str:
            label = f"x{k:g} ({base_total * k:,.0f} {unit}"
            if args.per_period and not fixed_clusters:
                label += f"; {base_total * k / args.per_period:.1f} periods"
            return (label + ")").rjust(36)
        print("  " + "arms".ljust(6) + "".join(col(k) for k in mults))
        for k_arms in range(2, args.arms + 1):
            z_k = norm_ppf(1.0 - alpha_per_comparison(args.alpha, k_arms, args.comparisons, args.correction) / 2.0)
            row = f"{k_arms:<6d}"
            for k in mults:
                per_arm = math.floor(base_total * k / k_arms)
                n_arm = per_arm * m if fixed_clusters else per_arm
                row += fmt_effect(args, mdes_for(args, n_arm, args.icc, z_k, z_b)).rjust(36)
            print("  " + row)
        print()

    if args.sensitivity:
        iccs = parse_grid(args.icc_grid, [0.01, 0.05, 0.10, 0.20] if grouped else [args.icc])
        mults = parse_grid(args.effect_grid, [0.5, 0.75, 1.0, 1.5])
        unit = "clusters per arm" if grouped else "enrolled per arm"
        print(f"SENSITIVITY: required {unit} by icc (rows) and effect (columns)")
        header = "icc".ljust(8) + "".join(fmt_effect(args, effect * k).rjust(20) for k in mults)
        print("  " + header)
        for icc in iccs:
            row = f"{icc:<8.3f}"
            for k in mults:
                if args.outcome == "binary" and not 0.0 < args.p0 + effect * k < 1.0:
                    row += "n/a (rate > 1 or < 0)".rjust(22)
                    continue
                r = required_sample(args, effect * k, icc, z_a, z_b)
                row += str(r["clusters_per_arm"] if grouped else r["n_per_arm"]).rjust(20)
            print("  " + row)
        if fixed:
            print(f"  MDES for the fixed sample by icc: "
                  + "; ".join(f"icc {icc:g}: {fmt_effect(args, mdes_for(args, fixed, icc, z_a, z_b))}" for icc in iccs))
        print()

    if true_effect is not None:
        if not fixed:
            print("TYPE S / TYPE M: give a fixed sample (--n-per-arm, --clusters-per-arm, --total-n, or --total-clusters)")
        else:
            se = se_for(args, true_effect, fixed, args.icc)
            rd = retrodesign(true_effect, se, z_a)
            print(f"TYPE S / TYPE M RISK if the true effect is {fmt_effect(args, true_effect)} (Gelman and Carlin 2014)")
            print(f"  standard error of the estimate: {fmt_effect(args, se)}")
            print(f"  power at that true effect: {rd['power']:.2f}")
            print(f"  Type S: P(wrong sign | significant) = {rd['type_s']:.3f}")
            print(f"  Type M: expected |estimate| / true effect, given significance = {rd['type_m']:.2f}")
            print()

    print_plain_words(args, effect, true_effect, req, z_a, z_b, comps, fixed, fixed_clusters)
    return 0


def print_plain_words(args, effect, true_effect, req, z_a, z_b, comps, fixed, fixed_clusters) -> None:
    """The same results as a program team would say them, for the reality check."""
    grouped = args.cluster_size > 1
    lines = []
    change = f"the change planned on: {plain_effect(args, effect)}"
    if args.outcome == "binary":
        change += f" ({100 * args.p0:.1f}% to {100 * args.p1:.1f}%)"
    lines.append(change)
    each = f"each of the {args.arms} arms" if args.arms > 2 else "each arm"
    s = f"to see it {times_in_10(args.power)}, {each} needs about {req['n_per_arm']:,} people"
    if grouped:
        s += f" in {req['clusters_per_arm']:,} groups"
    s += f"; {args.arms * req['n_per_arm']:,} in all"
    if args.per_period:
        s += f", about {args.arms * req['n_per_arm'] / args.per_period:.1f} periods of intake at {args.per_period:,.0f} a period"
    lines.append(s)
    half = required_sample(args, effect / 2.0, args.icc, z_a, z_b)
    lines.append(f"seeing half that change ({plain_effect(args, effect / 2.0)}) would take about "
                 f"{half['n_per_arm'] / req['n_per_arm']:.1f} times as many people per arm ({half['n_per_arm']:,})")
    if comps > 1 and args.correction == "bonferroni":
        lines.append(f"with {comps} comparisons, each one must clear a stricter bar, so that no arm comes out ahead by chance alone")
    if fixed:
        md = mdes_for(args, fixed, args.icc, z_a, z_b)
        size = f"{fixed_clusters:g} groups ({fixed:,.0f} people)" if fixed_clusters else f"{fixed:,.0f} people"
        lines.append(f"with {size} per arm, the smallest change this test would show {times_in_10(args.power)} "
                     f"is {plain_effect(args, md)}")
        cases = [effect] + ([true_effect] if true_effect is not None and abs(true_effect - effect) > 1e-12 else [])
        for te in cases:
            rd = retrodesign(te, se_for(args, te, fixed, args.icc), z_a)
            lines.append(f"if the real change is {plain_effect(args, te)}, this test would show it {times_in_10(rd['power'])}; "
                         f"the rest of the time it would say \"no clear difference\", though the change is real")
            if rd["type_m"] >= 1.1:
                lines.append(f"  a result that does come out significant would show that change, on average, "
                             f"as about {rd['type_m']:.1f} times its real size")
            if rd["type_s"] >= 0.005:
                lines.append(f"  about 1 in {round(1 / rd['type_s'])} of those significant results would point the wrong way")
    if args.reach:
        if args.outcome == "binary":
            more = "more" if effect > 0 else "fewer"
            lines.append(f"across {args.reach:,.0f} people, a change of {plain_effect(args, effect)} is about "
                         f"{round(args.reach * abs(effect)):,} {more} people")
        else:
            lines.append("--reach applies to a yes-or-no outcome only")
    print("IN PLAIN WORDS (for the reality check; translate 'arm' into the team's word, such as version)")
    for line in lines:
        print(("      " if line.startswith("  ") else "  - ") + line.strip())
    print()


def self_test() -> int:
    z_a, z_b = norm_ppf(0.975), norm_ppf(0.80)
    checks = []
    n1 = math.ceil(n_ind_continuous(0.20, z_a, z_b))
    checks.append(("continuous d=0.20 -> 393 per arm", n1 == 393, n1))
    n2 = math.ceil(n_ind_binary(0.30, 0.40, z_a, z_b))
    checks.append(("binary 0.30 -> 0.40 -> 356 per arm", n2 == 356, n2))
    de = design_effect(40, 0.10)
    n3 = math.ceil(n_ind_continuous(0.20, z_a, z_b) * de)
    checks.append(("cluster m=40 icc=0.10 -> DE 4.9, 1923 per arm, 49 clusters", abs(de - 4.9) < 1e-9 and n3 == 1923 and math.ceil(n3 / 40) == 49, (de, n3, math.ceil(n3 / 40))))
    md = mdes_continuous(393, z_a, z_b)
    checks.append(("MDES at 393 per arm -> 0.200 SD", abs(md - 0.20) < 0.001, round(md, 4)))
    rd = retrodesign(0.20, 0.20 / 2.802, z_a)
    checks.append(("retrodesign power ~0.80 when effect = 2.80 SE", abs(rd["power"] - 0.80) < 0.005, round(rd["power"], 3)))
    neg = retrodesign(-0.20, 0.20 / 2.802, z_a)
    checks.append(("retrodesign is the same for a decrease", all(abs(neg[k] - rd[k]) < 1e-12 for k in ("power", "type_s", "type_m")), (round(neg["type_s"], 4), round(neg["type_m"], 3))))
    comps = (n_comparisons(2, "control"), n_comparisons(4, "control"), n_comparisons(4, "all"))
    checks.append(("comparisons: 2 arms -> 1; 4 arms -> 3 against control, 6 pairs", comps == (1, 3, 6), comps))
    a4 = alpha_per_comparison(0.05, 4, "control", "bonferroni")
    z4 = norm_ppf(1.0 - a4 / 2.0)
    n4 = math.ceil(n_ind_continuous(0.20, z4, z_b))
    checks.append(("4 arms against control, Bonferroni: z 2.394, d=0.20 -> 524 per arm", abs(z4 - 2.394) < 0.001 and n4 == 524, (round(z4, 4), n4)))
    checks.append(("no correction keeps alpha 0.05", alpha_per_comparison(0.05, 4, "control", "none") == 0.05, alpha_per_comparison(0.05, 4, "control", "none")))
    words = (times_in_10(0.52), times_in_10(0.12), times_in_10(0.06), times_in_10(0.97))
    checks.append(("plain probabilities", words == ("about 5 times in 10", "about 1 time in 10", "about 1 time in 17", "more than 9 times in 10"), words))
    ok = True
    for label, passed, got in checks:
        print(("PASS " if passed else "FAIL ") + label + f" (got {got})")
        ok = ok and passed
    print("self-test " + ("passed" if ok else "FAILED"))
    return 0 if ok else 1


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter, epilog="\n".join(__doc__.split("\n\n")[1:]))
    g = ap.add_argument_group("outcome and the change planned on")
    g.add_argument("--outcome", choices=["continuous", "binary"], help="outcome type: binary (yes-or-no) or continuous (measured)")
    g.add_argument("--p0", type=float, help="binary: rate now, in the control or current-version arm (0-1)")
    g.add_argument("--p1", type=float, help="binary: rate with the change planned on (0-1); below --p0 for a decrease")
    g.add_argument("--effect", type=float, help="continuous: planned effect in SD units, or raw units if --sd is given")
    g.add_argument("--sd", type=float, help="continuous: outcome SD, so --effect and --true-effect are read as raw units")
    g.add_argument("--direction", choices=["increase", "decrease"], default="increase", help="binary: set from --p0 and --p1; kept for older commands")
    g = ap.add_argument_group("design")
    g.add_argument("--arms", type=int, default=2, help="number of arms, counting control or the current version (default 2)")
    g.add_argument("--comparisons", choices=["control", "all"], default="control", help="with more than two arms: each arm against control (default) or every pair")
    g.add_argument("--correction", choices=["bonferroni", "none"], default="bonferroni", help="with more than one comparison: divide alpha among them (default) or not")
    g.add_argument("--alpha", type=float, default=0.05, help="two-sided significance level for the whole test (default 0.05)")
    g.add_argument("--power", type=float, default=0.80, help="target power for each comparison (default 0.80)")
    g.add_argument("--cluster-size", type=float, default=1, help="people measured per group (default 1 = individual randomization)")
    g.add_argument("--icc", type=float, default=0.0, help="intracluster correlation (default 0)")
    g = ap.add_argument_group("adjustments")
    g.add_argument("--takeup", type=float, default=1.0, help="share of the treatment arm that takes up the treatment (default 1)")
    g.add_argument("--control-takeup", type=float, default=0.0, help="share of the control arm that gets the treatment anyway (default 0)")
    g.add_argument("--attrition", type=float, default=0.0, help="share of enrolled people lost before outcome measurement (default 0)")
    g.add_argument("--r2", type=float, default=0.0, help="share of outcome variance explained by covariates (default 0)")
    g = ap.add_argument_group("a fixed sample (give one): reports the smallest detectable effect and the options table")
    g.add_argument("--total-n", type=float, help="people enrolled in the whole test, split equally across the arms")
    g.add_argument("--total-clusters", type=float, help="groups in the whole test (with --cluster-size), split equally across the arms")
    g.add_argument("--n-per-arm", type=float, help="people enrolled per arm")
    g.add_argument("--clusters-per-arm", type=float, help="groups per arm (with --cluster-size)")
    g.add_argument("--periods", type=float, help="periods the test will run (with --per-period); the total is their product")
    g.add_argument("--per-period", type=float, help="people enrolled each period (week, month); also states sample sizes as time to enroll")
    g = ap.add_argument_group("reports")
    g.add_argument("--sensitivity", action="store_true", help="print the required sample over an icc x effect grid")
    g.add_argument("--icc-grid", help="comma-separated icc values for --sensitivity")
    g.add_argument("--effect-grid", help="comma-separated multipliers of the planned effect for --sensitivity (default 0.5,0.75,1,1.5)")
    g.add_argument("--sample-grid", help="comma-separated multiples of the fixed total for the options table (default 1,2,3)")
    g.add_argument("--true-effect", type=float, help="Type S / Type M risk if this is the true effect (needs a fixed sample); give its size, without a sign")
    g.add_argument("--reach", type=float, help="binary: people the program would reach at scale, to state the planned change as a number of people")
    ap.add_argument("--self-test", action="store_true", help="run the known-case checks and exit")
    args = ap.parse_args(argv)

    if args.self_test:
        return self_test()
    if not args.outcome:
        ap.error("--outcome is required (or use --self-test)")
    if args.outcome == "binary":
        if args.p0 is None or args.p1 is None:
            ap.error("binary outcome needs --p0 and --p1")
        if not (0 < args.p0 < 1 and 0 < args.p1 < 1) or args.p0 == args.p1:
            ap.error("--p0 and --p1 must be between 0 and 1 and differ")
        args.direction = "decrease" if args.p1 < args.p0 else "increase"
    else:
        if args.effect is None or args.effect == 0:
            ap.error("continuous outcome needs a non-zero --effect")
    if not (0 < args.alpha < 1 and 0 < args.power < 1):
        ap.error("--alpha and --power must be between 0 and 1")
    if args.arms < 2:
        ap.error("--arms must be at least 2")
    if args.cluster_size < 1 or not (0 <= args.icc < 1):
        ap.error("--cluster-size must be >= 1 and --icc in [0, 1)")
    if not (0 <= args.attrition < 1 and 0 <= args.r2 < 1):
        ap.error("--attrition and --r2 must be in [0, 1)")
    if sum(x is not None for x in (args.n_per_arm, args.clusters_per_arm, args.total_n, args.total_clusters, args.periods)) > 1:
        ap.error("give one fixed sample: --n-per-arm, --clusters-per-arm, --total-n, --total-clusters, or --periods")
    for name in ("n_per_arm", "clusters_per_arm", "total_n", "total_clusters", "reach", "per_period", "periods"):
        value = getattr(args, name)
        if value is not None and value <= 0:
            ap.error(f"--{name.replace('_', '-')} must be positive")
    if args.periods:
        if not args.per_period:
            ap.error("--periods needs --per-period")
        args.total_n = args.per_period * args.periods
    if (args.clusters_per_arm or args.total_clusters) and args.cluster_size <= 1:
        ap.error("--clusters-per-arm and --total-clusters need --cluster-size above 1")
    if args.total_n and math.floor(args.total_n / args.arms) < 1:
        ap.error("--total-n is too small for that many arms")
    if args.total_clusters and math.floor(args.total_clusters / args.arms) < 1:
        ap.error("--total-clusters is too small for that many arms")
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
