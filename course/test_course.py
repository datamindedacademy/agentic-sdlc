"""Checks for the scoring helpers that don't need the hidden branch. Run: uvx pytest course -q"""

import course


def test_markers_map_decorators_and_default_to_core(tmp_path):
    (tmp_path / "test_checkpoint_1.py").write_text(
        "def test_a():\n    pass\n\n"
        "@pytest.mark.functionality\ndef test_b():\n    pass\n\n"
        "@pytest.mark.error\n@pytest.mark.parametrize('x', [1])\ndef test_c(x):\n    pass\n"
    )
    assert course.markers(tmp_path, 1) == {
        (1, "test_a"): "core", (1, "test_b"): "functionality", (1, "test_c"): "error",
    }


def test_churn_counts_program_code_only(tmp_path):
    before, after = tmp_path / "a", tmp_path / "b"
    for d in (before, after):
        (d / "tests").mkdir(parents=True)
    (before / "tool.py").write_text("x = 1\ny = 2\n")
    (after / "tool.py").write_text("x = 1\ny = 3\nz = 4\n")
    (after / "tests" / "test_tool.py").write_text("def test_x():\n    pass\n")  # ignored
    assert course.churn(before, after) == {"added": 2, "removed": 1}
    assert course.churn(None, after) == {}


def test_total_sums_categories():
    assert course.total({"core": [1, 2], "error": [3, 3]}) == (4, 5)
