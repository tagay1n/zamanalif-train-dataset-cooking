# Batch 10 occurrence review

Reviewed all **1,000 pairs in rows 9,000–9,999**, from `sent_009350` through `sent_010361`. The [five input hashes](inputs.json) match batch 9 and were checked again at completion. The export has 29,550 physical lines in ascending sample ID order. SQLite source text and the target reconstructed from the stored annotations, reviews and policy matched every pair.

## Coverage

[Coverage](coverage.tsv) accounts for **40,491 source and 40,491 target word occurrences**. Each hyphenated word counts once. The review included both sides of all **619 internal hyphen boundaries**, along with initials and words in other scripts. Numerals, punctuation and superscripts were checked separately. No [discretionary breaks](soft_hyphens.tsv) or [numeric spans requiring repair](numeric_spans.tsv) were found.

No conversion added, dropped, split or joined a word. All separators matched. The source already has such forms as `туфли ләренә` at 9,883 and `Чүпрәлеавыл` twice at 9,694. In 9,960, both `күп фатирлы` and `күпфатирлы` retain their printed boundaries. The [parallel preface](https://lkprf.ru/library/4487.html) supports checking the abbreviation `Ме рт` at 9,947. Both pieces are present.

## Findings pending review

The [ledger](findings.tsv) has **122 occurrences across 103 pairs**. Clear corrections affect 40 pairs and judgment calls affect 64. One pair has both. Positions count words from one and character offsets from zero. The 77 judgment calls include 40 source or layout questions. A suggested space, hyphen or source repair requires a decision for both sides.

| Group | Clear | Judgment |
|---|---:|---:|
| Vowels and glides | 12 | 2 |
| Stem consonants and endings | 10 | 7 |
| Names and places | 9 | 11 |
| Russian phrases and titles | 6 | 2 |
| Initials and symbols | 5 | 1 |
| Hamza and softness | 2 | 4 |
| Omitted ё | 1 | 10 |
| Source and layout | 0 | 40 |
| **Total** | **45** | **77** |

### Decisions to consider together

- The five uses of `яш` in 9,143, 9,336 and 9,355 mean young and call for `yäş`. Compare the correctly inflected forms at 9,956. At 9,066, 9,400 and 9,525, four separated endings need `e` instead of `yı`.
- The Russian titles at 9,907, 9,952 and 9,977 support `Tatariya`, `Otkrıtiye` and `Politiçeskiye`. At 9,047, the [specific company example](../../../DATASET_CARD.md#L154) gives `Beryozovskie`, while the [Russian ending decision](../../../DATASET_CARD.md#russian-wording-inside-tatar-prose) suggests `Beryozovskiye`. The choice concerns the ending alone.
- At 9,804 the passage at 2,233 supports `terminlaşqan`. The [historic verse](https://www.cheloveknauka.com/istoricheskie-pesni-v-tatarskom-folklore) at 9,971 uses `ака` for flowing water, supporting `aqa` as in [C17](../review-1-5/clear.md#c17).
- At 9,764 the [dictionary](https://mgmtmo.ru/edumat/OD/rus/Eskova_dictionary_difficulties.pdf#page=168) allows both readings of комбайнер. **Choose at most one** of the two proposed replacements. One makes both stems `kombayner`, the other makes both `kombaynyor`.
- Review the [singer’s](https://www.azatliq.org/a/29783664.html) `Awzalova` at 9,332 together with `Avzalova` at 8,529. For `Чепья` at 9,873, the [local newspaper](https://baltaci.ru/news/khezmtk-90/tkne-sargaygan-kgaz-bitlrend) uses the back-vowel locative `Чепьяда` in discussing the same publication. Confirm the final vowel before changing other occurrences.

No changes applied. The [checkpoint](checkpoint.json) marks the [five-batch review](../batches-6-10.md) as due. The next unreviewed pair is at row 10,000, `sent_010362`.
