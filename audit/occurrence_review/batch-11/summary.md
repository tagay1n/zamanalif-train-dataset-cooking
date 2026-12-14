# Batch 11 occurrence review

Completed **1,000 pairs in rows 9,998–10,997**, from `sent_010362` through `sent_011373`. The [release after batch 10](../review-6-10/J01-S08-release.json) removed two earlier rows and two later duplicates. The first unreviewed ID moved from row 10,000 to 9,998. The [input record](inputs.json) identifies the changed files and records the ordering and hashes of the 29,546-pair export, manifest, SQLite database, reference PDF and dataset card. All five hashes matched at completion. All 1,000 source texts and reconstructed targets matched their SQLite records.

## Coverage and alignment

The [coverage log](coverage.tsv) accounts for **40,833 source and 40,833 target word occurrences**. Each internally hyphenated word counts once. The review included the components on either side of all **559 internal hyphen boundaries**, personal initials, abbreviations, words in other scripts and separated word fragments. Digits, superscripts and punctuation were checked separately.

No conversion added, omitted, joined or split a word. At 10,598 the apostrophe in `об'ектларына` serves as a hard sign in `obyektlarına`. At 10,941 a [soft hyphen](soft_hyphens.tsv) disappears inside `Qızıqlı`. Both are one-to-one correspondences. Source breaks such as `чакы- рылучыларның` at 10,215 preserve both pieces. At 10,953 the line break after `саный-` and the Latin fragment `iap` occur on both sides. A possible reconstruction is `саныйлар → sanıylar`.

## Findings for review after batch 15

The [findings](findings.tsv) cover **179 occurrences in 139 pairs**. Clear corrections affect 24 pairs and judgment calls affect 119, with four pairs in both sets. Of the 154 judgment calls, 121 concern the source or layout in 89 pairs. The other 33 concern readings or spelling.

| Group | Clear | Judgment |
|---|---:|---:|
| Russian wording | 6 | 1 |
| Stem consonants, endings and compound boundaries | 6 | 0 |
| Learned stems and historical loans | 3 | 6 |
| Initials and symbols | 3 | 3 |
| Omitted ё | 2 | 2 |
| Vowels and glides | 2 | 1 |
| Names and places | 1 | 20 |
| Hamza | 1 | 0 |
| Script confusion | 1 | 0 |
| Source and layout | 0 | 121 |
| **Total** | **25** | **154** |

- The Russian gloss in 10,184 and title in 10,299 support `soderjaniye` and `razvitiye`. The singular representative in 10,995 takes Tatar possessive `upolnomoçennıyı`. Compare Russian plural `Natsionalʼnıye` at 10,951.
- In 10,120 and 10,757 the front-vowel stem күңел supports `kuñel` and `kuñeldän` while keeping the printed у. At 10,963 `курсәтелгән → kursätelgän` already follows the same decision.
- At 10,394 both К initials refer to [Камил Мотыйгый](https://tatarica.org/tat/razdely/sredstva-massovoj-informacii/shheslr/motyjgyj-kamil-motyjgulla-uly), written `Qamil Motıyğıy` in 25,309. At 10,990 the two Г initials refer to different people and neither expansion is certain.
- Check detached endings together. At 10,553 three joined examples of `АКШта` precede `АКШ та`. At 10,550 `итоглар да` could instead contain an additive particle. A decision to join would affect both sides.

Word numbers in the TSV files start at one. Character offsets start at zero. Multiword spans use their first word. The [numeric spans](numeric_spans.tsv) include exact offsets on both sides and use a nearby word as an anchor for a standalone number. Quoted TSV fields can contain line breaks. Blank proposals mark cases where the evidence does not establish a replacement.

No batch 11 changes were applied. The [checkpoint](checkpoint.json) resumes at row **10,998**, `sent_011374`. Comparisons outside this range did not advance coverage.
