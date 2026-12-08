"""Expert System Module – Business Risk Analysis"""

from app.expert.inference_engine import InferenceEngine
from app.expert.recommendation_engine import build_all_recommendations, determine_overall_status
from app.models import SystemSetting


DEFAULT_THRESHOLDS = {
    'risk_low_max': 4.0,
    'risk_medium_max': 9.0,
    'risk_high_max': 16.0,
}


def classify_risk(score: float, org_id=None) -> str:
    """Classify risk score into LOW / MEDIUM / HIGH / CRITICAL."""
    low_max = float(_get_setting('risk_low_max', org_id, DEFAULT_THRESHOLDS['risk_low_max']))
    med_max = float(_get_setting('risk_medium_max', org_id, DEFAULT_THRESHOLDS['risk_medium_max']))
    high_max = float(_get_setting('risk_high_max', org_id, DEFAULT_THRESHOLDS['risk_high_max']))

    if score <= low_max:
        return 'low'
    elif score <= med_max:
        return 'medium'
    elif score <= high_max:
        return 'high'
    else:
        return 'critical'


def _get_setting(key, org_id, default):
    try:
        s = SystemSetting.query.filter_by(key=key, organization_id=org_id).first()
        if s:
            return s.value
        s = SystemSetting.query.filter_by(key=key, organization_id=None).first()
        return s.value if s else default
    except Exception:
        return default


def analyze_risk(data: dict, org_id=None) -> dict:
    """
    Evaluate risk metrics using configured probability and impact inputs.
    """
    risks_input = data.get('risks', [])
    assessed_risks = []

    for risk in risks_input:
        probability = float(risk.get('probability', 1))
        impact = float(risk.get('impact', 1))
        score = probability * impact
        classification = classify_risk(score, org_id)

        assessed_risks.append({
            'risk_category': risk.get('risk_category', 'General'),
            'risk_name': risk.get('risk_name', 'Unknown Risk'),
            'probability': probability,
            'impact': impact,
            'risk_score': round(score, 2),
            'classification': classification,
            'mitigation': risk.get('mitigation', ''),
            'explanation': (
                f"Risk score of {score:.2f} (probability {probability} × impact {impact}) "
                f"classifies this as {classification.upper()} risk."
            ),
        })

    # Also run inference engine on the aggregated risk facts
    total_critical = sum(1 for r in assessed_risks if r['classification'] == 'critical')
    total_high = sum(1 for r in assessed_risks if r['classification'] == 'high')
    max_score = max((r['risk_score'] for r in assessed_risks), default=0)

    facts = {
        'total_risks': len(assessed_risks),
        'critical_risk_count': total_critical,
        'high_risk_count': total_high,
        'max_risk_score': max_score,
    }

    engine = InferenceEngine('risk')
    fired_rules = engine.run(facts)
    recommendations = build_all_recommendations(fired_rules, facts)
    overall = determine_overall_status(recommendations, 'risk')

    return {
        'module': 'risk',
        'input_data': data,
        'calculated_data': facts,
        'assessed_risks': assessed_risks,
        'fired_rules': fired_rules,
        'recommendations': recommendations,
        'overall_status': overall['status'],
        'risk_level': overall['risk_level'],
        'rules_triggered_count': len(fired_rules),
    }

