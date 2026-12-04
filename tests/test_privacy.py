from app.privacy import mask_pii


def test_mask_email_and_phone():
    raw = "My name is John. Contact me at john@example.com or +123456789."
    masked, summary = mask_pii(raw)

    assert masked == "My name is John. Contact me at [EMAIL] or [PHONE]."
    assert summary["pii_detected"] is True
    assert summary["emails_masked"] == 1
    assert summary["phones_masked"] == 1


def test_no_pii_remains_unchanged():
    raw = "How do I track my order?"
    masked, summary = mask_pii(raw)

    assert masked == raw
    assert summary["pii_detected"] is False