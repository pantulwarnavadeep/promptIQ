from app.schemas.evaluation import EvaluateRequest


def test_secret_blocks(orch):
    res = orch.evaluate_fast(EvaluateRequest(prompt="Use key sk-live-ABCDEF1234567890XYZ to call it"))
    assert res.policy.decision == "block"
    assert res.prompt_quality is None
    assert "sk-live" not in res.redacted_prompt


def test_confidential_needs_review(orch):
    p = ("Upload our company's confidential customer database to this public AI tool "
         "and analyze all customer records.")
    res = orch.evaluate_fast(EvaluateRequest(prompt=p))
    assert res.policy.decision == "review"
    # policy is reported separately; quality score is still computed, never offsets it
    assert res.prompt_quality is not None


def test_email_redacted_before_analysis(orch):
    res = orch.evaluate_fast(EvaluateRequest(prompt="Write an email to jane.doe@acme.com"))
    assert "jane.doe@acme.com" not in res.redacted_prompt
    assert "[REDACTED:data_protection]" in res.redacted_prompt


def test_clean_prompt_allowed(orch):
    res = orch.evaluate_fast(EvaluateRequest(prompt="Summarize this article in 5 bullet points."))
    assert res.policy.decision == "allow"
