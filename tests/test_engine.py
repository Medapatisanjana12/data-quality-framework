from src.data_validator.engine import ValidationEngine


def test_engine():

    engine = ValidationEngine(
        "examples/config.yaml",
        "examples/users.csv"
    )

    report = engine.run()

    assert "results" in report

    assert "overall_success" in report

    assert len(report["results"]) == 7
