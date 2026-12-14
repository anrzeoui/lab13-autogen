import pytest

from calc import gpa, letter_grade, scholarship, total_score


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_out_of_range_scores(score):
    with pytest.raises(ValueError):
        letter_grade(score)


def test_gpa_rejects_empty_scores():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4.0),
        ([89.99], 3.0),
        ([79.99], 2.0),
        ([69.99], 1.0),
        ([59.99], 0.0),
        ([100, 89.99, 79.99, 69.99, 59.99], 2.0),
    ],
)
def test_gpa_calculates_grade_point_average(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (3.8, 15, False, 100),
        (4.0, 15, False, 100),
        (3.4, 12, False, 70),
        (3.79, 15, False, 70),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),
        (2.99, 100, False, 0),
        (4.0, 15, True, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, has_violation, expected):
    assert scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 12),
        (4.01, 12),
        (3.0, -1),
    ],
)
def test_scholarship_rejects_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("parts", "expected"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((10, 40, 0, 0, 0), 50),
        ((5, 20, 5, 5, 15), 50),
    ],
)
def test_total_score_valid_inputs(parts, expected):
    assert total_score(*parts) == expected
    assert 0 <= total_score(*parts) <= 100


@pytest.mark.parametrize(
    ("parts", "expected"),
    [
        ((-0.01, 0, 0, 0, 0), "Ирц"),
        ((10.01, 0, 0, 0, 0), "Ирц"),
        ((0, -0.01, 0, 0, 0), "Лаб"),
        ((0, 50.01, 0, 0, 0), "Лаб"),
        ((0, 0, -0.01, 0, 0), "Сорил"),
        ((0, 0, 10.01, 0, 0), "Сорил"),
        ((0, 0, 0, -0.01, 0), "Сорил"),
        ((0, 0, 0, 10.01, 0), "Сорил"),
        ((0, 0, 0, 0, -0.01), "Шалгалт"),
        ((0, 0, 0, 0, 30.01), "Шалгалт"),
    ],
)
def test_total_score_rejects_out_of_range_components(parts, expected):
    with pytest.raises(ValueError, match=expected):
        total_score(*parts)


# Давталт 1 (prompt 2)
@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.8, 14.99, 70),  # 100-ын кредитийн босгоос доогуур
        (3.4, 11.99, 50),  # 70-ын кредитийн босгоос доогуур
        (3.79, 12, 70),    # 70-ын GPA босго яг хангана
        (3.39, 15, 50),    # 50-ын GPA босго яг хангана
    ],
)
def test_scholarship_checks_each_tier_threshold(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    ("parts", "expected"),
    [
        ((0, 40, 0, 0, 0), 40),  # лабын спекийн дээд хязгаар
        pytest.param((0, 40.01, 0, 0, 0), None, marks=pytest.mark.xfail(  # лаб 40-өөс их байх ёсгүй
            strict=True, reason="AI алдаа олсон: calc.py:62 `lab > 50`, спек 'лаб 0-40'")),
    ],
)
def test_total_score_lab_limit_matches_spec(parts, expected):
    if expected is None:
        with pytest.raises(ValueError):
            total_score(*parts)
    else:
        assert total_score(*parts) == expected


@pytest.mark.parametrize(
    ("parts",),
    [
        ((0, 0, 0, 0, 0),),
        ((10, 40, 10, 10, 30),),
        ((10, 40, 0, 0, 0),),
        ((5, 20, 5, 5, 15),),
    ],
)
def test_total_score_never_exceeds_specified_range(parts):
    result = total_score(*parts)
    assert 0 <= result <= 100
