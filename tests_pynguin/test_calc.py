#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_1 = calc_.letter_grade(score=True)
    assert var_1 == "F"
    with pytest.raises(ValueError):
        calc_.gpa(scores=False)


def test_1():
    var_30 = calc_.gpa(scores=b"4%3")
    assert var_30 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_31 = calc_.total_score(
        att=var_30, lab=var_30, quiz1=var_30, quiz2=var_30, exam=var_30
    )
    assert var_31 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_54 = calc_.scholarship(gpa_val=3.8, credits=var_30, has_violation=var_31)
    assert var_54 == 50


def test_2():
    var_1 = calc_.letter_grade(score=True)
    assert var_1 == "F"


def test_3():
    var_0 = calc_.scholarship(gpa_val=3, credits=False, has_violation=[])
    assert var_0 == 50
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-3269)


def test_4():
    var_30 = calc_.gpa(scores=b"4%3")
    assert var_30 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_31 = calc_.total_score(
        att=var_30, lab=False, quiz1=var_30, quiz2=3.4, exam=var_30
    )
    assert var_31 == pytest.approx(3.4, abs=0.01, rel=0.01)


def test_5():
    var_0 = calc_.scholarship(gpa_val=False, credits=True, has_violation=1128.1)
    assert var_0 == 0


def test_6():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-1,
            credits={
                "A": ">J",
                '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': 'rQ#9=}pP",ejEW3&m',
            },
            has_violation=False,
        )


def test_7():
    var_30 = calc_.gpa(scores={True, 90})
    assert var_30 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_31 = calc_.total_score(
        att=var_30, lab=False, quiz1=var_30, quiz2=3.4, exam=var_30
    )
    assert var_31 == pytest.approx(9.4, abs=0.01, rel=0.01)


def test_8():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=2610)


def test_9():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=2493.13, credits=(), has_violation=float)


def test_10():
    var_0 = calc_.scholarship(gpa_val=3, credits=False, has_violation=[])
    assert var_0 == 50
    var_20 = abs
    with pytest.raises(ValueError):
        calc_.total_score(att=-641, lab=var_0, quiz1=var_20, quiz2=var_20, exam=var_0)


def test_11():
    var_0 = calc_.scholarship(gpa_val=3, credits=False, has_violation=[])
    assert var_0 == 50


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=3.0,
            credits=-4887.86,
            has_violation=lambda *args, **kwargs: "l8t@{-p-",
        )


def test_13():
    var_7 = lambda *args, **kwargs: -1659
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3.8,
            lab=718.72,
            quiz1="F,Лаб 0-40 хооронд,B,Дүнгүй голч бодох боломжгүй",
            quiz2="K<l`<",
            exam=var_7,
        )


def test_14():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=933, lab=(-1805.99, "A"), quiz1="C", quiz2=bool, exam=False
        )


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b'\x0eO\xc2\x0f\x80\x1f\xac"')


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"`D\xa4'\xe2XG\x1a\x98O\xd7")


def test_17():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x00@\x1fW\xda\xb1\x91\xd8)t\xbf\x9f\x9a^\xb1\xdcD\xc9\x0e")


def test_18():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=True, quiz1=-342.56, quiz2=set(), exam=calc_.letter_grade
        )


def test_19():
    var_0 = calc_.scholarship(gpa_val=False, credits=1832, has_violation=None)
    assert var_0 == 0


def test_20():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True, lab=-1764.27, quiz1="u\\", quiz2=False, exam=2146.64
        )


def test_21():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=3.8,
            quiz1=430,
            quiz2=[
                True,
                "Шалгалт 0-30 хоорондAОноо 0-100 хооронд байх ёстой: AЛаб 0-40 хоорондAA",
                True,
            ],
            exam={"Оноо 0-100 хооронд байх ёстой: ": True},
        )


def test_22():
    var_30 = calc_.gpa(scores=b"4%3")
    assert var_30 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_31 = calc_.total_score(
        att=var_30, lab=var_30, quiz1=var_30, quiz2=var_30, exam=var_30
    )
    assert var_31 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_54 = calc_.scholarship(gpa_val=3.8, credits=var_30, has_violation=var_31)
    assert var_54 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_31, lab=var_54, quiz1=var_30, quiz2=var_54, exam=var_31
        )
