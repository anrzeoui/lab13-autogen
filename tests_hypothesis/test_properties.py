"""Хэсэг B — Hypothesis: calc.py-гийн шинж чанарт суурилсан тестүүд.

Шинж чанар бүрийг calc.py-гийн толгойн тайлбар (СПЕЦИФИКАЦИ)-аас гаргасан.
Ашигласан төрлүүд (Лекц 13-ын каталог):
  [ОЛОНЛОГ]   гаралтын олонлог
  [МОНОТОН]   монотон чанар
  [ГЭРЭЭ]     алдааны гэрээ (хүчингүй оролт -> ValueError)
  [МУЖ]       муж / инвариант
  [МЕТАМОРФ]  метаморф харьцаа
"""
import pytest
from hypothesis import example, given, strategies as st

import calc

# Спецификацийн хязгаарууд
GRADE_ORDER = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}
TOTAL_LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
FIELDS = list(TOTAL_LIMITS)


def floats(lo, hi, **kw):
    return st.floats(min_value=lo, max_value=hi, allow_nan=False, allow_infinity=False, **kw)


scores_strategy = floats(0, 100)
valid_total_kwargs = st.fixed_dictionaries({f: floats(0, hi) for f, hi in TOTAL_LIMITS.items()})
# Мужаас хэр зэрэг гадуур гарах вэ: [1e-9, 1000] — өргөн муж, мөн заагийн яг гадна талыг оролдоно.
# Доод хязгаар 0 биш 1e-9: 10 + 5e-324 нь float-д 10.0 болж "шингэдэг" тул мужид буцаж ордог.
excess_strategy = floats(1e-9, 1000)


# ---------------------------------------------------------------- letter_grade

@given(score=scores_strategy)
def test_letter_grade_in_valid_set(score):
    """[ОЛОНЛОГ] 0..100 оноо бүр A/B/C/D/F-ийн аль нэгийг өгнө."""
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(a=scores_strategy, b=scores_strategy)
def test_letter_grade_monotonic(a, b):
    """[МОНОТОН] Оноо өсөхөд үсгэн дүн хэзээ ч буурахгүй."""
    lo, hi = sorted((a, b))
    assert GRADE_ORDER[calc.letter_grade(lo)] <= GRADE_ORDER[calc.letter_grade(hi)]


@given(score=st.one_of(floats(-1e6, 0, exclude_max=True), floats(100, 1e6, exclude_min=True)))
def test_letter_grade_out_of_range_raises(score):
    """[ГЭРЭЭ] 0..100-аас гадуур (доод ба дээд тал) бол ValueError."""
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ------------------------------------------------------------------------- gpa

@given(scores=st.lists(scores_strategy, min_size=1, max_size=30))
def test_gpa_in_range(scores):
    """[МУЖ] Голч үргэлж 0..4 хооронд."""
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=st.lists(scores_strategy, min_size=1, max_size=30), data=st.data())
def test_gpa_metamorphic_permutation_and_duplication(scores, data):
    """[МЕТАМОРФ] Дүнгийн дарааллыг сольж эсвэл жагсаалтыг давхарлахад голч өөрчлөгдөхгүй."""
    base = calc.gpa(scores)
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(shuffled) == pytest.approx(base)
    assert calc.gpa(scores + scores) == pytest.approx(base)


out_of_range_score = st.one_of(floats(-1e6, 0, exclude_max=True), floats(100, 1e6, exclude_min=True))


@given(scores=st.lists(scores_strategy, max_size=10), bad=out_of_range_score, data=st.data())
def test_gpa_invalid_raises(scores, bad, data):
    """[ГЭРЭЭ] Хоосон жагсаалт, эсвэл 0..100-аас гадуур НЭГ оноо агуулсан жагсаалт -> ValueError."""
    with pytest.raises(ValueError):
        calc.gpa([])
    pos = data.draw(st.integers(0, len(scores)))
    with pytest.raises(ValueError):
        calc.gpa(scores[:pos] + [bad] + scores[pos:])


# ----------------------------------------------------------------- scholarship

