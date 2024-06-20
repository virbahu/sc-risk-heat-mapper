import numpy as np

SCENARIOS = {
    "pandemic": {"supply_shock": 0.4, "demand_shock": 1.5, "lt_mult": 3.0, "duration_weeks": 26, "prob": 0.02},
    "port_closure": {"supply_shock": 0.1, "demand_shock": 1.0, "lt_mult": 2.5, "duration_weeks": 8, "prob": 0.05},
    "supplier_bankruptcy": {"supply_shock": 0.0, "demand_shock": 1.0, "lt_mult": 4.0, "duration_weeks": 12, "prob": 0.03},
    "natural_disaster": {"supply_shock": 0.3, "demand_shock": 0.7, "lt_mult": 2.0, "duration_weeks": 4, "prob": 0.08},
    "cyber_attack": {"supply_shock": 0.5, "demand_shock": 1.0, "lt_mult": 1.5, "duration_weeks": 2, "prob": 0.10},
    "geopolitical": {"supply_shock": 0.3, "demand_shock": 0.9, "lt_mult": 2.0, "duration_weeks": 16, "prob": 0.06},
    "tariff_shock": {"supply_shock": 0.1, "demand_shock": 0.85, "lt_mult": 1.3, "duration_weeks": 52, "prob": 0.15},
}

def stress_test(baseline, n_sims=5000, seed=42):
    """Monte Carlo stress test across disruption scenarios."""
    rng = np.random.default_rng(seed)
    results = {}
    for name, sc in SCENARIOS.items():
        losses = []
        for _ in range(n_sims):
            if rng.random() >= sc["prob"]: losses.append(0); continue
            lost_rev = baseline["weekly_revenue"] * (1 - sc["supply_shock"]) * sc["duration_weeks"]
            extra_cost = baseline["weekly_cost"] * sc["lt_mult"] * sc["duration_weeks"] * 0.1
            losses.append(lost_rev + extra_cost)
        losses = np.array(losses)
        results[name] = {
            "expected_loss": round(np.mean(losses), 0),
            "p95_loss": round(np.percentile(losses, 95), 0),
            "max_loss": round(np.max(losses), 0),
            "prob": f"{sc['prob']*100:.0f}%"
        }
    return dict(sorted(results.items(), key=lambda x: -x[1]["expected_loss"]))

if __name__ == "__main__":
    baseline = {"weekly_revenue": 500000, "weekly_cost": 350000}
    results = stress_test(baseline)
    print("Supply Chain Risk Stress Test Results:")
    print(f"{'Scenario':<25} {'E[Loss]':>12} {'P95 Loss':>12} {'Max Loss':>12} {'Prob':>6}")
    print("-" * 70)
    for name, r in results.items():
        print(f"{name:<25} ${r['expected_loss']:>10,.0f} ${r['p95_loss']:>10,.0f} ${r['max_loss']:>10,.0f} {r['prob']:>6}")
