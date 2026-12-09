# Hyphenated words

The [review register](review.tsv) contains the original and proposed spelling, sentence ID, zero-based offsets in both strings, context and comparison for each case. There are **23 proposed corrections** across 20 spellings (17 high-confidence and 6 medium-confidence occurrences), plus **19 occurrences for discussion**. Two standalone occurrences of `Сылва → Sılva` have been corrected in SQLite. Both compounds already had `v`. [Dataset card](../../DATASET_CARD.md#names-and-places)

| What the hyphen marks | Example and finding |
| --- | --- |
| Two words | All 32 instances of `социал-демократик → sotsial-demokratik` agree with both standalone components. In `Идел-Жаек → İdel-Jayık`, the reversed pair `Жаек-Идел → Jayıq-İdel` supports changing the final `k` to `q`. |
| A break inside a word | `фи-дакарь → fi-daqar` conflicts with 52 unsplit instances of `фидакарь → fidakär`. The proposal is `fi-dakär`. In the breathing exercise, the preferred syllabified form is `ki-ye-ren-ke-lek`. |
| A change of meaning | `объективка` names a personnel record in one compound. A separate occurrence refers to an optical lens with a dative suffix, `obyektivqa`. |

For name and abbreviation cases, outside sources identify the referent or expansion. The spelling proposal then follows the corpus and the dataset policy. [Theatre company history](https://kazanutlary.ru/j-archive/journal-materials/1956-10/tatar-teatry-tarikhynnan) · [Qormaşi biography](https://tatarica.org/tat/razdely/kultura/literatura/personalii/kurmashi) · [KFU laboratory on ЯМР](https://kpfu.ru/physics/struktura/kafedry/mrs/nmr/yadernyj-magnitnyj-rezonans-2834.html)

## Coverage and reruns

The scan aligned 35,856 components in 17,778 joined expressions across all 29,551 pairs. It included unspaced dashes and ignored discretionary soft hyphens for matching. Offsets refer to the original strings. Rejoining adjacent parts yielded 2,117 exact comparisons with unsplit words, including 19 differences. For 2,200 Cyrillic-bearing readings the first pass found no standalone example, suffix-based relative, exact reference or reviewed dictionary entry. [Snapshot and counts](coverage.json)

To scan the live release, run these commands from the repository root with the project environment and the Apertium Tatar transducer. Start at the third command if the morphology checkpoint is already built for the same inputs.

```sh
.venv/bin/python audit/full_scan/index.py
.venv/bin/python audit/full_scan/common.py
.venv/bin/python audit/hyphen_components/scan.py
.venv/bin/python audit/hyphen_components/families.py
```

The scan regenerates its local comparison tables and refreshes `coverage.json`. The original tables are available at commit `b8021d2`.
