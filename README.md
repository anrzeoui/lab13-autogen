# Лаборатори №13 — Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)  
**Оюутан:** Ө. Анар  
**Оюутны код:** B242270129

```text
$ python3 --version
Python 3.13.5

$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

## Хэсэг A — Pynguin (хайлтад суурилсан)

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 60
```

**Үр дүн** (`results/pytest-pynguin.txt`, `results/cov-pynguin.json`): 23 тест, бүгд ногоон.
`covpct.py` → **Line 36/39 = 92.3%, Branch 27/30 = 90.0%**. Хамраагүй мөр: 51 (`return 100`),
53 (`return 70`), 67 (шалгалтын `ValueError`).

### Үүссэн тестийн ажиглалт

```python
def test_1():
    var_30 = calc_.gpa(scores=b"4%3")
    assert var_30 == pytest.approx(0.0, abs=0.01, rel=0.01)
    ...
    var_54 = calc_.scholarship(gpa_val=3.8, credits=var_30, has_violation=var_31)
    assert var_54 == 50

def test_5():
    var_0 = calc_.scholarship(gpa_val=False, credits=True, has_violation=1128.1)
    assert var_0 == 0

def test_10():
    var_0 = calc_.scholarship(gpa_val=3, credits=False, has_violation=[])
    assert var_0 == 50
    var_20 = abs
    with pytest.raises(ValueError):
        calc_.total_score(att=-641, lab=var_0, quiz1=var_20, quiz2=var_20, exam=var_0)
```

- **Assertion нь regression маягийн.** Pynguin функцийг дуудаад гарсан утгыг нь `assert var == <утга>`
  болгож бичдэг. Спекийг уншдаггүй тул 50 гэдэг нь зөв тэтгэлэг эсэхийг мэдэхгүй, кодын одоогийн зан
  төлөвийг л тэмдэглэнэ.
- **Хүний тестээс ялгаа.** `test_5`, `var_54` гэх нэрээс юу шалгаж байгаа нь харагдахгүй. Оролт нь
  `b"4%3"` (байтууд 52, 37, 51 гэсэн оноо болдог), `False`, `[]`, `abs` функц гэх мэт хүн бичихгүй
  утгууд. Нэг тестэд хамааралгүй дуудлагууд холилдсон. Хүн 89.99/90 шиг зааг сонгодог бол Pynguin
  хайлтаа хамралтаар чиглүүлдэг, зааг гэдгийг мэдэхгүй.

### `@pytest.mark.xfail(strict=True)` яагаад тавигддаг вэ

Миний ажиллуулалтад xfail тест **гараагүй** (`grep -c xfail tests_pynguin/test_calc.py` → 0), гарсан
бүх exception нь `ValueError` байсан. Pynguin модулийн өөрийнх нь `raise` хийдэг exception-ийг хүлээгдсэн
гэж үзэж `pytest.raises`-ээр, бусдыг нь xfail-аар тэмдэглэдэг. Жишээ нь `calc.letter_grade("abc")` дуудвал
`TypeError: '<' not supported between instances of 'str' and 'int'` гарна. Энэ нь calc.py-ийн `raise` биш,
Python-ы `<` операторын алдаа. Спек зөвхөн тоон оноог тодорхойлдог тул мөр дамжуулахад TypeError гарах нь
спекийн зөрчил биш, өөрөөр хэлбэл xfail байгаа нь алдаа олсон гэсэн үг биш.

### Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** Хамгийн ойртсон нь `test_22`:

```python
    var_54 = calc_.scholarship(gpa_val=3.8, credits=var_30, has_violation=var_31)
    assert var_54 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_31, lab=var_54, quiz1=var_30, quiz2=var_54, exam=var_31
        )
```

Энд `lab=50` буюу спекийн 0-40-өөс гадуур утга орсон. Гэвч `ValueError` нь лабаас биш `quiz2=50`-аас
гарсан («Сорил 0-10 хооронд»): `total_score(0, 50, 0, 0, 0)` дуудвал алдаа өгөхгүй, 50 буцаана. Тест
ногоон тул алдаа далдлагдсан. Алдаатай утгыг буцаах үр дүнгээр нь «зөв» гэж assert хийсэн тест энэ
ажиллуулалтад гараагүй ч ийм оролт үүссэн бол Pynguin `assert var == 50` гэж хадгалах байсан, учир нь
түүнд «буруу» гэж хэлэх oracle байхгүй. 92.3% мөрийн хамралт нь код **ажилласныг** л хэлнэ, үр дүн нь
спекийг биелүүлснийг батлахгүй.
