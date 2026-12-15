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

## AI хэрэгслийн ашиглалт

Энэ лабын ажилд дараах AI хэрэгслүүдийг ашигласан.

- **Claude Code (Claude Opus 5.5):** командуудыг ажиллуулах, `results/` гаралтыг үүсгэх, README болон
  `prompts/`-ийн тайлбарыг бичихэд туслуулсан. Тоо бүрийг `results/` доторх файлуудаас авсан бөгөөд
  `pytest`, `covpct.py`-аар дахин ажиллуулж шалгасан.
- **Хэсэг C, AI 1:** Claude Sonnet 5.5 (claude.ai), `prompts/ai1.md`.
- **Хэсэг C, AI 2:** ChatGPT, Codex CLI, gpt-6-luna, `prompts/ai2.md`.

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

## Хэсэг B — Hypothesis (шинж чанарт суурилсан)

`tests_hypothesis/test_properties.py` — **13 шинж чанар, 5 төрөл**:

| # | Шинж чанар | Төрөл |
|---|---|---|
| 1 | `test_letter_grade_in_valid_set`: 0..100 → {A,B,C,D,F} | Гаралтын олонлог |
| 2 | `test_letter_grade_monotonic`: оноо өсөхөд дүн буурахгүй | Монотон |
| 3 | `test_letter_grade_out_of_range_raises`: мужаас гадуур → ValueError | Алдааны гэрээ |
| 4 | `test_gpa_in_range`: голч 0..4 | Муж / инвариант |
| 5 | `test_gpa_metamorphic_permutation_and_duplication`: дараалал солих, давхарлахад голч ижил | Метаморф |
| 6 | `test_gpa_invalid_raises`: хоосон эсвэл буруу оноотой жагсаалт → ValueError | Алдааны гэрээ |
| 7 | `test_scholarship_output_set_and_violation`: {0,50,70,100}, зөрчилтэй бол 0 | Гаралтын олонлог |
| 8 | `test_scholarship_monotonic_in_gpa`: голч өсөхөд тэтгэлэг буурахгүй | Монотон |
| 9 | `test_scholarship_invalid_raises`: буруу gpa/credits → ValueError | Алдааны гэрээ |
| 10 | `test_total_score_in_range`: хүчинтэй оролтод 0..100 | Муж / инвариант |
| 11 | `test_total_score_metamorphic_additive`: нэг талбарт δ нэмэхэд нийлбэр δ-аар өснө | Метаморф |
| 12 | `test_total_score_below_range_raises[талбар]`: нэг талбар 0-ээс доош | Алдааны гэрээ |
| 13 | `test_total_score_above_range_raises[талбар]`: нэг талбар дээд хязгаараас дээш | Алдааны гэрээ |

12, 13-р шинж нь таван талбар тус бүрд **нэгийг нь** спекийн мужаас гадуур (хязгаараас 1e-9-өөс 1000
хүртэл зайд), бусад дөрвийг мужид нь үүсгэдэг. Доод зайг 0 биш 1e-9 болгосон шалтгаан: `10 + 5e-324`
нь float-д яг `10.0` болдог тул хүчинтэй оролт болж, худал улаан тест өгнө.

### Унасан гаралт ба хумисан сөрөг жишээ (`results/hypothesis-bug.txt`)

Ажиллуулалт: 1 failed, 20 passed.

```text
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing test case: test_total_score_above_range_raises(
E           field='lab',
E           others={'att': 0.0,
E               'lab': 0.0,
E               'quiz1': 0.0,
E               'quiz2': 0.0,
E               'exam': 0.0},  # or any other generated value
E           excess=1.0,
E       )
```

Сөрөг жишээ нь **lab = 40 + 1.0 = 41.0**, бусад талбар 0. Спекээр лаб 0-40, гадуур бол ValueError.
Харин `calc.py:62` нь `if lab < 0 or lab > 50` гэж шалгадаг тул 41-ийг хүлээн авч 41 буцаана. Алдааны
мессеж нь өөрөө «Лаб 0-40 хооронд» гэдэг нь код буруу болохыг давхар харуулна. Мөн
`total_score(10, 41, 10, 10, 30) = 101` болж «буцаах утга ҮРГЭЛЖ 0-100» гэсэн заалт ч зөрчигдөнө.
10-р шинж үүнийг барихгүй, учир нь оролтыг нь зөвхөн хүчинтэй мужаас үүсгэдэг.

