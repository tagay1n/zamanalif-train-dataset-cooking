# Annotation Scope Decisions

This document records current project decisions about which records should and
should not be sent to human annotation. These rules are intentionally separate
from implementation details so they can be reconsidered later.

## Project Goal

The project is building a training dataset of pairs:

```text
Tatar Cyrillic sentence -> Zamanalif Latin sentence
```

The rule-based converter is a helper. Human annotation should focus on words
where the conversion choice is not deterministic enough for the current rules.

Generate or regenerate Label Studio task/import files only when the user
explicitly requests it.

## Project 1: Word Dictionary Review

Project 1 is for unique word-form review. Annotators review a normalized word
once, and the approved result is stored in `reviewed_words`.

Cyrillic `ц` defaults to `ts` and uses `s` in reviewed families, such as
`цирк → sirk`. Consecutive `цц` collapses to one `ts`. For a compound with
`ц` in a shortened part, show the dataset maintainer the expanded form and
proposed conversion. Get approval for each new compound even when another
compound with the same shortened part has already been reviewed. Other words
with `ц` follow the standard project routing.

Verified hamza families preserve `ʼ` deterministically in both origin
branches, including suffixes and individual hyphenated components. They have
no `HAMZA` DSL choice or focused project. Any remaining origin-dependent
letters follow ordinary routing; hamza alone does not require review.

### Excluded From Project 1

- **Not mostly Tatar sentences.** If Gemini marks a sentence as
  `"tatar": false`, ignore it.
- **Already reviewed words.** If a normalized word is already present in
  `reviewed_words`, do not export it again.
- **Contextual homonyms.** Effective homonyms are excluded from every dictionary
  project, including catchall.
- **Eligible `ие`.** New conversions deterministically write `ие` as `iye`,
  including `проект -> proyekt` and `тиеш -> tiyeş`; former candidates follow
  ordinary routing, normally `catchall`. Exact surname endings `-иев`,
  `-иева`, `-әев`, and `-әева` retain their established spellings, but not
  longer derived forms such as `Дмитриевка -> Dmitriyevka`. `E_GLIDE` remains
  readable only in existing stored reviews and is never generated for a new
  task or focused project.
- **Origin-independent words.** If native and Russian-loanword conversion
  branches produce the same Zamanalif result, skip the word because origin
  annotation cannot change the target text.
- **Deterministic words.** Words whose conversion is already clear should not
  be sent to Label Studio.
- **Punctuation-only or empty normalized tokens.** Ignore them.
- **Below minimum frequency.** If an export uses `--min-frequency`, skip words
  below that threshold.

Exporting alone never suppresses a word. It remains eligible until a successful
Label Studio import stores its completed review.

Native-labelled mixed front/back vowel forms enter **catchall** when their
origin branches differ or a branch is unavailable. Catchall shows the preferred
plain spelling even when the suggestion has convention choices. Gemini's label
remains a prediction; the approved spelling is human evidence. Identical
branches still convert automatically. Unreviewed dependent forms remain blocked
from training export.

Review at most 500 entries per batch, import completed reviews, then regenerate
the next batch. Imports propagate safe family decisions and backfill eligible
forms from older direct reviews. A human review of a task that has since
inherited a spelling overrides that derived approval; conflicting direct human
reviews still require resolution.

Annotators can mark any dictionary task as a contextual homonym. That decision
overrides an existing N/RL/U word resolution, ignores the task's origin and
conversion fields, and routes occurrences of the displayed word to the
contextual project on the next export. For any grouped dictionary task, only
the displayed representative is marked; hidden family members remain
dictionary review candidates.

### Dictionary Morphological Families

Every dictionary project is reduced with the pinned Apertium-tat morphological
analyzer. The linguistic family identity is exactly an unambiguous `(lemma,
part_of_speech)` pair. Predicted origin and project are not family boundaries:
an accepted `N` or `RL` representative supplies the authoritative origin for
safe compatible forms, including forms predicted `U`. A candidate remains
separate when its DSL policies are not represented by the source review, and
families with conflicting direct human origins are not merged. Ambiguous
analyses remain independent tasks, and contextual homonyms remain occurrence-level tasks.

Ordinary family propagation requires the review-sensitive spelling to occur in
the analyzer lemma and requires both surface forms to begin with that full
lemma literally. This excludes suffix-only ambiguity and stem alternations such
as `срок` -> `срогы`. A representative covers a sibling of any length when
divergence starts after the full lemma and the sibling-only suffix contains none
of `вгекуцюяүщъьё`. Conditional-letter suffixes can also transfer when both
origin branches retain stable shared-prefix spellings and produce identical
divergent tails for both representative and sibling, with compatible convention
policies. Cyrillic `ы` is deterministic everywhere and does not make a branch
unsafe. Other divergent branches remain separate tasks. Accepting
the unchanged canonical conversion approves each covered form with that
form's own canonical conversion. For example, `диалогларындагы` can approve
`диалогларында`, `диалог`, `диалогларда`, and `диалогларга` when the divergent
tail passes that equality check. Editing the
representative conversion can transfer a correction confined to the shared
Latin prefix, including each edited focused-project variant. A suffix-only edit
remains local. Historical reviews use the same safe-family rule. Derived
approvals retain their source and analyzer revision in
`reviewed_word_derivations`. Export treats an older derived approval that no
longer passes this rule as unreviewed; the next import for that project removes
the stale derived approval transactionally.

A plain catchall review of a word with convention choices is stored as a
single-spelling lexical override. The preferred option's policy mapping is
retained so the selected spelling and human shared-prefix edits can propagate.

## Contextual Homonym Review

The same split export automatically converts homonym occurrences whose native
and loanword branches are identical. It writes one task per remaining
origin-dependent occurrence to `contextual_homonym`. Each task highlights the
exact token in its sentence and requires an `N` or `RL` decision plus the
approved Zamanalif spelling.
Decisions are stored by `(sample_id, token_index)` in `contextual_reviews`;
they never approve the normalized word globally.

## Final Training Dataset Policy

The final training dataset should contain plain Zamanalif text, not DSL syntax.
DSL variants are an internal review/storage mechanism and must be resolved
before training export.

For dictionary words, human-reviewed spellings and stored policy variants take
precedence over automatic conversion, including deterministic mixed-harmony
forms. Automatic conversion applies only when no approved word review exists.

For native words classified as mixed front/back, lexical prefix and fragment
replacements must not change the Latin vowel sequence. For example,
`гарәпләренең -> ğaräpläreneñ`, `сәгать -> säğat`, and
`җәмгыяте -> cämğıyate`. Conditional-letter context rules still apply;
this is not character-for-character transliteration. Hyphen components are
checked independently. Verified hamza conventions are retained, including their
established vowel spellings; consonant-only and surname corrections remain.
Words outside the mixed-vowel class retain their existing lexical conventions.
Explicit convention choices remain available for human review.

This supersedes the earlier `җәмгыят…` rule retaining `yä` in automatic
suggestions. Previously approved spellings, including the nine reviews migrated
on 2026-11-18, remain authoritative. This policy change does not migrate reviews
or authorize generating Label Studio task/import files.

If an annotator rejects DSL alternatives with `-` and leaves one spelling, that
spelling is a lexical override for every global policy. It propagates only to
analyzer-confirmed safe family members, using the same shared-prefix and
conditional-suffix boundaries as ordinary family review.

Current preferred dataset policy excludes these PDF-reference policies:

- deliberate vowel-harmony restoration for words that are disharmonic in
  Cyrillic;
- special rewritten month-name spellings from the PDF.

These decisions may change, but they should be changed here first and then
reflected in code and tests.
