"""
BizExpert Recommendation & Explanation Engine
==============================================
Transforms fired rules into structured recommendations with explanations.
"""

from typing import Optional


OPERATOR_LABELS = {
    'gt': 'greater than',
    'lt': 'less than',
    'gte': 'greater than or equal to',
    'lte': 'less than or equal to',
    'eq': 'equal to',
    'neq': 'not equal to',
}


def _build_explanation(rule: dict, facts: dict) -> str:
    """
    Build a human-readable explanation for why this rule was triggered.
    Uses the rule's explanation_template and substitutes {field} tokens
    with actual fact values.
    """
    template: str = rule.get('explanation_template', '')

    # Substitute {field_name} tokens with actual values from facts
    for key, val in facts.items():
        if isinstance(val, float):
            token_val = f"{val:,.2f}"
        else:
            token_val = str(val)
        template = template.replace('{' + key + '}', token_val)

    # Append condition details
    conditions = rule.get('conditions', [])
    if conditions:
        lines = ['\n\nTriggered Conditions:']
        for cond in conditions:
            field = cond['field_name']
            op_label = OPERATOR_LABELS.get(cond['operator'], cond['operator'])
            threshold = cond['value']
            actual = facts.get(field, 'N/A')
            if isinstance(actual, float):
                actual = f"{actual:,.2f}"
            lines.append(
                f"  • {field.replace('_', ' ').title()} is {op_label} {threshold}"
                f"  (actual: {actual})"
            )
        template += '\n'.join(lines)

    return template


def build_recommendation(rule: dict, facts: dict) -> dict:
    """
    Given a fired rule dict and the working-memory facts, build a
    complete recommendation record.
    """
    explanation = _build_explanation(rule, facts)

    # Collect the specific fact values relevant to this rule's conditions
    relevant_inputs = {}
    for cond in rule.get('conditions', []):
        field = cond['field_name']
        if field in facts:
            relevant_inputs[field] = facts[field]

    return {
        'rule_id': rule['rule_id'],
        'rule_name': rule['rule_name'],
        'problem': rule['description'],
        'action': rule['recommendation'],
        'explanation': explanation,
        'priority': rule['priority'],
        'risk_level': rule['risk_level'],
        'input_values': relevant_inputs,
    }


def build_all_recommendations(fired_rules: list, facts: dict) -> list:
    """Build recommendations for all fired rules."""
    recommendations = []
    for rule in fired_rules:
        recommendations.append(build_recommendation(rule, facts))
    return recommendations


def determine_overall_status(recommendations: list, module: str) -> dict:
    """
    Determine the overall health status and highest risk level
    from a list of recommendations.
    """
    if not recommendations:
        return {'status': 'Healthy', 'risk_level': 'low'}

    risk_order = {'low': 1, 'medium': 2, 'high': 3, 'critical': 4}
    max_risk = max(
        (r.get('risk_level', 'low') for r in recommendations),
        key=lambda x: risk_order.get(x, 0),
        default='low'
    )

    status_map = {
        'low': 'Needs Attention',
        'medium': 'Moderate Risk',
        'high': 'High Risk',
        'critical': 'Critical Risk',
    }

    return {
        'status': status_map.get(max_risk, 'Needs Attention'),
        'risk_level': max_risk,
    }

