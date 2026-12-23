# SPDX-License-Identifier: MIT
"""Reproduce Tables 1 and 2 of "Procedural Justice in Bug Bounty Review"
(https://doi.org/10.5281/zenodo.25537948).
All parameters are illustrative assumptions, not data from any platform."""

from dataclasses import dataclass, replace
from decimal import Decimal as D


@dataclass(frozen=True)
class Scenario:
    p_b: D
    p_d: D
    p_k: D
    bounty: D
    cost: D
    delay: D
    p_dispute: D
    dispute_cost: D
    fee: D = D("25")
    credit_value: D = D(".4")
    rate: D = D(".1")
    p_win_given_dispute: D = D(".5")

    @property
    def base_credit(self):
        return self.p_b + self.p_d + self.p_k

    @property
    def dispute_credit(self):
        return self.p_dispute * self.p_win_given_dispute

    @property
    def overlap_bounds(self):
        a, b = self.base_credit, self.dispute_credit
        return max(D(0), a + b - 1), min(a, b)


SCENARIOS = {
    "A": Scenario(*map(D, (".10", ".04", ".01", "75000", "1000", ".25", ".02", "500"))),
    "B": Scenario(*map(D, (".08", ".05", ".02", "50000", "1200", ".50", ".03", "800"))),
    "C": Scenario(*map(D, (".08", ".05", ".02", "50000", "1200", "2", ".03", "800"))),
    "D": Scenario(*map(D, (".02", ".06", ".03", "25000", "1800", "1", ".12", "1500"))),
    "E": Scenario(*map(D, (".04", ".06", ".03", "50000", "1200", ".50", ".06", "800"))),
}
BASELINE_1 = {
    "A": ("6290.01", "10583.19"),
    "B": ("2566.50", "16352.90"),
    "C": ("2058.44", "18866.17"),
    "D": ("-1548.75", "110181.50"),
    "E": ("635.53", "33336.39"),
}
TABLE_2 = {
    0: ("10000.00", 200000, 0, 750000, 0, 950000),
    10: ("5555.56", 111111, 36000, 416667, 3200, 566978),
    15: ("4545.45", 90909, 81000, 340909, 7200, 520018),
    20: ("3846.15", 76923, 144000, 288462, 12800, 522185),
    25: ("3333.33", 66667, 225000, 250000, 20000, 561667),
    50: ("2000.00", 40000, 900000, 150000, 80000, 1170000),
}

TABLE_1 = {
    "A": ("6289.91", "6290.01", "10583.19", "10584.21"),
    "B": ("2566.35", "2566.50", "16352.90", "16354.86"),
    "C": ("2058.29", "2058.44", "18866.17", "18868.44"),
    "D": ("-1549.35", "-1548.75", "110181.50", "110214.50"),
    "E": ("635.23", "635.53", "33336.39", "33344.26"),
}


def economics(scenario, overlap=None):
    """Return W and B* for one submission (Table 1), assuming D=K=0."""
    s = scenario
    if overlap is None:
        # No overlap deducted: the upper end of each W interval.
        deduction = D(0)
    else:
        low, high = s.overlap_bounds
        if not low <= overlap <= high:
            raise ValueError("infeasible overlap between refund events")
        deduction = overlap
    probability = s.base_credit + s.dispute_credit - deduction
    discount = (1 + s.rate) ** s.delay
    net_cost = s.cost + s.fee + s.p_dispute * s.dispute_cost - s.credit_value * s.fee * probability
    return s.p_b * s.bounty / discount - net_cost, net_cost * discount / s.p_b


def table_2(fee):
    n = D(10000) / (1 + D(".08") * fee)
    fraction_squared = (D(fee) / 50) ** 2
    costs = (20 * n, 30000 * 30 * fraction_squared, 5000 * D(".015") * n, 10000 * 8 * fraction_squared)
    # Round totals from unrounded inputs, not from displayed cells.
    return f"{n:.2f}", *(round(value) for value in costs), round(sum(costs))


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def interval_values(scenario):
    low, high = scenario.overlap_bounds
    max_w, min_threshold = economics(scenario, low)
    min_w, max_threshold = economics(scenario, high)
    return min_w, max_w, min_threshold, max_threshold


def verify():
    for label, s in SCENARIOS.items():
        require(tuple(f"{v:.2f}" for v in economics(s)) == BASELINE_1[label], f"Table 1 baseline {label}")
        require(tuple(f"{v:.2f}" for v in interval_values(s)) == TABLE_1[label],
                f"Table 1 interval {label}")
        low, high = s.overlap_bounds
        for overlap in (low, high):
            _, threshold = economics(s, overlap)
            require(abs(economics(replace(s, bounty=threshold), overlap)[0]) < D("1e-20"), f"break-even {label}")
            require(D(0) <= s.base_credit + s.dispute_credit - overlap <= D(1), f"credit probability {label}")
    for fee, expected in TABLE_2.items():
        require(table_2(fee) == expected, f"Table 2 fee={fee}")

    base = SCENARIOS["B"]
    low, high = base.overlap_bounds
    require((low, high) == (D(0), D(".015")), "base overlap limits")
    require(economics(base, low) == economics(base), "no-overlap formula equals disjoint case")
    require(economics(base, low)[0] - economics(base, high)[0] == D(".15"), "maximal overlap")
    no_fee = replace(base, fee=D(0))
    require(economics(no_fee, low) == economics(no_fee, high), "zero fee independence")
    require(f"{economics(no_fee, low)[0]:.2f}" == "2589.85", "baseline no fee")
    no_dispute = replace(base, p_dispute=D(0))
    require(no_dispute.overlap_bounds == (D(0), D(0)), "no dispute has zero overlap")
    require(economics(no_dispute, D(0)) == economics(no_dispute), "no dispute means no correction")
    require(economics(base, high)[0] > economics(SCENARIOS["C"], high)[0], "delay reduces W")
    for overlap in (low, high):
        delay_delta = economics(base, overlap)[0] - economics(SCENARIOS["C"], overlap)[0]
        require(f"{delay_delta:.2f}" == "508.07", "B-C rounded after subtraction")
    forced = replace(base, p_b=D(".90"), p_dispute=D(".40"))
    require(forced.overlap_bounds == (D(".17"), D(".20")), "positive minimum overlap")
    try:
        economics(forced, D(0))
    except ValueError:
        pass
    else:
        raise RuntimeError("infeasible zero overlap accepted")


if __name__ == "__main__":
    verify()
    print("PASS: Table 1 (5 scenarios), Table 2 (6 fee levels), B-C = 508.07 USD")
    print("Scenario | W range, USD | B* range, USD")
    for label, s in SCENARIOS.items():
        min_w, max_w, min_threshold, max_threshold = interval_values(s)
        print(
            f"{label} | {min_w:.2f} to {max_w:.2f} | {min_threshold:.2f} to {max_threshold:.2f}"
        )
