# Remaining discussion after the approved high-confidence changes

Group 98 is complete in `c205c46`. The last nine SQLite reviews produced the ten approved spelling changes in eight sentences. All 29,551 export records, the manifest and all 92 locations in the final spelling discussion were verified. The suite ran 558 tests with four skips. The card now lists the ten approved bases inferred from suffixed forms and the attested КМР → QMR. The backup is in `data/audit-backups/before-group-98-final-families/`. The final abbreviation entries were approved and applied to the dataset card in `154803c`. [Final abbreviation decisions](final-card-discussion.md)

## Earlier review record

The three word families below have 92 comparison locations in total. Ten proposed changes remain pending, each with a complete target and source offset in the [occurrence register](group-98-last-discussion.tsv).

| Family | Proposed reading | Evidence |
|---|---|---|
| фюрер | Change two instances of fyürerlarnıñ to fyurerlarnıñ. | §33(1) gives yu for Russian ю representing u after a soft consonant, with byuro and menyu as examples. The same sentence, sent_000300, lists three ranks with the same final component. The third already uses fyurerlarnıñ, and the two bare occurrences use fyurer. This treats the wartime wording as a Russian-mediated loan. |
| якут | Use yakutlardan for gemstones in җәүһәр-якутлардан and Yaqut for the geographer in Якут әл-Хәмәви. | The Academy lists the gemstone under RUBY as yakut. The catalogued name of the geographer is Yāqūt. The remaining ethnonyms and place names retain k. The radio title Якутлардан кыйммәтрәк already has k and does not require resolving the title’s intended meaning for this choice. [Academy reference](../../tests/antat_gold_reference_cases.py) · [Library of Congress](https://www.loc.gov/item/2021666167/) |
| монгол and Монголия | Align five references to the people or historical period with monğol-, and one Бурят-Монголиянең with Mongoliäneñ. | In a single passage әкә-монгол already ends in monğol, while the parallel су-монгол ends in mongol. Eighteen geographic occurrences already use the bare Mongoliä. Бурят-Монголия and Бурят-Монголияне also supply a geographic parallel in the same historical setting. This proposed convention has corpus support. The reference guide does not give the pair. |

## Dataset-card decisions

Ten abbreviation bases in the staged inventory have suffixed sample forms. I recommend documenting the ten bare bases and describing them as inferred from the endings. Examples include ДМСда → ДМС / DMS and КДАТУның → КДАТУ / QDATU. The proposed entries are ДМС → DMS, КДАТУ → QDATU, КДМУ → QDMU, МСЧ → MSÇ, СРН → SRN, ССП → SSP, ССҖБ → SSCB, ТРП → TRP, ХБДР → XBDR and ХГФ → XGF.

Two occurrences of КМР from the same source document give QMR for municipal officials. The two retained passages do not spell out the district. I recommend keeping the two training targets and leaving the expansion unassigned. If included in the card, QMR would describe the observed reading in these passages. [Inventory decisions, samples and offsets](group-98-inventory-disposition.tsv)
