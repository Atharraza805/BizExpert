"""Expert System Module – Inventory Analysis"""

import numpy as np
from datetime import date, timedelta
from app.expert.inference_engine import InferenceEngine
from app.expert.recommendation_engine import build_all_recommendations, determine_overall_status


def analyze_inventory(data: dict) -> dict:
    """
    Compute derived facts for inventory and run the inference engine.

    Parameters
    ----------
    data : dict  – raw form input from the client

    Returns
    -------
    dict with facts, fired_rules, recommendations, and overall_status
    """
    # ── Computed Facts ──
    current_stock = float(data.get('current_stock', 0))
    min_stock = float(data.get('min_stock', 0))
    max_stock = float(data.get('max_stock', 0))
    monthly_sales = float(data.get('monthly_sales', 0))
    avg_daily_demand = float(data.get('avg_daily_demand', 0))

    # Stock deficit / surplus
    stock_deficit = max(0, min_stock - current_stock)
    stock_surplus = max(0, current_stock - max_stock)

    # Days of stock remaining
    days_of_stock = (current_stock / avg_daily_demand) if avg_daily_demand > 0 else 9999

    # Demand-to-stock ratio (high means demand outpaces supply)
    demand_stock_ratio = (avg_daily_demand * 30 / current_stock) if current_stock > 0 else 999

    # Expiry check: days until expiry
    expiry_date_str = data.get('expiry_date')
    days_to_expiry = 9999
    if expiry_date_str:
        try:
            exp_date = date.fromisoformat(str(expiry_date_str))
            days_to_expiry = (exp_date - date.today()).days
        except (ValueError, TypeError):
            days_to_expiry = 9999

    # Demand vs sales: low demand indicator
    # If monthly_sales < 20% of average possible monthly demand it is "low demand"
    low_demand_indicator = 0
    if max_stock > 0 and monthly_sales < 0.2 * max_stock and current_stock > min_stock:
        low_demand_indicator = 1

    facts = {
        'current_stock': current_stock,
        'min_stock': min_stock,
        'max_stock': max_stock,
        'monthly_sales': monthly_sales,
        'avg_daily_demand': avg_daily_demand,
        'stock_deficit': stock_deficit,
        'stock_surplus': stock_surplus,
        'days_of_stock': days_of_stock,
        'demand_stock_ratio': demand_stock_ratio,
        'days_to_expiry': days_to_expiry,
        'low_demand_indicator': low_demand_indicator,
    }

    engine = InferenceEngine('inventory')
    fired_rules = engine.run(facts)
    recommendations = build_all_recommendations(fired_rules, facts)
    overall = determine_overall_status(recommendations, 'inventory')

    return {
        'module': 'inventory',
        'input_data': data,
        'calculated_data': facts,
        'fired_rules': fired_rules,
        'recommendations': recommendations,
        'overall_status': overall['status'],
        'risk_level': overall['risk_level'],
        'rules_triggered_count': len(fired_rules),
    }

