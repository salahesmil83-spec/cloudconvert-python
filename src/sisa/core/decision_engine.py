def analyze_metrics(metrics: dict) -> dict:
    """Simple decision engine based on thresholds."""
    recommendations = []
    total_files = metrics.get("total_files", 0)
    if total_files > 1000:
        recommendations.append({"action": "recommend_split", "reason": "large number of files"})
    if metrics.get("by_ext", {}).get(".zip", 0) > 5:
        recommendations.append({"action": "inspect_binaries", "reason": "many archives present"})
    return {"recommendations": recommendations}
