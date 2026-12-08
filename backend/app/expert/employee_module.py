"""Expert System Module – Employee Performance Analysis"""

from app.expert.inference_engine import InferenceEngine
from app.expert.recommendation_engine import build_all_recommendations, determine_overall_status


def analyze_employee(data: dict) -> dict:
    """Evaluate employee performance metrics and run the inference engine."""

    attendance_pct = float(data.get('attendance_pct', 100))
    performance_score = float(data.get('performance_score', 0))
    task_completion_rate = float(data.get('task_completion_rate', 0))
    training_status = data.get('training_status', 'not_started')

    # Encode training status numerically for rule evaluation
    training_status_code = {
        'completed': 2,
        'in_progress': 1,
        'not_started': 0,
    }.get(training_status, 0)

    facts = {
        'attendance_pct': attendance_pct,
        'performance_score': performance_score,
        'task_completion_rate': task_completion_rate,
        'training_status_code': training_status_code,
    }

    engine = InferenceEngine('employee')
    fired_rules = engine.run(facts)
    recommendations = build_all_recommendations(fired_rules, facts)
    overall = determine_overall_status(recommendations, 'employee')

    return {
        'module': 'employee',
        'input_data': data,
        'calculated_data': facts,
        'fired_rules': fired_rules,
        'recommendations': recommendations,
        'overall_status': overall['status'],
        'risk_level': overall['risk_level'],
        'rules_triggered_count': len(fired_rules),
    }

