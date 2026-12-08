"""Expert System Module – Financial Analysis"""

from app.expert.inference_engine import InferenceEngine
from app.expert.recommendation_engine import build_all_recommendations, determine_overall_status


def safe_div(numerator, denominator, fallback=0.0):
    """Safe division helper."""
    try:
        if float(denominator) == 0:
            return fallback
        return float(numerator) / float(denominator)
    except (TypeError, ValueError):
        return fallback


def analyze_financial(data: dict) -> dict:
    """
    Compute financial KPIs and run the inference engine.
    """
    revenue = float(data.get('monthly_revenue', 0))
    expenses = float(data.get('monthly_expenses', 0))
    operating_costs = float(data.get('operating_costs', 0))
    outstanding_payments = float(data.get('outstanding_payments', 0))
    prev_revenue = float(data.get('prev_revenue', 0))
    prev_expenses = float(data.get('prev_expenses', 0))

    # ── Derived KPIs ──
    net_profit = revenue - expenses
    profit_margin = safe_div(net_profit, revenue) * 100  # percentage

    revenue_growth = safe_div(revenue - prev_revenue, prev_revenue) * 100
    expense_growth = safe_div(expenses - prev_expenses, prev_expenses) * 100

    # Outstanding ratio: outstanding payments as % of revenue
    outstanding_ratio = safe_div(outstanding_payments, revenue) * 100

    # Is in loss?
    is_in_loss = 1 if net_profit < 0 else 0

    facts = {
        'monthly_revenue': revenue,
        'monthly_expenses': expenses,
        'operating_costs': operating_costs,
        'outstanding_payments': outstanding_payments,
        'prev_revenue': prev_revenue,
        'prev_expenses': prev_expenses,
        'net_profit': net_profit,
        'profit_margin': profit_margin,
        'revenue_growth': revenue_growth,
        'expense_growth': expense_growth,
        'outstanding_ratio': outstanding_ratio,
        'is_in_loss': is_in_loss,
    }

    engine = InferenceEngine('financial')
    fired_rules = engine.run(facts)
    recommendations = build_all_recommendations(fired_rules, facts)
    overall = determine_overall_status(recommendations, 'financial')

    return {
        'module': 'financial',
        'input_data': data,
        'calculated_data': facts,
        'fired_rules': fired_rules,
        'recommendations': recommendations,
        'overall_status': overall['status'],
        'risk_level': overall['risk_level'],
        'rules_triggered_count': len(fired_rules),
        'summary': {
            'net_profit': net_profit,
            'profit_margin': round(profit_margin, 2),
            'revenue_growth': round(revenue_growth, 2),
            'expense_growth': round(expense_growth, 2),
        },
    }

