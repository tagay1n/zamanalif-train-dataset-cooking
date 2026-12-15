# Batch 23 · third of five before review

Rows **21,994–22,993** run from sent_022448 through sent_023453 in the 29,515-pair export. All [input hashes](inputs.json) match batch 22. The export is ordered by stable ID after selection and exact-pair deduplication. No dataset changes were made. Hold decisions until batch 25.

| Measure | Result |
| --- | ---: |
| Complete pairs reviewed in order | 1,000 |
| Word occurrences per side | 40,211 |
| Internal hyphen boundaries | 440 |
| Unresolved alignment questions | 0 |
| Clear corrections | 12 in 11 pairs |
| Spelling and interpretation questions | 9 in 6 pairs |
| Possible source repairs | 2 in 2 pairs |
| Total judgment cases | 11 in 8 pairs |
| All findings | 23 in 19 pairs |
| Comparisons outside the batch | 10 occurrences in 8 pairs, excluded above |

[Coverage](coverage.tsv) gives each pair’s ID, counts, open positions and a contextual note. [Findings](findings.tsv) records the current spelling, proposal, reasoning, rule, both contexts and any external evidence. Rows and word positions start at one. Character offsets start at zero in the decoded fields. The full span includes the digit at 22,766. [Comparisons](comparisons.tsv) records other occurrences without granting coverage. At 22,898, the earlier [comparison](../batch-22/comparisons.tsv) now has its own in-batch finding. Count that ID and position only once in the review queue.

## Checks

The [PDF](../../../docs/Latin%20grafikası%20nigezendä%20tatar%20alfavitın%20torğızu%20turında.pdf) and [dataset decisions](../../../DATASET_CARD.md) governed the contextual review. Each pair was read in sequence, including ordinary words, repetitions and both sides of each hyphen. The second pass compared words, components, related stems and inflections across the export and checked letter patterns, initials, acronyms, mixed scripts, glides, ё, suffixes and clusters.

The [read-only SQLite check](preflight.json) matched all 1,000 IDs, source texts and resolved targets using the manifest policy. The [pending Baltic edits](../repeat-16-20/Baltic-applied.json) fall outside these rows. Word counts include initials, Roman numerals and alphabetic suffixes next to digits. Numbers and punctuation alone are excluded. Internal hyphens and apostrophes stay inside the word. Each occurrence and each intervening separator aligned. There were no conversion-side additions, omissions, splits or joins. Printed breaks such as тари- хы at 22,294, икен- челәр and Вата- ныннан at 22,790 and тер- миннар at 22,844 remain on both sides. The joins in рәсмисайтында at 22,802 and Шубанавыл at 22,866 are also shared.

## Clear proposals, Latin side only

| Issue | Rows | Proposed reading |
| --- | --- | --- |
| Tatar surname stems | 22,109 and 22,898 | Bähawetdinev and Färwazetdinov. Keep v in the surname endings. |
| Lookalike letters | 22,113 · 22,216 · 22,394 · 22,915 | MMV, Qarar, TP and Rar. Preserve the printed source and surrounding text. |
| Omitted ё | 22,273 and 22,303 twice | Xyoglund and Levaşovo. The latter follows §36 after ш. |
| Dative after v | 22,557 and 22,968 | BOGOLYUBOVQA and Brankovqa. Compare lexical -ka in Матвеевка at 22,753. |
| Russian plural agreement | 22,575 | slebuyuşçiye. Keep printed б. Compare [the earlier note on sent_023034](../review-11-15/clear.md#L228). |

The [tax service](https://www.nalog.gov.ru/rn77/about_fts/docs/8993615/) identifies ММВ by order number and subject. Leave the unrelated year discrepancy untouched. The [conference proceedings](https://www.lihachev.ru/pic/site/files/lihcht/2010_Sbornik/Tom_1_2010/000_Plenarnoe_zasedanie/060_Aleksandr_Rar.pdf#page=1) identify Александр Рар by his post, and the [Budapest trial record](https://mek.oszk.hu/10900/10919/10919.pdf#page=32) names Lazar Brankov. The sources establish identities. The card’s lookalike policy and dative rule determine spelling.

## Open questions and retained readings

- Name readings remain provisional at 22,060, 22,151, 22,369 and 22,635. The four Г initials at 22,585 need separate expansions. At 22,621 the form һәлак in һәлак булу raises the same q versus k question as 21,358 and 21,705. Compare the longer noun һәлакәт in 22,166 and 22,349.
- Only two source issues remain open. At 22,203 the repeated centre appears as Күпфункцияле and кулфункцияле, leaving an apparent кул with a misleading k. At 22,766 a digit displaces the б of һ. б. at the end of a list. A repair would affect both fields.
- As in [batch 22](../batch-22/summary.md), keep literal ж → j and җ → c when the spelling accounts for the text. Examples include the paired forms in 22,054, 22,092, 22,130, 22,259, 22,455 and 22,746. At 22,754 the first harvesting compound is урып-җыю → urıp-cıyu, the second урып-жыю → urıp-jıyu. Both conversions follow the printed letters. At 22,412 the [abbreviation table](../../../DATASET_CARD.md#L477) supplies both ААЖ → AAJ and ААҖ → AAC. At 22,258 and 22,596 the service centre has both КФУ and КФҮ, with U and Ü respectively.
- The French association in 22,587 retains Volonter as in the [previous comparison](../repeat-16-20/index.md#L556). Compare the common noun волонтёр at 22,173. Keep Velikie Luki in the Tatar narration at 22,224 and 22,774, consistent with the [earlier place-name decision](../review-1-5/judgment.md#L401). The Russian company name in 22,925 has Umnıye maşinı.
- The retained initials follow [Нил Гафур улы](https://tatarica.org/application/files/5117/3202/5195/TE-tat-6-2.pdf#page=190) at 22,029, [Клара Зыя кызы](https://tatarica.org/tat/razdely/istoriya/novejshee-vremya/personalii/zinnatullina-klara-zievna) at 22,042, [Әмир Галимҗан улы](https://tatarica.org/tat/razdely/istoriya/novejshee-vremya/personalii/utyashev-amir-galimzyanovich) at 22,587 and [Мөхәммәтгали Гыйльмегали улы](https://tatarica.org/tat/razdely/nauka/personalii/arslanov-mhmmtgali-gyjlmegali-uly) at 22,591. The [press office listing](https://sj-rt.ru/sekciya-korporativnyx-smi/) gives Жаудятовна at 22,608. At 22,809 and 22,898, [Галимович](https://e-nkama.ru/uprava/structure/1733/) and [Галимзянович](https://tat.perm.ru/contacts.htm) support Ğ.

[Checkpoint](checkpoint.json) · Batch 24 starts at row 22,994, sent_023454. There are 6,522 pairs left. Repeat the [near-duplicate screen](../near-duplicates-after-15/README.md) once the entire scan is complete.
