# sustainability_metrics_ak17/metrics.py

from datetime import date

DEFAULT_METRICS = ["yield", "energy", "water", "score"]

def calculate_facility_metrics(
    batches,
    metrics_to_calculate=None,
    metric_weights=None
):
    """
    Calculate sustainability metrics for a facility (or any set of batches).

    Arguments:
    - batches: list of dicts with keys:
        'output_kg', 'yield_percent', 'energy_per_kg', 'water_per_kg', 'sustainability_score'
    - metrics_to_calculate: list of metrics to include (default all)
      Options: "yield", "energy", "water", "score"
    - metric_weights: dict specifying weight for each metric when calculating weighted score
      Example: {"yield": 0.3, "energy": 0.2, "water": 0.2, "score": 0.3}
    """

    if metrics_to_calculate is None:
        metrics_to_calculate = DEFAULT_METRICS

    if metric_weights is None:
        metric_weights = {m: 1 for m in metrics_to_calculate}

    if not batches:
        return {
            "total_output": 0,
            **{f"avg_{m}": 0 for m in metrics_to_calculate},
        }

    total_output = sum(b.get("output_kg", 0) for b in batches)
    results = {}

    if "yield" in metrics_to_calculate:
        results["avg_yield"] = sum(b.get("yield_percent", 0) for b in batches) / len(batches)
    if "energy" in metrics_to_calculate:
        results["avg_energy"] = sum(b.get("energy_per_kg", 0) for b in batches) / len(batches)
    if "water" in metrics_to_calculate:
        results["avg_water"] = sum(b.get("water_per_kg", 0) for b in batches) / len(batches)
    if "score" in metrics_to_calculate:
        results["avg_score"] = sum(
            b.get("sustainability_score", 0) * metric_weights.get("score", 1) for b in batches
        ) / len(batches)

    # Weighted average of other metrics
    other_metrics = [m for m in metrics_to_calculate if m != "score"]
    if other_metrics:
        weighted_sum = sum(results[f"avg_{m}"] * metric_weights.get(m, 1) for m in other_metrics)
        total_weight = sum(metric_weights.get(m, 1) for m in other_metrics)
        results["weighted_avg_score"] = weighted_sum / total_weight if total_weight else 0

    results["total_output"] = total_output
    return results