### Тогтоолт ба хамралт

Сөрөг жишээг (бусад талбар бүгд 0.0, `excess=1.0`) `@example`-аар тогтоож, зөвхөн `lab` параметрт
`xfail(strict=True)` тавьсан. Бусад дөрвөн талбарын гэрээ хэвийн шалгагдсаар байна. `.hypothesis/` нь
gitignore-д байдаг тул шинэ clone дээр олдсон жишээ алга болно, `@example` түүнийг заавал давтана.
Алдаа засагдвал `strict=True` XPASS-ийг улаан болгож, тэмдэглэгээг авахыг сануулна.

**Хамралт** (`results/pytest-hypothesis.txt`, `results/cov-hypothesis.json`): 20 passed, 1 xfailed;
**Line 39/39 = 100.0%, Branch 30/30 = 100.0%**.

## Хэсэг C — LLM: хоёр AI-гийн уралдаан

### AI 1 — Claude Sonnet 5.5 (`prompts/ai1.md`)

Эхний prompt-оор 48 тест гарч, 1 нь улаан болсон (`results/pytest-ai1-red.txt`). Давталтаар 26 тест
нэмэгдэж, дахин 1 улаан гарсан (`results/pytest-ai1-iter-red.txt`). Хоёуланд нь код буруу байсан,
спекийг зөрчсөн хүлээлт (hallucination) гараагүй.

| Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|
| `test_total_score_out_of_range_raises[lab-41]` | `Failed: DID NOT RAISE <class 'ValueError'>` | **Код** (`calc.py:62`, спек лаб 0-40) | Устгаагүй, `xfail(strict=True)` |
| `test_total_score_result_always_between_0_and_100[lab]` | `AssertionError: lab=41 -> 101` | **Код** (спек «ҮРГЭЛЖ 0-100») | Устгаагүй, `xfail(strict=True)` |

| Үе шат | Тест | Line % | Branch % |
|---|---|---|---|
| Өмнө (`cov-ai1-before.json`) | 47 passed, 1 xfailed | 39/39 = 100.0% | 30/30 = 100.0% |
| Дараа (`cov-ai1-after.json`) | 72 passed, 2 xfailed | 39/39 = 100.0% | 30/30 = 100.0% |

Эхний багц аль хэдийн 100% байсан тул Missing багана хоосон байв. Иймд давталтад «спекэд байгаа ч
шалгагдаагүй зан төлөв»-ийг асуусан. Хамралтын тоо өөрчлөгдөөгүй мөртлөө алдааг 0-100 инвариантаар
барьсан шинэ тест нэмэгдсэн.

### AI 2 — ChatGPT, Codex CLI, gpt-6-luna (`prompts/ai2.md`)

| Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|
| Оролдлого 0: `test_add`, `test_divide` зэрэг бүх файл (`pytest-ai2-attempt0.txt`) | `ImportError: cannot import name 'add' from 'calc'` | **AI** (hallucination: модульд байхгүй функц) | Бүхэлд нь хасаж, `calc.py`-ийн агуулгыг prompt-д шууд оруулан дахин асуусан |
| `test_total_score_lab_limit_matches_spec[parts1-None]` (`pytest-ai2-iter-red.txt`) | `Failed: DID NOT RAISE <class 'ValueError'>` (`lab=40.01`) | **Код** (`calc.py:62`, спек лаб 0-40) | Устгаагүй, `xfail(strict=True)` |

| Үе шат | Тест | Line % | Branch % |
|---|---|---|---|
| Өмнө (`cov-ai2-before.json`) | 44 passed | 39/39 = 100.0% | 30/30 = 100.0% |
| Дараа (`cov-ai2-after.json`) | 53 passed, 1 xfailed | 39/39 = 100.0% | 30/30 = 100.0% |

