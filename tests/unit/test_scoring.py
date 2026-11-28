from resume_screener.utils.scoring import extract_suitability_score


def test_extracts_score():
    assert extract_suitability_score("Suitability Score: 85%") == 85


def test_extracts_case_insensitively():
    assert extract_suitability_score("suitability score: 72%") == 72


def test_returns_none_when_score_missing():
    assert extract_suitability_score("No score was generated.") is None


def test_rejects_score_above_100():
    assert extract_suitability_score("Suitability Score: 120%") is None


def test_uses_last_score():
    text = "Suitability Score: 70%\nFinal Suitability Score: 82%"
    assert extract_suitability_score(text) == 82
