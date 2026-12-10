from app.schemas.evaluation import EvaluateRequest


def test_vague_email_missing_requirements(orch):
    res = orch.evaluate_fast(EvaluateRequest(prompt="Write an email about the project."))
    assert res.intent.task == "content_generation"
    assert "audience" in res.missing_requirements


def test_detailed_email_scores_higher(orch):
    vague = orch.evaluate_fast(EvaluateRequest(prompt="Write an email about the project."))
    good = orch.evaluate_fast(EvaluateRequest(prompt=(
        "Act as a technical project manager. Write a professional status update email to the "
        "development team about the ACES.X project. Summarize completed tasks, pending issues, "
        "current blockers and next week's milestones. Use a formal but friendly tone and keep "
        "it under 200 words.")))
    assert good.prompt_quality.score > vague.prompt_quality.score


def test_debugging_intent(orch):
    res = orch.evaluate_fast(EvaluateRequest(prompt="Fix this bug, I get a KeyError exception"))
    assert res.intent.task == "debugging"
    assert "code" in res.missing_requirements
