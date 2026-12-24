"""Asset inventory risk scoring for ISO/IEC 27001:2022 A.5.9."""

def _clamp(v):
    return max(1, min(5, int(v)))

def risk_level(score):
    if score >= 20: return "Critical"
    if score >= 12: return "High"
    if score >= 6: return "Medium"
    return "Low"

def score_asset(asset):
    likelihood = _clamp(asset.get("likelihood", 1))
    impact = _clamp(asset.get("impact", 1))
    score = likelihood * impact
    cia = [_clamp(asset.get(k, 1)) for k in ("confidentiality", "integrity", "availability")]
    return {
        "name": asset.get("name", "unnamed"),
        "owner": asset.get("owner", ""),
        "classification": asset.get("classification", ""),
        "likelihood": likelihood, "impact": impact,
        "risk_score": score, "risk_level": risk_level(score),
        "cia_criticality": max(cia),
    }

def analyze(data):
    assets = data.get("assets", []) if isinstance(data, dict) else data
    scored = sorted((score_asset(a) for a in assets), key=lambda x: -x["risk_score"])
    counts = {lvl: sum(1 for s in scored if s["risk_level"] == lvl)
              for lvl in ("Low", "Medium", "High", "Critical")}
    return {
        "total_assets": len(scored),
        "counts_by_level": counts,
        "average_risk": round(sum(s["risk_score"] for s in scored) / len(scored), 2) if scored else 0,
        "top_risks": [s["name"] for s in scored[:3]],
        "assets_without_owner": [s["name"] for s in scored if not s["owner"]],
        "assets_without_classification": [s["name"] for s in scored if not s["classification"]],
        "assets": scored,
    }
