# Hyphenated words in the training release

All 32 occurrences of **социал-демократик** give **sotsial-demokratik**, with the initial capital where the source has one. The independent evidence supports both parts. Standalone социал gives sotsial twice. Standalone демократик gives demokratik 151 times, and the reference PDF prints the same spelling. Across all 140 expressions beginning with социал-демократ, the release uses sotsial-demokrat throughout. They occur in 110 sentences.

## Findings for review

The [occurrence register](review.tsv) lists 23 proposed corrections across 20 spellings, plus 19 occurrences still open for discussion. Each row gives the sentence ID, zero-based offsets into both released strings, the current Latin, context and the reason. A proposed spelling preserves the separators printed in the source. The final rows record selected cases where the context supports the current spelling.

| Confidence | Occurrences | Examples of current → proposed Latin | Basis |
| --- | ---: | --- | --- |
| High | 17 | Kazan-Kavkaz → Qazan-Kavkaz; İdel-Jayık → İdel-Jayıq; artist-artistqalarıbıznıñ → artist-artistkalarıbıznıñ | The same city, river or lexical stem has an independent attestation. Жаек-Идел supplies a particularly close comparison in reverse order. |
| High, included above | 10 | fi-daqar → fi-dakär; kon-trolgä → kon-trolʼgä; kä-ğazlär → qä-ğazlär | The hyphen divides one word. Removing it for comparison reveals an exact unsplit Cyrillic form with the same meaning and inflection. |
| Medium | 6 | professor-prepodawatellär → professor-prepodavatelʼlär; Nurlat-Quzaykino → Nurlat-Kuzaykino; BİO-YMR → BİO-YAMR | These depend on an analogous inflection, identification of a name, or interpretation of an abbreviation. The register gives the evidence separately for each. |
| Discuss | 19 | One historical quotation uses both -e and -yı for written -е. | The variation is real. Choosing a target requires a decision about the referent, the construction or the treatment of quoted speech. |

The Сылва review is complete. Two standalone occurrences changed from `Sılwa` to `Sılva`. Both compounds already had `v`. The register gives the original targets and marks the two corrections as applied. The inventories and input hashes describe the release at the start of the scan. [Dataset card](../../DATASET_CARD.md#names-and-places)

In the breathing exercise, the reviewer prefers **ki-ye-ren-ke-lek** for the deliberately syllabified word. The five unsplit occurrences have **kierenkelek**.

The historical theatre company and the author's short and full names can be checked independently. The proposed Latin spellings come from the release. Kazan Federal University also identifies ЯМР as the Russian initialism for *ядерный магнитный резонанс*, relevant to the two near-duplicate lecture announcements. [Theatre history](https://kazanutlary.ru/j-archive/journal-materials/1956-10/tatar-teatry-tarikhynnan) · [Tatarica biography](https://tatarica.org/tat/razdely/kultura/literatura/personalii/kurmashi) · [KFU magnetic resonance laboratory](https://kpfu.ru/physics/struktura/kafedry/mrs/nmr/yadernyj-magnitnyj-rezonans-2834.html)

Two comparisons illustrate why a global replacement would introduce errors. In объективка-гражданнар, объективка is a personnel record. In объективка → obyektivqa elsewhere, an optical lens takes the dative. Волонтер-экологлар contains the common noun with omitted ё, while Комбатан Волонтер names a French association.

## Coverage and limits

The scan aligned **17,778 joined expressions** and **35,856 component occurrences** across all **29,551 sentence pairs**. Of these expressions, 15,796 contain a hyphen and at least two Cyrillic-bearing parts. The wider inventory includes numbers, acronyms, mixed scripts, repeated separators and unspaced typographic dashes. An independent delimiter count confirmed all 18,078 boundaries. Discretionary soft hyphens were ignored for matching. Offsets refer to the original strings. Spaced punctuation falls outside this inventory.

Each component was compared with standalone and inflected forms, other compounds, recorded PDF and dataset-card examples, Academy examples, reviewed dictionary entries and converter predictions. Historical sources can use a hyphen inside one word, so the scan also compared consecutive components rejoined. Of 2,117 exact comparisons with unsplit words, 2,098 matched and 19 differed. Some comparisons overlap within a single occurrence.

Coverage is exhaustive for the specified separators. Independent linguistic evidence varies. For 2,200 distinct Cyrillic-bearing component readings, the first pass found no standalone example, suffix-based relative, exact reference or reviewed dictionary entry. The family and rejoined-word passes offer additional comparisons. A converter prediction, a shared prefix or agreement among duplicate sentences alone cannot establish a spelling.

## Resuming the scan

From the repository root, use the project environment and the Apertium Tatar transducer. The first two commands build the local morphology checkpoint from the live release. If a checkpoint for the same inputs already contains the morphology table, start with the third command.

```sh
.venv/bin/python audit/full_scan/index.py
.venv/bin/python audit/full_scan/common.py
.venv/bin/python audit/hyphen_components/scan.py
.venv/bin/python audit/hyphen_components/families.py
```

[Coverage and input hashes](coverage.json) identify the audited snapshot. The [review register](review.tsv) preserves the findings and decisions. For the original comparison tables, see commit `b8021d2`.

The commands above regenerate six local tables. The first pass writes `components.tsv.gz`, `standalone.tsv.gz` and `evidence.tsv`. The second writes `family-contrasts.tsv`, `joined-word-checks.tsv.gz` and `joined-family-contrasts.tsv`.
