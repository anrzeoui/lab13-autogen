# AI 2 — ChatGPT (Codex CLI)

- **Хэрэгсэл:** OpenAI Codex CLI 0.169.0 (ChatGPT бүртгэлээр)
- **Загвар:** gpt-6-luna (reasoning effort: none)
- **Огноо:** 2026-12-15
- **Гаралт:** `tests_ai2/test_calc.py`

## Оролдлого 0 (амжилтгүй)

```
Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд,
parametrize ашигла. Спецификаци нь docstring-д бий.
(Модуль: энэ хавтасны calc.py. Файл бүү үүсгэ, бүү ажиллуул — зөвхөн test_calc.py-ийн бүрэн кодыг нэг python блокоор хариул.)
```

**Үр дүн:** AI файлыг уншилгүйгээр `calc`-д байхгүй `add`, `subtract`, `multiply`, `divide` функцүүдийн
тест зохиосон (hallucination). `ImportError` гарсан: `results/pytest-ai2-attempt0.txt`. Бүхэлд нь хассан.

## Prompt 1 (эхний багц)

`calc.py`-г спецификацитай нь бүтнээр prompt-ын төгсгөлд оруулсан.

```
Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд,
parametrize ашигла. Спецификаци нь docstring-д бий.
Зөвхөн test_calc.py-ийн бүрэн кодыг нэг python блокоор хариул.

calc.py:
(calc.py-ийн бүрэн агуулга)
```

**Үр дүн:** 44 тест, бүгд ногоон (`results/pytest-ai2-red.txt`). Лабын дээд заагийг спекийн 40-өөр биш,
кодын 50-аар (`50.01`) шалгасан тул нуугдсан алдааг алгассан. Хамралт: `results/cov-ai2-before.json`.

## Prompt 2 (хэмжүүрээр давталт, нэг яриан дотор)

```
Тестүүдээ ажиллуулахад coverage-ийн гаралт ийм байна:

Name      Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------
calc.py      39      0     30      0   100%

Missing багана хоосон — мөр, салааны хамралт 100%. Гэхдээ хамралт өндөр байх нь
спекийг бүрэн шалгасан гэсэн үг биш. Спецификацид бичигдсэн боловч одоогийн
тестүүд шалгаагүй үлдсэн зан төлөвүүдийг олж, тэдгээрт нэмэлт pytest тест бич.
Зөвхөн нэмэх тестүүдийг нэг python блокоор хариул.
```

**Үр дүн:** 10 нэмэлт тест, 1 улаан: `test_total_score_lab_limit_matches_spec[parts1-None]` (`lab=40.01`) →
`DID NOT RAISE <class 'ValueError'>` (`results/pytest-ai2-iter-red.txt`). Код буруу тул
`xfail(strict=True)` тавьсан. Хамралт: `results/cov-ai2-after.json`.
