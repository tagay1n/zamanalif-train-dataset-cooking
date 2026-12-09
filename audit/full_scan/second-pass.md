# What the first scan missed

The first pass indexed every released pair. Its linguistic findings came from selected rules, lexical comparisons and readings of particular passages. Several checks used fixed lists of stems. An entry could appear in a comparison table and never reach the main review list. Reproducing the export tested the pipeline and the snapshot. It could also reproduce a consistently wrong spelling.

## Changes to the review

| Area | What the second pass established |
|---|---|
| Undotted ё | The main review now includes 77 additional occurrences. In sent_008317, a list of vehicles and artillery has `бронетранспортер → bronetransporter`, with proposed `bronetransportyor`. Sent_003917 uses `чертежлар` for engineering drawings. Sent_003859 refers to Peter the Great as `Бөек Петрның`, with proposed `Pyotrnıñ`. Other individuals' names remain occurrence-level decisions. |
| Tatar suffixes | Added 54 review flags by looking for the Latin suffix readings across the vocabulary. In sent_018587, `монтажлаганнан соң` and `демонтажлаганнан соң` occur in parallel. The latter has `demontajlagannan`, with proposed `demontajlağannan`. In 36 occurrences of `факттагы → fakttagı`, §65 gives `faktagı` as a partial correction. Applying the proposed suffix reading as well gives **`faktağı`**. The analogous combined proposal for `фронттагыларның` is `fronttağılarnıñ`. The reference prints both `baştağıları` and `paragraflardagı`, so the suffix comparison remains open for review. |
| Consonant boundaries | Several tempting §65 candidates have no matching suffix at the repeated consonant. Sent_011712 contains the Russian compound adjective `посттравматик`. Sent_028816 prints `подпункттны`, where the case suffix starts with н. Five apparent source anomalies now have explicit review flags. The surname in `Р. Люксембургга каршы` is also flagged for the printed dative. |
| Abbreviations | Sent_001148 contains `110/10 кВ`. Its base was missing from the first inventory. Checking mixed-case strings independently added `кВ` (15 occurrences), `мкЗв` (2), `мкТл` (1) and `Гкал` (10). The inflected `кВтка` is now grouped under the existing base `кВт`. The staged list has 460 distinct base strings. |

[Grouped proposals](review-by-form.tsv) · [Findings with sentence locations](findings.tsv.gz) · [Abbreviation bases](abbreviation-bases.tsv)

## Independent checks

- **Previously unflagged passages.** I read both sides of 30 complete sentence pairs. The sample came from the 25,047 release records with no first-pass status of `agreed change`, `review` or `hypothesis changes`. Selection used the lowest SHA-256 digests of the UTF-8 string `rescreen-v1/` followed by the sentence ID. The saved list fixes the sample even though the findings have since changed. This sample exposed the missing кВ entry. Thirty passages cannot establish a corpus-wide error rate. [Sample and reading notes](second-pass-sample.tsv)
- **All twelve months.** An independent check compared the twelve bare month names and their directly suffixed locatives with §40. Of 966 occurrences, 751 have the printed calendar reading. The 215 other readings comprise 21 January cases and 194 октябрь cases. The latter include the October Revolution, streets and institutions. These counts apply to the 24 exact source forms. Other inflections remain in the broader audit. [All 966 locations and contexts](calendar-examples.tsv)
- **Dictionary leads.** The new table reconciles undotted е candidates with the main review. Of 771 source, target and letter-position combinations with a differing or unresolved dictionary reading, 339 have a matching proposal on at least one occurrence, six have a different finding on the same form, and 426 remain dictionary-only leads. Some are ordinary Tatar words such as `терлек` in sent_000451. The table gives a representative context, and the occurrence index supplies the other locations. [Dictionary coverage](undotted-yo-coverage.tsv) · [Comparison locations](comparison-occurrences.tsv.gz)
- **Coordinates.** Verification reread the released JSONL independently of the checkpoint. It checked the source and target slices of all 1,217,072 indexed occurrences, every gap for omitted letters, the exact positions of all staged abbreviation occurrences, and examples of the newly reported misses. These checks verify what text the flags refer to. The linguistic judgment still depends on the word and passage. [Verification](verification.json)

The 2,390 occurrences flagged under agreed rules remain in the review. Some need an additional decision on another letter in the same word. The full-release counts describe automated coverage. Only the documented passages and families received individual contextual reading.

## What remains open against the reference

| Draft sections | Coverage and remaining judgment |
|---|---|
| §§1–41 | Character alignment, literal examples, targeted lexical families, calendar comparisons and dictionary leads. Alignment accepts several readings of к, г, в, е and я. It cannot establish pronunciation or identify a person. Hamza can be absent from both source spelling and lexical evidence. |
| §§42–55 and §§68–74 | These concern compounds, word separation, digits, affixes and particles. The card preserves source boundaries and punctuation. Checking preservation cannot determine whether the original author used the draft's preferred composition. |
| §§56–67 | Inflectional comparisons, targeted boundary rules, loan and name examples. The analyzer covers part of the vocabulary. Applying some rules would change the printed Cyrillic suffix or depend on a name's history. Each proposed extension still needs review. |
| §§75–91 | Source casing, named examples, abbreviation discovery and bases. Referential identity, mixed-case units, reduced words and context-dependent initials leave room for omissions. |
| §§92–98 | Line-breaking rules apply to typeset lines. The release supplies sentence pairs without the original page layout. Word-internal printed hyphens can be located, but the intended typeset break cannot generally be recovered. |
