from dataclasses import dataclass
from typing import List

STATUS_PENDING_REVIEW = "PENDING REVIEW"
STATUS_AI_ALLOWED = "AI_ALLOWED"

SENSITIVE_KEYWORDS: List[str] = [
    "loan",
    "credit",
    "approve",
    "approval",
    "refund",
    "chargeback",
    "close account",
    "delete account",
    "legal",
    "lawsuit",
    "кредит",
    "займ",
    "одобрить",
    "возврат",
    "блокировка",
]


@dataclass
class ReviewDecision:
    requires_human_review: bool
    status: str
    reason: str
    response_message: str
    matched_keywords: List[str]


def evaluate_human_oversight(user_message: str, keywords: List[str] | None = None) -> ReviewDecision:
    active_keywords = keywords if keywords is not None else SENSITIVE_KEYWORDS
    normalized = (user_message or "").lower()
    matched = [kw for kw in active_keywords if kw.lower() in normalized]

    if matched:
        return ReviewDecision(
            requires_human_review=True,
            status=STATUS_PENDING_REVIEW,
            reason=f"Matched sensitive keywords: {', '.join(matched)}",
            response_message="This request requires human review.",
            matched_keywords=matched,
        )

    return ReviewDecision(
        requires_human_review=False,
        status=STATUS_AI_ALLOWED,
        reason="No sensitive decision triggers found",
        response_message="",
        matched_keywords=[],
    )