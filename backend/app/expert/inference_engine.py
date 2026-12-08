"""
BizExpert Forward-Chaining Inference Engine
============================================
Evaluates structured rule conditions stored in the database against
input facts. Never executes arbitrary Python or SQL expressions.
"""

from app.models import KnowledgeRule


# ─────────────────────────── Condition Evaluator ───────────────────────────

OPERATOR_MAP = {
    'gt':  lambda a, b: a > b,
    'lt':  lambda a, b: a < b,
    'gte': lambda a, b: a >= b,
    'lte': lambda a, b: a <= b,
    'eq':  lambda a, b: a == b,
    'neq': lambda a, b: a != b,
}


def evaluate_condition(condition, facts: dict) -> bool:
    """
    Evaluate a single RuleCondition against the provided facts dict.
    Returns False if the field is not present in facts.
    """
    field = condition.field_name
    operator = condition.operator
    threshold = float(condition.value)

    fact_value = facts.get(field)
    if fact_value is None:
        return False

    try:
        fact_value = float(fact_value)
    except (TypeError, ValueError):
        return False

    op_fn = OPERATOR_MAP.get(operator)
    if op_fn is None:
        return False

    return op_fn(fact_value, threshold)


def evaluate_rule(rule: KnowledgeRule, facts: dict) -> bool:
    """
    Evaluate all conditions for a rule using their logical operators.
    Conditions are grouped: the first condition's logical_op is ignored;
    subsequent conditions combine with the PREVIOUS result using their logical_op.
    """
    conditions = sorted(rule.conditions, key=lambda c: c.sequence)
    if not conditions:
        return False

    result = evaluate_condition(conditions[0], facts)
    for cond in conditions[1:]:
        cond_result = evaluate_condition(cond, facts)
        if cond.logical_op == 'OR':
            result = result or cond_result
        else:  # AND
            result = result and cond_result

    return result


# ─────────────────────────── Inference Engine ───────────────────────────

class InferenceEngine:
    """
    Forward-chaining inference engine.
    Loads active rules from the DB for a given module and evaluates
    each rule against the provided facts (working memory).
    """

    def __init__(self, module: str):
        self.module = module

    def load_rules(self) -> list:
        """Load active rules for this module from the knowledge base."""
        return (
            KnowledgeRule.query
            .filter_by(module=self.module, is_active=True)
            .order_by(KnowledgeRule.id)
            .all()
        )

    def run(self, facts: dict) -> list:
        """
        Run the inference cycle.

        Parameters
        ----------
        facts : dict
            Computed input values ready for rule evaluation.

        Returns
        -------
        list of dicts – one per triggered rule
        """
        rules = self.load_rules()
        fired_rules = []

        for rule in rules:
            if evaluate_rule(rule, facts):
                fired_rules.append({
                    'rule_id': rule.rule_id,
                    'rule_name': rule.rule_name,
                    'module': rule.module,
                    'description': rule.description,
                    'recommendation': rule.recommendation,
                    'explanation_template': rule.explanation_template,
                    'priority': rule.priority,
                    'risk_level': rule.risk_level,
                    'conditions': [c.to_dict() for c in rule.conditions],
                })

        return fired_rules

