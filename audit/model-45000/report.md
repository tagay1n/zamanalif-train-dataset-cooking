# ByT5 error analysis and 45,000-pair expansion plan

19 December 2026

## Evidence and scope

Analyzed all 184 records in `test_errors.csv` supplied from the training run. Every ID, Cyrillic input and reference matches the current 38,841-pair release exactly. All predictions differ from their references. The CSV contains failed examples only, so the total test size, test-set CER, WER, exact-match accuracy, training configuration and improvement over the previous checkpoint remain unknown. The training/test split must be verified before interpreting the results as held-out performance.

| Artifact | SHA-256 |
| --- | --- |
| test_errors.csv | `943e2212248347070f42adae4f904ea9ff22c4c73dbb58a258139c67e15fa1eb` |
| data/training.jsonl | `2f80856c6a93f68924afb01982252998b6c262d8e0b42b039c9c3d24105e13f8` |

## 1. Error magnitude

Distances are raw Unicode-character Levenshtein distances and whitespace-delimited word Levenshtein distances, without text normalization.

| Measure | All failed rows | Failed rows with EOS |
| --- | ---: | ---: |
| Rows | 184 | 182 |
| Reference characters | 55,951 | 55,397 |
| Character edits | 1,395 | 366 |
| Pooled CER on these rows | 2.493% | 0.661% |
| Reference words | 6,937 | 6,870 |
| Word edits | 356 | 231 |
| Pooled WER on these rows | 5.132% | 3.362% |

The median failed row has one character edit. 103 rows have exactly one edit, 53 have two, and 15 have three. In total, 156/184 (84.8%) differ by at most two characters.

Two generations without EOS account for 1,029/1,395 (73.8%) of the character edits:

- `sent_006007` (39 source words): a timetable header with repeated direction labels. The model extends the alternating *baru yünäleşendä qaytu yünäleşendä* sequence. 293 reference characters become 842 predicted characters, yielding 549 edits.
- `sent_029614` (28 words): a list of regional names. The model repeats *Könçığış töbäk* and related phrases. 261 reference characters become 728 predicted characters, yielding 480 edits.

Other sequence-integrity failures include an extra repeated phrase in `sent_010999`, duplicated linguistic examples in `sent_000671`, and omission of *oyışmanıñ* in `sent_024801`. These suggest additional supervision on repeated constructions, plus a separate evaluation of generation length, EOS and repetition controls. Repetition controls must preserve repetitions legitimately present in the source.

## 2. Linguistic failure patterns

The table counts distinct failed rows with each signature, using character alignment (Python SequenceMatcher, autojunk disabled) and exact case-insensitive substitutions. The signatures overlap, miss complex multi-character edits and are descriptive of mismatches. Human judgment is needed to assign the underlying spelling rule.

| Signature | Failed rows | Representative reference → prediction |
| --- | ---: | --- |
| k/q | 45 | Aqcegetov → Akcegetov; çaxotka → çaxotqa |
| g/ğ | 32 | Ğäbdelfät → Gäbdelfät; Ladoga → Ladoğa |
| e/yo or e/o | 29 | Pyotr → Petr; Çernışovka → Çernışevka |
| Apostrophe insertion/deletion | 17 | saʼir → sair; Binaʼän → Binaän |
| v/w | 15 | Wasil → Vasil; Tayvan → Taywan |
| ya/ä | 15 | Poseleniä → Poseleniya; Kipriyan → Kipriän |
| i/ıy | 5 | qiämät → qıyämät |

### Proper names and language context

Names, surnames and place names recur throughout the error list. Errors go in both directions for k/q, g/ğ and v/w, showing that a blanket substitution would fail. Select names from Tatar and Russian contexts, historical and modern locations, and both short and inflected forms. Include Tatar suffixes on Russian names, with contrasts where a final sequence is part of the stem or a suffix. Examples include Kurgan → Qurğan, Qustanay → Kustanay, Kolıma → Qolıma, and Qursawinıñ → Kursavinıñ.

Russian loanword morphology is another concrete priority. In `sent_001560` the model renders stenografistka, särkatip-stenografistka and maşinistka with -qa, treating a Russian feminine derivational ending as a Tatar back-vowel suffix. The same pattern appears in short texts with çaxotka and texniçka. Include genuine dative contrasts and Tatarized vs Russian quotation readings of ия, ц and related letters.

### Implicit ё and lexical readings

The model often restores the default Latin reading of printed е in words whose approved form requires yo or o. Pyotr, Alyona, manyovrda, Levaşovo and Çernışovka illustrate this. It also introduces yo where the reference has e. Select inflected and uninflected examples on both sides, using the approved contextual readings rather than a universal rule.

### Apostrophes and Arabic/Persian vocabulary

Hamza and consonant softness need explicit contextual coverage. Examples include saʼir, söʼalenä, maʼil, Binaʼän, Marselʼ and Yefrosinʼya. Include cases where the sign is deliberately absent or produces a glide. The recurrent qiämät → qıyämät mismatch conflicts with the explicit dataset policy in the spelling guide (§39(a)).

### Copy and formatting

