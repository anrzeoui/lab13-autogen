# AI 1 — Claude

- **Хэрэгсэл:** Claude (claude.ai вэб)
- **Загвар:** Claude Sonnet 5.5
- **Огноо:** 2026-12-10
- **Оролт:** `calc.py`-г бүтнээр нь (толгойн СПЕЦИФИКАЦИ-тай) хавсаргасан.
- **Гаралт:** `tests_ai1/test_calc.py`

---

## Prompt 1 (эхний багц)

```
Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд,
parametrize ашигла. Спецификаци нь docstring-д бий.
(calc.py хавсаргасан)
```

**Үр дүн:** 48 тест (parametrize-ийн мөр бүрийг тоолсноор). Ажиллуулахад 47 ногоон, 1 улаан:
`test_total_score_out_of_range_raises[lab-41]` → `DID NOT RAISE <class 'ValueError'>`
(бүтэн гаралт: `results/pytest-ai1-red.txt`).
Спектэй тулгахад **код буруу** (спек: лаб 0-40, код `lab > 50`) → тестийг устгаагүй,
`xfail(strict=True)` тавьсан. Хамралт: `results/cov-ai1-before.json`.

---

## Prompt 2 (хэмжүүрээр давталт)

```
Тестүүдээ ажиллуулахад coverage-ийн гаралт ийм байна:

Name      Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------
calc.py      39      0     30      0   100%

Missing багана хоосон — мөр, салааны хамралт 100%. Гэхдээ хамралт өндөр байх нь
спекийг бүрэн шалгасан гэсэн үг биш. Спецификацид бичигдсэн боловч одоогийн
тестүүд шалгаагүй үлдсэн зан төлөвүүдийг олж, тэдгээрт нэмэлт pytest тест бич.
```

**Үр дүн:** 26 нэмэлт тест (float зааг, gpa-д мужаас гадуурх оноо, дарааллаас үл хамаарах,
scholarship-ийн хязгаар, total_score-ийн талбар бүрийн зааг, «буцаах утга ҮРГЭЛЖ 0-100»).
1 шинэ улаан тест: `test_total_score_result_always_between_0_and_100[lab]` →
`AssertionError: lab=41 -> 101` (`results/pytest-ai1-iter-red.txt`).
Мөн **код буруу** → `xfail(strict=True)`. Хамралт: `results/cov-ai1-after.json`.
