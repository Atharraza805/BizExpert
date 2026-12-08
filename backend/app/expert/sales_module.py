"""Expert System Module – Sales & Marketing Analysis"""

from app.expert.inference_engine import InferenceEngine
from app.expert.recommendation_engine import build_all_recommendations, determine_overall_status


def safe_div(n, d, fallback=0.0):
    try:
        d = float(d)
        return float(n) / d if d != 0 else fallback
    except (TypeError, ValueError):
        return fallback


def analyze_sales(data: dict) -> dict:
    """Compute sales KPIs and run the inference engine."""

    current_sales = float(data.get('current_sales', 0))
    prev_sales = float(data.get('prev_sales', 0))
    marketing_expenses = float(data.get('marketing_expenses', 0))
    prev_marketing_expenses = float(data.get('prev_marketing_expenses', 0))
    total_customers = float(data.get('total_customers', 0))
    converted_customers = float(data.get('converted_customers', 0))
    customer_complaints = float(data.get('customer_complaints', 0))
    prev_complaints = float(data.get('prev_complaints', 0))
    feedback_score = float(data.get('feedback_score', 0))
    prev_feedback_score = float(data.get('prev_feedback_score', 0))

    # ── Derived KPIs ──
    sales_growth = safe_div(current_sales - prev_sales, prev_sales) * 100
    conversion_rate = safe_div(converted_customers, total_customers) * 100
    marketing_expense_ratio = safe_div(marketing_expenses, current_sales) * 100
    marketing_growth = safe_div(marketing_expenses - prev_marketing_expenses, prev_marketing_expenses) * 100
    complaint_growth = safe_div(customer_complaints - prev_complaints, prev_complaints) * 100
    feedback_change = feedback_score - prev_feedback_score

    # Ineffective marketing: marketing increased but sales stagnant/declined
    marketing_ineffective = 1 if (marketing_growth > 10 and sales_growth <= 0) else 0

    facts = {
        'current_sales': current_sales,
        'prev_sales': prev_sales,
        'marketing_expenses': marketing_expenses,
        'prev_marketing_expenses': prev_marketing_expenses,
        'total_customers': total_customers,
        'converted_customers': converted_customers,
        'customer_complaints': customer_complaints,
        'prev_complaints': prev_complaints,
        'feedback_score': feedback_score,
        'prev_feedback_score': prev_feedback_score,
        'sales_growth': sales_growth,
        'conversion_rate': conversion_rate,
        'marketing_expense_ratio': marketing_expense_ratio,
        'marketing_growth': marketing_growth,
        'complaint_growth': complaint_growth,
        'feedback_change': feedback_change,
        'marketing_ineffective': marketing_ineffective,
    }

    engine = InferenceEngine('sales')
    fired_rules = engine.run(facts)
    recommendations = build_all_recommendations(fired_rules, facts)
    overall = determine_overall_status(recommendations, 'sales')

    return {
        'module': 'sales',
        'input_data': data,
        'calculated_data': facts,
        'fired_rules': fired_rules,
        'recommendations': recommendations,
        'overall_status': overall['status'],
        'risk_level': overall['risk_level'],
        'rules_triggered_count': len(fired_rules),
        'summary': {
            'sales_growth': round(sales_growth, 2),
            'conversion_rate': round(conversion_rate, 2),
            'marketing_expense_ratio': round(marketing_expense_ratio, 2),
        },
    }

