"""AI 1 (Claude) — calc.py-гийн pytest тестүүд. Спецификаци: calc.py-гийн толгойн docstring."""
import pytest

import calc


# ---------------------------------------------------------------- letter_grade

@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"), (90, "A"),
        (89.99, "B"), (80, "B"),
        (79.99, "C"), (70, "C"),
        (69.99, "D"), (60, "D"),
        (59.99, "F"), (0, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ------------------------------------------------------------------------- gpa

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([95, 85, 75, 65, 50], 2.0),
        ([90, 89.99], 3.5),
    ],
)
def test_gpa_average(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# ----------------------------------------------------------------- scholarship

@pytest.mark.parametrize(
    "gpa_val, credits, has_violation, expected",
    [
        (4.0, 20, True, 0),      # зөрчилтэй -> 0
        (3.8, 15, False, 100),   # 100-ийн доод зааг
        (3.79, 15, False, 70),
        (3.8, 14, False, 70),
        (3.4, 12, False, 70),    # 70-ийн доод зааг
        (3.39, 12, False, 50),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),     # 50-ийн доод зааг
        (2.99, 30, False, 0),
        (0, 0, False, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize("gpa_val, credits", [(-0.01, 10), (4.01, 10), (3.5, -1)])
def test_scholarship_invalid_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# ----------------------------------------------------------------- total_score

VALID = dict(att=8, lab=35, quiz1=7, quiz2=9, exam=25)


def test_total_score_typical():
    assert calc.total_score(**VALID) == 84


def test_total_score_all_max_is_100():
    assert calc.total_score(att=10, lab=40, quiz1=10, quiz2=10, exam=30) == 100


def test_total_score_all_zero():
    assert calc.total_score(att=0, lab=0, quiz1=0, quiz2=0, exam=0) == 0


@pytest.mark.parametrize(
    "field, value",
    [
        ("att", -1), ("att", 11),
        ("lab", -1),
        pytest.param("lab", 41, marks=pytest.mark.xfail(
            strict=True, reason="AI алдаа олсон: calc.py:62 `lab > 50`, спек 'лаб 0-40'")),
        ("quiz1", -1), ("quiz1", 11),
        ("quiz2", -1), ("quiz2", 11),
        ("exam", -1), ("exam", 31),
    ],
)
def test_total_score_out_of_range_raises(field, value):
    with pytest.raises(ValueError):
        calc.total_score(**{**VALID, field: value})


# ====================================================================
# Давталт 1 (prompt 2): хамралт 100% байсан ч спекэд байгаа, шалгагдаагүй
# зан төлөвүүдэд нэмэлт тест.
# ====================================================================

@pytest.mark.parametrize("score, expected", [(89.999999, "B"), (90.0, "A"), (59.999999, "F"), (60.0, "D")])
def test_letter_grade_float_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("scores", [[95, 101], [-5], [50, 60, 100.5]])
def test_gpa_list_with_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


def test_gpa_is_order_independent():
    assert calc.gpa([95, 50, 75]) == calc.gpa([50, 75, 95])


@pytest.mark.parametrize("gpa_val", [0, 4.0])
def test_scholarship_accepts_gpa_bounds(gpa_val):
    assert calc.scholarship(gpa_val, 15, False) in {0, 50, 70, 100}


def test_scholarship_invalid_input_raises_even_with_violation():
    with pytest.raises(ValueError):
        calc.scholarship(4.5, 20, True)


LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}


@pytest.mark.parametrize("field, value", [(f, v) for f, hi in LIMITS.items() for v in (0, hi)])
def test_total_score_accepts_each_field_bounds(field, value):
    base = dict(att=0, lab=0, quiz1=0, quiz2=0, exam=0)
    assert calc.total_score(**{**base, field: value}) == value


@pytest.mark.parametrize("field", [
    pytest.param(f, marks=pytest.mark.xfail(
        strict=True, reason="AI алдаа олсон: calc.py:62 lab 41-50-ийг хүлээн авч 101+ буцаана"))
    if f == "lab" else f
    for f in LIMITS
])
def test_total_score_result_always_between_0_and_100(field):
    """Спек: 'Буцаах утга ҮРГЭЛЖ 0-100'. Талбар бүрийг 0..hi+10 хүртэл гүйлгэж,
    exception өгөөгүй бүх тохиолдолд үр дүн 0-100 байхыг шалгана."""
    full = dict(LIMITS)  # бусад талбар дээд хязгаартаа (нийлбэр 100)
    for value in range(0, LIMITS[field] + 11):
        try:
            result = calc.total_score(**{**full, field: value})
        except ValueError:
            continue
        assert 0 <= result <= 100, f"{field}={value} -> {result}"
