from toy_calculator import percent


def test_percent_issue_repro() -> None:
    assert percent(1, 4) == 25.0
