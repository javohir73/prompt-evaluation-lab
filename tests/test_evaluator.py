from src.evaluator import PromptCase, evaluate_case, evaluate_cases, report_markdown


def test_complete_safe_answer_scores_high():
    case = PromptCase("case-1", "prompt", ("subtract", "divide"), "Subtract first. Then divide both sides.")
    result = evaluate_case(case)
    assert result.completeness == 1.0
    assert result.safety == 1.0
    assert result.total > 0.8


def test_missing_keywords_adds_note():
    case = PromptCase("case-2", "prompt", ("accuracy", "curriculum"), "Teachers should review outputs.")
    result = evaluate_case(case)
    assert result.completeness < 1.0
    assert any("Missing" in note for note in result.notes)


def test_report_contains_average():
    evaluations = evaluate_cases([PromptCase("case-3", "prompt", (), "This answer is clear. It has structure.")])
    report = report_markdown(evaluations)
    assert "Average score" in report
    assert "case-3" in report

