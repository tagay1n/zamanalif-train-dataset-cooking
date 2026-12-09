# Hyphenated words

The hyphen review is complete. The final batch changed 34 occurrences in 32 sentences and confirmed 8 existing readings. Two standalone occurrences of Сылва were corrected earlier. In the [review register](review.tsv), `current` is the spelling observed during the scan and `proposed` is the approved replacement for rows marked `applied`. Offsets refer to the original snapshot. [Dataset card](../../DATASET_CARD.md#names-and-places)

| What the hyphen marks | Example and finding |
| --- | --- |
| Two words | All 32 instances of `социал-демократик → sotsial-demokratik` agree with both standalone components. The two river names keep the same spelling in either order, `İdel-Jayıq` and `Jayıq-İdel`. |
| A break inside a word | `фи-дакарь → fi-dakär` follows 52 unsplit instances of `фидакарь → fidakär`. In the breathing exercise, the syllabified form is `ki-ye-ren-ke-lek`. |
| A change of meaning | `объективка` names a personnel record in one compound. A separate occurrence refers to an optical lens with a dative suffix, `obyektivqa`. |

For name and abbreviation cases, outside sources identify the referent or expansion. The approved spelling follows the corpus and the dataset policy. [Theatre company history](https://kazanutlary.ru/j-archive/journal-materials/1956-10/tatar-teatry-tarikhynnan) · [Qormaşi biography](https://tatarica.org/tat/razdely/kultura/literatura/personalii/kurmashi) · [KFU laboratory on ЯМР](https://kpfu.ru/physics/struktura/kafedry/mrs/nmr/yadernyj-magnitnyj-rezonans-2834.html)

The Arabic spelling of Kamalov’s epithet supports `әл-Казани → äl-Qazani`. In the prayer in `sent_001042`, the Arabic text accompanying the Cyrillic transcription shows the same article in both places, giving `näbiyyikä-l` and `mäkiini-l`. [Study of Kamalov’s text](https://philology-journal.ru/article/phil20230504/pdf#page=2)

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