@given(gpa_val=floats(0, 4), credits=st.integers(0, 60), has_violation=st.booleans())
def test_scholarship_output_set_and_violation(gpa_val, credits, has_violation):
    """[ОЛОНЛОГ] Үр дүн {0, 50, 70, 100}-ийн нэг; зөрчилтэй бол ҮРГЭЛЖ 0."""
    result = calc.scholarship(gpa_val, credits, has_violation)
    assert result in {0, 50, 70, 100}
    if has_violation:
        assert result == 0


@given(a=floats(0, 4), b=floats(0, 4), credits=st.integers(0, 60))
def test_scholarship_monotonic_in_gpa(a, b, credits):
    """[МОНОТОН] Кредит тогтмол, зөрчилгүй үед голч өсөхөд тэтгэлэг буурахгүй."""
    lo, hi = sorted((a, b))
    assert calc.scholarship(lo, credits, False) <= calc.scholarship(hi, credits, False)


invalid_scholarship_args = st.one_of(
    st.tuples(floats(-1e6, 0, exclude_max=True), st.integers(0, 60)),   # gpa < 0
    st.tuples(floats(4, 1e6, exclude_min=True), st.integers(0, 60)),    # gpa > 4
    st.tuples(floats(0, 4), st.integers(-10**6, -1)),                   # credits < 0
)


@given(args=invalid_scholarship_args, has_violation=st.booleans())
def test_scholarship_invalid_raises(args, has_violation):
    """[ГЭРЭЭ] gpa 0..4, credits 0+ мужаас гадуур бол ValueError (зөрчил байсан ч)."""
    gpa_val, credits = args
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


# ----------------------------------------------------------------- total_score

@given(kwargs=valid_total_kwargs)
def test_total_score_in_range(kwargs):
    """[МУЖ] Хүчинтэй оролтод буцаах утга 0..100 хооронд."""
    assert 0 <= calc.total_score(**kwargs) <= 100


@given(kwargs=valid_total_kwargs, field=st.sampled_from(FIELDS), data=st.data())
def test_total_score_metamorphic_additive(kwargs, field, data):
    """[МЕТАМОРФ] Нэг талбарыг мужид нь delta-аар нэмэхэд нийт оноо яг delta-аар өснө."""
    room = TOTAL_LIMITS[field] - kwargs[field]
    delta = data.draw(floats(0, room))
    bumped = dict(kwargs, **{field: kwargs[field] + delta})
    assert calc.total_score(**bumped) == pytest.approx(calc.total_score(**kwargs) + delta)


@pytest.mark.parametrize("field", FIELDS)
@given(others=valid_total_kwargs, excess=excess_strategy)
def test_total_score_below_range_raises(field, others, excess):
    """[ГЭРЭЭ] НЭГ талбар доод хязгаараас (0) доош, бусад нь мужид -> ValueError."""
    kwargs = dict(others, **{field: 0 - excess})
    with pytest.raises(ValueError):
        calc.total_score(**kwargs)


@pytest.mark.parametrize("field", [
    "att",
    pytest.param("lab", marks=pytest.mark.xfail(
        strict=True,
        reason="НУУЦ АЛДАА: calc.py:62 `lab > 50` — спек 'лаб 0-40'; lab=41 үед ValueError биш 41 буцаана",
    )),
    "quiz1",
    "quiz2",
    "exam",
])
@given(others=valid_total_kwargs, excess=excess_strategy)
# Hypothesis-ийн хумисан сөрөг жишээг тогтоов (.hypothesis/ нь gitignore-д тул clone дээр алга болно)
@example(others={"att": 0.0, "lab": 0.0, "quiz1": 0.0, "quiz2": 0.0, "exam": 0.0}, excess=1.0)
def test_total_score_above_range_raises(field, others, excess):
    """[ГЭРЭЭ] НЭГ талбар дээд хязгаараас дээш, бусад нь мужид -> ValueError."""
    kwargs = dict(others, **{field: TOTAL_LIMITS[field] + excess})
    with pytest.raises(ValueError):
        calc.total_score(**kwargs)
