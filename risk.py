def make_result(reasons, base_score=5):
    # Transparent prototype scoring: each detected indicator adds points.
    score = min(100, base_score + len(reasons) * 18)
    if score >= 60:
        level = "High"
    elif score >= 30:
        level = "Medium"
    else:
        level = "Low"
    return {"risk_score": score, "risk_level": level, "reasons": reasons}
