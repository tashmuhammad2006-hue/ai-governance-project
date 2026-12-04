from app.human_review import STATUS_PENDING_REVIEW, evaluate_human_oversight


def test_loan_request_triggers_pending_review():
    result = evaluate_human_oversight("Should this customer receive a loan?")

    assert result.requires_human_review is True
    assert result.status == STATUS_PENDING_REVIEW
    assert result.response_message == "This request requires human review."


def test_general_question_does_not_require_review():
    result = evaluate_human_oversight("Where can I download the user manual?")

    assert result.requires_human_review is False
    assert result.status != STATUS_PENDING_REVIEW