Prompt 1-ийн багц 44 тестээрээ бүгд ногоон, 100% хамралттай мөртлөө алдааг **алгассан**. Учир нь лабын
дээд заагийг `((0, 50.01, 0, 0, 0), "Лаб")` гэж спекээс биш кодын `lab > 50` нөхцөлөөс авсан. Улаан
тест байхгүй тул энэ алдаа зөвхөн тестийг спектэй тулгаж уншихад харагдана. «Спекэд байгаа ч
шалгаагүй зүйлийг ол» гэсэн давталтын дараа `lab=40.01` тест бичиж, алдааг барьсан.

### AI нуугдсан алдааг олсон уу?

**Хоёулаа олсон, гэхдээ өөр үед:** AI 1 эхний prompt-оор, AI 2 зөвхөн давталтын дараа. Алдааг олоход
«лаб 0-40» гэсэн спек хэрэгтэй, тэр нь 41-д ValueError гарах ёстойг хэлж өгдөг oracle юм. Зөвхөн код
өгвөл `lab > 50`-ийг буруу гэж үзэх үндэслэл байхгүй. AI 2-ын эхний багцаас харахад спек өгсөн ч
AI кодоо дагаад явчихаж болдог, иймд спек нь зайлшгүй боловч хангалттай нөхцөл биш.

## Гурван аргын харьцуулалт

Тоо бүр `results/cov-*.json`-оос `covpct.py`-аар гарсан. AI-ийн мөр давталтын дараах тоо.

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---|---|---|
| Pynguin | 92.3% (36/39) | 90.0% (27/30) | Үгүй |
| Hypothesis | 100.0% (39/39) | 100.0% (30/30) | Тийм, `lab=41.0` |
| AI 1 (Claude Sonnet 5.5) | 100.0% (39/39) | 100.0% (30/30) | Тийм, эхний prompt-оор (`lab=41`) |
| AI 2 (ChatGPT, gpt-6-luna) | 100.0% (39/39) | 100.0% (30/30) | Тийм, зөвхөн давталтын дараа (`lab=40.01`) |

## Дүгнэлт

Pynguin 60 секундын хайлтаар, хүний оролцоогүйгээр 92.3% мөрийн хамралт өгсөн нь хурдны хувьд давуу
тал байв. Гэвч түүний assertion одоогийн зан төлөвийг хуулдаг тул `lab=50` оролт үүсгэсэн ч алдааг
анзаараагүй. Hypothesis алдааг хамгийн ойлгомжтой хэлбэрээр, `lab=41.0` гэсэн хумисан жишээгээр
харуулсан. Харин энэ нь талбар бүрийн алдааны гэрээг мужаас гадуур шалгасны ач бөгөөд «үр дүн 0-100»
гэсэн шинж дангаараа ногоон үлдсэн. LLM уншигдахуйц, зааг утгатай тестийг хамгийн хурдан бичсэн боловч
чанар нь тогтворгүй: AI 1 алдааг шууд барьсан, AI 2 эхлээд байхгүй функц зохиож, дараа нь кодын буруу
заагийг дагасан. Хамралт өндөр нь алдаа олдсон гэсэн үг биш, үүний хамгийн тод нотолгоо нь AI 2-ын эхний
багц 100% хамралттай мөртлөө алдааг алгассан явдал юм. Лекц 9, 11-ийн санаатай энэ нийцнэ: хамралт
код ажилласныг л хэмждэг, тестийн хүчийг assertion болон oracle шийддэг. Иймд спекгүй хуучин кодыг
өөрчлөхийн өмнө Pynguin-аар regression хамгаалалт үүсгэх, дүн, тэтгэлэг, төлбөр шиг тодорхой дүрэмтэй
модульд Hypothesis хэрэглэх нь зүйтэй. LLM-ийг өдөр тутмын хөгжүүлэлтэд зааг тестийн ноорог бичүүлэхэд
ашиглаж, тест бүрийг ногоон байсан ч спектэй тулгаж хянах хэрэгтэй.

## Дахин ажиллуулах

```bash
python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
pytest
for f in results/cov-*.json; do python covpct.py "$f"; done
git diff Starter HEAD -- calc.py   # хоосон
```
