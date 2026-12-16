# Batch 30 · final 522 pairs

Rows **28,993–29,514**, sent_029478 through sent_030000. All five [input hashes](inputs.json) match batch 29. The [preflight](preflight.json) verified the exported pairs against SQLite in read-only mode.

Both complete sentences were read in order for every pair. The [coverage](coverage.tsv) records **21,016 source and 21,016 target word occurrences**, with 229 internal hyphens checked component by component. Hyphenated words count once. Initials and abbreviation components count as words. Standalone numbers, punctuation and list markers without letters do not. All word positions, separators and internal hyphens align. There are no conversion-induced splits, joins, omissions or additions and no open alignment issues.

[Findings](findings.tsv) · [Outside comparisons](comparisons.tsv) · [Variant contexts](variants.tsv) · [Checkpoint](checkpoint.json)

## Three clear proposals in three sentences

| Row and ID | Current pair | Proposed pair | Basis |
| --- | --- | --- | --- |
| 29,207 · sent_029692 | корәше → qoräşe | көрәше → köräşe | The same sentence has көрәшкә. PDF §28 prints köräş. Missing dots changed the consonant as well as the vowel. |
| 29,269 · sent_029754 | aepy → aepy | aepy → ayıru | The street-lighting verb is аеру. Compare 28,246 and the 38 Cyrillic occurrences. Keep the lookalikes in the input. |
| 29,451 · sent_029936 | Һәмсполнительный → Hämspolnitelnıy | Һәмсполнительный → Hämspolnitelʼnıy | The intact ending in this hybrid precedes комитеты. The same Russian title at 1,228 and 2,530 preserves ль. Keep the opening and join. |

## Twelve judgments in nine sentences

Eight readings concern the compound Ниязколый, the конъюнктур family, Сакаева, four personal initials and Пушкарев. Four source decisions concern ВЛКСМ УК, the extra keyboard-layout token ehyfinshf, була аулы and the portal ending ruaдресы. These are source questions even though the current target accounts for each printed word. The findings record the evidence and conditions for changing them.

The joined номерлыРоссия and бюджетынаүзгәрешләр remain joined in both fields, and the repeated минутта and милек are accounted for twice. The back consonants in уҡ and барлыққа map to q, unlike the front or borrowed k conflicts in C06. No source cleanup is proposed for those.

## Consistency checks

Compared 7,199 folded word and component keys with 124,324 across all 29,514 pairs. All 41 keys with multiple target readings have contextual notes. The 100 comparison occurrences in 88 outside sentences carry no coverage credit. Examples include KFU for service centres versus QFU for the university, Oktyabrʼ for the revolution versus oktäbr for the month, and the villages Васильевка and Андреевка versus dative surnames.

The [five-batch review](../review-26-30/README.md) and [full near-duplicate screen](../near-duplicates-after-30/README.md) are ready. No findings were applied.
