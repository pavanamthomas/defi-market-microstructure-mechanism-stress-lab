from pathlib import Path
from defxlab.assessment_schema import validate_dir


def test_assessment_if_present() -> None:
    root = Path(__file__).resolve().parents[1] / "assessment_forge"
    if not root.exists():
        return
    err = validate_dir(root)
    assert err == [], err