Examples include TP → TR in the reference but TP in the prediction, Roman numerals (XIII → XŞ), Greek notation and Latin case, underscores and numbered lists. The source can contain mixed-script lookalikes, deliberate typos and extraction artifacts. Review each against the original text and policy. For instance, Watannnıñ → Watannıñ is a model correction of a written typo and a fidelity mismatch. Avoid treating every difference as an incorrect linguistic reading.

## 3. Coverage and length

| Source words (whitespace-delimited) | Release pairs | Failed rows |
| --- | ---: | ---: |
| 1–3 | 1,821 | 2 |
| 4–6 | 2,561 | 7 |
| 7–10 | 2,546 | 4 |
| 11–15 | 2,047 | 3 |
| 16–20 | 1,048 | 2 |
| 21–30 | 1,286 | 8 |
| 31+ | 27,532 | 158 |
| Total | 38,841 | 184 |

The original ID range (through sent_030000) contributes 166 failures and 28,841 released pairs. The short extension contributes 18 failures and 10,000 released pairs. 158/184 (85.9%) failed rows contain 31+ words. The corresponding release share is 70.9%. This is descriptive evidence only. Test counts per length and release cohort are needed to measure conditional failure rates or the effect of the short extension.

Case-insensitive exact target token occurrence counts across the release (including the failed examples) show that some missed spellings are already well represented.

| Approved token | Occurrences | Predicted alternative | Occurrences |
| --- | ---: | --- | ---: |
| qiämät | 41 | qıyämät | 0 |
| Pyotr | 38 | Petr | 1 |
| Wasil | 20 | Vasil | 1 |
| Çernışovka | 8 | Çernışevka | 0 |
| saʼir | 8 | sair | 0 |
| Qubas | 5 | Kubas | 0 |
| Kolıma | 4 | Qolıma | 0 |
| Qursawinıñ | 3 | Kursavinıñ | 0 |
| Binaʼän | 3 | Binaän | 0 |
| texniçka | 3 | texniçqa | 0 |
| çaxotka | 2 | çaxotqa | 0 |
| manyovrda | 2 | manevrda | 0 |

Counts use Unicode word characters and U+02BC as token characters. These are release frequencies. Actual training exposures depend on the split and augmentation. Diverse contexts and contrasting spellings are preferable to repeatedly adding identical lexical items.

## 4. Proposed selection of 6,159 new reviewed pairs

The quotas are an initial engineering judgment based on the observed error patterns and existing coverage. Assign every selected pair to one primary quota while recording all secondary features.

| Primary selection goal | New pairs |
| --- | ---: |
| Proper names and place names with k/q, g/ğ, v/w ambiguity, including inflections and abbreviations | 1,700 |
| Loanwords, Russian/Tatar context, stem versus suffix distinctions and code-switching | 1,250 |
| Printed е with implicit ё, lexical vowel readings and contrasting glide forms | 1,000 |
| Apostrophes, hamza, soft signs and Arabic/Persian lexical exceptions | 750 |
| Repetition, enumerations, formatting, mixed scripts, digits and sequence integrity | 650 |
| Diverse ordinary Tatar, including underrepresented vocabulary and generalization controls | 809 |
| **Total** | **6,159** |

A proposed cross-cutting length distribution is 2,000 pairs of 1–6 words, 1,850 of 7–15, 1,500 of 16–30, and 809 of 31+ words. This also reduces the predominance of long texts in the release while preserving substantial long-context supervision. The 650 sequence-integrity pairs should include enough 21+ word lists, coordinated phrases and sentences with repeated labels to exercise exact copying. Use naturally occurring, readable passages; reject irrecoverable extraction layouts under the current policy.

Maintain source provenance during selection. Search for new family members and new contexts using the existing corpus index and selection code. Review ambiguity using the dataset card and existing occurrence decisions. Reject exact and near duplicate source/target pairs, including fragments of held-out texts. Maintain a reserve pool to replace rejected examples and target the final exported count, since exclusions and duplicates can reduce the accepted total.

## 5. Evaluation needed for the next release

1. Obtain the full held-out predictions, exact test IDs, train/validation membership (including augmented variants), checkpoint and generation parameters. Check overlap by source, normalized source, near duplicates and document when provenance allows. All 184 failed references are in the published training file, which is an unsplit source pool. This establishes reference identity, while actual training membership remains unknown.
2. Keep the existing evaluation set frozen. Do not select its exact rows or near duplicates as new training pairs. Evaluate previous and current checkpoints against the same split and decoding settings.
3. Compute overall micro CER, WER, exact-match rate, missing EOS and repetition/omission rates. Include per-length, per-cohort and linguistic-feature counts and rates with denominators. Report raw decoded and any explicitly normalized scores.
4. Adjudicate discrepancies that may reflect valid variants or questionable references. Preserve the release's spelling policy and occurrence-level approvals.
5. Freeze a separate held-out challenge set of unseen examples across the high-priority categories and compare performance before and after the expansion.
6. Verify the starting release using `.venv/bin/python tools/verify_training_export.py`. Use the production exporter and near-duplicate checks for the new release. Confirm exactly 45,000 unique exported pairs and retain an auditable selection and review ledger.

The present report supports selection priorities. Quantified model improvement and the effect of each quota require complete evaluation predictions.
