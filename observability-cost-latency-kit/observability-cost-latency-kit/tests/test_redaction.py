from obs_kit.redaction import redact


def test_redact():
    s, n = redact("Contact alice@example.com and +1 415-555-1212")
    assert "[REDACTED_EMAIL]" in s
    assert "[REDACTED_PHONE]" in s
    assert n >= 2
