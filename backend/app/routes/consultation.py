"""Business Consultation Assistant (rule-based chatbot)"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from app import db
from app.models import (AnalysisHistory, Recommendation, Inventory,
                        FinancialRecord, SalesRecord, Employee, RiskAssessment)
from sqlalchemy import func

consult_bp = Blueprint('consultation', __name__)


def _get_org_id(request_data, claims):
    return request_data.get('org_id') or claims.get('org_id')


@consult_bp.route('/ask', methods=['POST'])
@jwt_required()
def ask():
    claims = get_jwt()
    data = request.get_json() or {}
    question = (data.get('question') or '').lower().strip()
    org_id = _get_org_id(data, claims)

    if not question:
        return jsonify({'answer': 'Please enter a question.', 'data': []}), 200

    # ── Route question to appropriate data source ──
    keywords = {
        'inventory': ['inventory', 'stock', 'product', 'restock', 'expire', 'low stock'],
        'financial': ['loss', 'profit', 'revenue', 'expense', 'financial', 'money', 'margin'],
        'employee': ['employee', 'attendance', 'performance', 'staff', 'hr', 'worker'],
        'sales': ['sales', 'marketing', 'customer', 'conversion', 'complaint', 'satisfaction'],
        'risk': ['risk', 'threat', 'critical', 'danger', 'hazard'],
    }

    matched_module = None
    for module, kws in keywords.items():
        if any(kw in question for kw in kws):
            matched_module = module
            break

    answer_parts = []
    data_rows = []

    if matched_module == 'inventory' or 'restock' in question:
        items = Inventory.query
        if org_id:
            items = items.filter_by(organization_id=int(org_id))
        low = items.filter(Inventory.current_stock < Inventory.min_stock).all()
        if low:
            answer_parts.append(f"**{len(low)} product(s) require restocking:**")
            for p in low[:5]:
                answer_parts.append(
                    f"• {p.product_name}: current stock {p.current_stock} "
                    f"(minimum: {p.min_stock})"
                )
                data_rows.append(p.to_dict())
        else:
            answer_parts.append("All inventory products are currently at or above minimum stock levels.")

    elif matched_module == 'financial':
        recs = (Recommendation.query
                .join(AnalysisHistory)
                .filter(AnalysisHistory.module == 'financial')
                .order_by(AnalysisHistory.created_at.desc())
                .limit(5).all())
        if recs:
            answer_parts.append("**Recent financial recommendations:**")
            for r in recs:
                answer_parts.append(f"• [{r.rule_id}] {r.problem}")
                data_rows.append(r.to_dict())
        else:
            answer_parts.append(
                "No financial analyses have been performed yet. "
                "Run the Financial Assistant to get recommendations."
            )

    elif matched_module == 'employee':
        low_att = Employee.query.filter(Employee.attendance_pct < 75)
        if org_id:
            low_att = low_att.filter_by(organization_id=int(org_id))
        low_att = low_att.all()
        low_perf = Employee.query.filter(Employee.performance_score < 60)
        if org_id:
            low_perf = low_perf.filter_by(organization_id=int(org_id))
        low_perf = low_perf.all()

        if low_att:
            answer_parts.append(f"**{len(low_att)} employee(s) have low attendance (<75%):**")
            for e in low_att[:5]:
                answer_parts.append(f"• {e.full_name}: {e.attendance_pct}%")
        if low_perf:
            answer_parts.append(f"**{len(low_perf)} employee(s) have low performance scores (<60):**")
            for e in low_perf[:5]:
                answer_parts.append(f"• {e.full_name}: {e.performance_score}")
        if not low_att and not low_perf:
            answer_parts.append("All employees are meeting the standard attendance and performance thresholds.")

    elif matched_module == 'sales':
        recs = (Recommendation.query
                .join(AnalysisHistory)
                .filter(AnalysisHistory.module == 'sales')
                .order_by(AnalysisHistory.created_at.desc())
                .limit(5).all())
        if recs:
            answer_parts.append("**Recent sales/marketing recommendations:**")
            for r in recs:
                answer_parts.append(f"• [{r.rule_id}] {r.problem}")
                data_rows.append(r.to_dict())
        else:
            answer_parts.append(
                "No sales analyses have been performed yet. "
                "Run the Sales & Marketing Assistant first."
            )

    elif matched_module == 'risk':
        risks = RiskAssessment.query.filter(
            RiskAssessment.classification.in_(['critical', 'high'])
        )
        if org_id:
            risks = risks.filter_by(organization_id=int(org_id))
        risks = risks.order_by(RiskAssessment.risk_score.desc()).limit(5).all()
        if risks:
            answer_parts.append("**Top high/critical business risks:**")
            for r in risks:
                answer_parts.append(
                    f"• [{r.classification.upper()}] {r.risk_name} "
                    f"(score: {r.risk_score:.1f}) – {r.mitigation[:100]}"
                )
                data_rows.append(r.to_dict())
        else:
            answer_parts.append("No high or critical risks have been identified yet.")

    else:
        # General fallback: summary of latest analyses
        latest = AnalysisHistory.query
        if org_id:
            latest = latest.filter_by(organization_id=int(org_id))
        latest = latest.order_by(AnalysisHistory.created_at.desc()).limit(5).all()

        if latest:
            answer_parts.append("**Recent analysis results:**")
            for a in latest:
                answer_parts.append(
                    f"• {a.module.title()} analysis on {a.created_at.strftime('%Y-%m-%d')}: "
                    f"Status = {a.overall_status or 'N/A'}, "
                    f"Rules triggered = {a.rules_triggered_count}"
                )
        else:
            answer_parts.append(
                "I don't have enough data to answer that question yet. "
                "Please run analyses in the expert modules first, then ask me again."
            )

    answer = '\n'.join(answer_parts) if answer_parts else "I could not find relevant information for your question."
    return jsonify({'answer': answer, 'data': data_rows[:10]}), 200

