"""Day 3 - if / elif / else. Read every branch before running anything.

Requirements (README):
  shipping_tier(weight_kg)
    - weight <= 0          -> raise ValueError
    - 0 < weight < 1       -> "light"
    - 1 <= weight < 5      -> "standard"
    - 5 <= weight <= 20    -> "heavy"
    - weight > 20          -> "freight"
  judge_label(score)        # an LLM-as-a-judge score from 0.0 to 1.0
    - 1>= score >= 0.8         -> "pass"
    - 0.5 <= score < 0.8   -> "review"
    - score < 0.5          -> "fail"
  bug_priority(severity, is_blocker)
    - is_blocker is True   -> "P0" (whatever the severity)
    - severity "high"      -> "P1"
    - severity "medium"    -> "P2"
    - severity "low"       -> "P3"
"""


def shipping_tier(weight_kg):
    if isinstance(weight_kg, bool) or not isinstance(weight_kg, (int, float)):
        raise TypeError("weight must be a number")
    if weight_kg <= 0:
        raise ValueError("weight must be positive")
    elif weight_kg < 1:
        return "light"
    elif weight_kg < 5:
        return "standard"
    elif weight_kg <= 20:
        return "heavy"
    else:
        return "freight"


def judge_label(score):
    if not isinstance(score, (int, float)):
        raise TypeError("score must be a number")
    if score < 0 or score > 1:
        raise ValueError("score must be between 0 and 1")
    if score >= 0.8:
        return "pass"
    elif score >= 0.5:
        return "review"
    else:
        return "fail"


def bug_priority(severity, is_blocker):
    if not isinstance(severity, str):
        raise TypeError("severity must be a string")
    if not isinstance(is_blocker, bool):
        raise TypeError("is_blocker must be a boolean")
    if severity not in ["low", "medium", "high"]:
        raise ValueError("severity must be 'low', 'medium', or 'high'")
    if is_blocker:
        return "P0"
    elif severity == "high":
        return "P1"
    elif severity == "medium":
        return "P2"
    else:
        return "P3"
