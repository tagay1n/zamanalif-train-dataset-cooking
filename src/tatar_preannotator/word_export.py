from __future__ import annotations

from collections import Counter
from contextlib import closing, nullcontext
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from functools import lru_cache
from html import escape
import json
from pathlib import Path
import re
import sqlite3
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING, Any, Iterable

from .family_spellings import family_member_zamanalif
from .possessive_e import reviewed_possessive_e
from .reviewed_yo import UNDOTTED_YO_READINGS
from .russian_endings import reviewed_russian_ending
from .loan_suffixes import REDUCED_LOAN_INFLECTIONS
from .review_variants import (
    AnnotationVariant,
    ReviewedVariant,
    annotation_display_variants,
    annotation_variants,
    load_stored_variants,
)
from tatar_preannotator.token_alignment import TokenAlignmentError, token_spans
from tatar_preannotator.iya import compact_stem_iya
from tatar_preannotator.labelstudio_instructions import render_project_instructions
from tatar_preannotator.morphology import (
    APERTIUM_TAT_REVISION,
    MorphologyAnalyzer,
    default_morphology_analyzer,
)
from tatar_preannotator.conversion import (
    APOSTROPHE_VARIANTS,
    ACTIVE_RULES,
    Choice,
    ConversionResult,
    DslError,
    Literal,
    YA_RULE,
    ZAMANALIF_APOSTROPHE,
    normalize_zamanalif_apostrophes,
    parse_dsl,
)
from zamanalif_selector.features import BACK_VOWELS, CONDITIONAL_LETTERS, FRONT_VOWELS

if TYPE_CHECKING:
    from .contextual_review import ContextualExportResult, OccurrenceKey

LABELSTUDIO_SPLIT_BATCH_SIZE = 500
CONTEXT_EXCERPT_LIMIT = 3
CONTEXT_EXCERPT_TOKEN_RADIUS = 12
TASK_SCHEMA_VERSION = 1
LEGACY_FOCUSED_DICTIONARY_TASK_SCHEMA_VERSION = 2
FOCUSED_DICTIONARY_TASK_SCHEMA_VERSION = 3
CATCHALL_TASK_SCHEMA_VERSION = 3
SINGLE_SUGGESTION_PROJECT_KEYS = frozenset({"catchall"})
PLAIN_E_LOAN_STEMS = ("проект", "проекц", "траект")
# These reviewed stems represent the separating soft sign by the glide alone.
GLIDE_ONLY_LOANWORD_STEMS = tuple(
    (stem, stem.index("ь"))
    for stem in (
        "барьер", "баттонья", "бодья", "бьеф",
        "весьегонск", "вильянди",
        "дарьял", "дьюла", "дьяк", "закавказье",
        "заречье", "здоровье", "женевьев", "зиновьев",
        "интерьер", "карьер", "компьютер", "комьютер", "курьер", "листья",
        "компьен", "копьеваха", "курьез", "мадьяр", "медедьешхедь", "мсье", "мьянма",
        "нечерноземья", "нтервью",
        "ньюс", "обьект", "особенностью", "подьяч", "поместье", "поморья",
        "поспешностью", "премьер", "приморье", "пьес", "рантье",
        "скамья", "семье", "семья", "статьё", "статья", "субьект", "судья", "счастье", "тьютор",
        "стьяннарны", "устье", "хрестьянны",
    )
)
# Reviewed spellings for these local personal names.
PERSONAL_NAMES_WITHOUT_FRONT_SOFTNESS_MARK = {
    "ильская": "ilskaya",
    "ильскаяга": "ilskayağa",
    "шамильский": "şamilskiy",
    "шамильскийның": "şamilskiynıñ",
    "даниэль": "daniel",
    "нинель": "ninel",
}
# Accepted when reading a previously exported backup, but deliberately absent
# from active routing and generated project-key lists.
LEGACY_E_GLIDE_PROJECT_KEY = "e_glide"
LEGACY_STEM_PROJECT_PREFIXES = {
    "ijtimagiy_stem": "иҗтимагый",
    "mostaqil": "мөстәкыйль",
}
DICTIONARY_DATA_FIELDS = frozenset(
    {"cyrl_word", "auto_zamanalif", "gemini_origin", "hints_html"}
)
FOCUSED_DICTIONARY_DATA_FIELDS = frozenset(
    {"cyrl_word", "zamanalif_variants", "gemini_origin", "hints_html"}
)
DICTIONARY_META_FIELDS = frozenset(
    {
        "schema_version",
        "project_key",
        "suggested_zamanalif_dsl",
        "variant_policies",
    }
)
CATCHALL_META_FIELDS = frozenset({"schema_version", "project_key"})
CONTEXTUAL_DATA_FIELDS = frozenset(
    {
        "cyrl_word",
        "sentence",
        "context_html",
        "gemini_origin",
        "auto_zamanalif",
        "native_zamanalif",
        "loanword_zamanalif",
        "hints_html",
    }
)
CONTEXTUAL_META_FIELDS = frozenset(
    {"schema_version", "project_key", "sample_id", "token_index"}
)
MANAGED_BATCH_RE = re.compile(
    r"^project_[a-z0-9_]+(?:_batch_\d{3}_of_\d{3})?\.json$"
)
MANAGED_INSTRUCTIONS_RE = re.compile(r"^project_[a-z0-9_]+_instructions\.html$")
CYRILLIC_RE = re.compile(r"[А-Яа-яЁёӘәӨөҮүҖҗҢңҺһ]")
REVIEWED_C_AS_S = re.compile(
    r"(?:авто|гидроэлектро|электро|гидро|гомумпод|под|радио|санэпидем|техник)?станц"
    r"|франц(?=ия|ии|уз)|ц(?=ифр(?!ов)|ирк(?!ул)|инк)"
    r"|принц(?=ип|иб)|конц(?=ерт|ерн|едент|есси|ент)|дистанц"
    r"|энц(?=икло(?:пе|депик))|ц(?=икл|итат|истерн|енз[оу]|околь|иффрлы)"
    r"|ц(?=ех|емент|ентнер|ивили(?:з|аз))"
    r"|(?:ммч)?редакц|продукц|(?:архи)?реакц|инструкц|секц|(?:ре|де)?конструкц"
    r"|(?:промо)?акц|аукц|санкц|коллекц|(?:күп|моно|поли|кул)?функц|(?:авто)?инспекц|(?:радио)?лекц|(?:һәм)?фракц"
    r"|(?:(?:де)?дез)?инфекц|дезинсекц|коррекц|дирекц|проекц|селекц|индукц|вакц|(?:фото)?репродукц"
    r"|юрисдикц|редукц|транзакц|абстракц|аттракц|дикц|резекц|экстракц|рефлекц|фикц|рефакц|протекц|дедукц"
    r"|фукц|дукц"
    r"|(?:видео|парт|матбугат)?конференц|ференц(?=иясенең)|квитанц|компетенц|потенц|(?:ин|пи)теллигенц"
    r"|субвенц|тенденц|конкуренц|провинц|конвенц"
    r"|(?:лингво)?конц(?=еп(?P<concept_second>ц)?)"
    r"|диф+еренц|(?:рейхс)?канц(?=ел|ер|лер)|конф[ие]денц|корреспонденц|инц(?=идент)"
    r"|инстанц|субстанц|интервенц|преференц|экзистенц|резиденц|юриспруденц"
    r"|(?:корр|коор)упц|транскрипц|рецепц"
    r"|коммерц|(?:дис)?пропорц|инерц|порц|эспарц|парц(?=елл)|коэрц|торц(?=а)|карц(?=ер)"
    r"|(?:само)?дисц(?=ипли(?:н|$))"
    r"|немец|абзац"
    r"|швейц(?=ар)|швец(?=ария)|акгвардейц$"
    r"|принц(?=$|ы$|ны$|есс)|сланец|червонец|ранец$|дворец(?=ы)"
    r"|(?:броне|мино|ави[ао])носец|эсминец"
    r"|конц(?=лагерь)|кальц(?=ий)|энц(?=ефалит)|(?:мега)?герц(?=$|лар|ның)|герц(?=ог)"
    r"|плац(?=дарм)|полиц(?=мейстер)|[бл]оц(?=ман)"
    r"|ц(?=унами|енник|еналар|ельгә)|канц(?=товар)"
    r"|ц(?=еф(?:тазидим|атаксим|азолин)|ипрофлоксацин|ианид|итоплазм)"
    r"|бромбензилц(?=ианид)|пинц(?=ет)|дивергенц|(?:иммуно|гемо)сорбц|эссенц(?=иаль)|марганец"
    r"|ц(?=еркалар)|червец"
    r"|комсо[мк]олец|(?:кызыл)?армеец|(?:ак)?гвардеец|полководец|купец|парти(?:ян)?ец"
    r"|писец|башкириц(?=лар)|экспанц(?=ия)|прец(?=лары$)"
    r"|инородец|индеец|народоволец|ариец|разночинец|доброволец"
    r"|молотобоец|половец|(?:рабоче)?делец|крылец"
    r"|туземец|перерожденец|республиканец|черногорец|бельгиец|голландец"
    r"|ц(?=аризм|ентр(?!альн|ализованн)|илиндр|иркул|ит(?:рус|олог)|енз|елл(?:юлоз|офан)|инга)"
    r"|люминесц|муковисц|мизансц|эксц(?=ен|есс)|трансц(?=ендент)|расц(?=енк)"
    r"|абсц(?=исс)|осц(?=илл)|инсц(?=ениров)|сц(?=еп)"
    r"|(?:нефте)?консорц(?=иум)|писц(?=ов)"
    r"|таткультресурсц(?=ентр$)"
)
INTERNAL_DOUBLE_QUOTES = frozenset('"“”„‟«»〝〞〟＂')
TATAR_SUFFIXES_AFTER_QUOTE = frozenset(
    {
        "гы",
        "ге",
        "кы",
        "ке",
        "да",
        "дә",
        "та",
        "тә",
        "дагы",
        "дәге",
        "тагы",
        "тәге",
        "дан",
        "дән",
        "тан",
        "тән",
        "га",
        "гә",
        "ка",
        "кә",
        "ны",
        "не",
        "ның",
        "нең",
        "н",
        "на",
        "нә",
        "нда",
        "ндә",
        "ннан",
        "ннән",
        "ы",
        "е",
        "сы",
        "се",
        "ында",
        "ендә",
        "ыннан",
        "еннән",
        "лар",
        "ләр",
        "лары",
        "ләре",
        "ларның",
        "ләрнең",
        "ларында",
        "ләрендә",
        "лыкка",
        "леккә",
        "лыкны",
        "лекне",
        "лыкның",
        "лекнең",
    }
)
RL_REVIEW_LETTERS = frozenset("ёьъщ")
TATAR_SPECIFIC_PART_LETTERS = frozenset("әөүҗңһ")

# Borrowed components retain their stem consonants with Tatar endings (§§19, 30, 84).
BORROWED_COMPOUND_STEMS = (
    "актив", "бактери", "большев", "демагог", "демократ", "держав", "дискусси", "капитализм",
    "иллюстр", "коммуникаци", "коммунист", "конференц", "коррекц", "кпсс",
    "күпфункци", "марксизм", "меньшев",
    "словаки", "телевидени", "телекоммуникаци", "терапевт", "фабрик",
    "фестивал", "шовинизм", "шовинист", "штурмовик",
)
# These reviewed Tatar forms also occur inside otherwise loan-labeled compounds.
TATAR_COMPOUND_FORMS = frozenset({"гыйльми", "караш", "уку", "урынга", "чыгу", "чыгыш", "югары"})

FAMILY_DIVERGENCE_RISK_LETTERS = (
    frozenset(CONDITIONAL_LETTERS) | RL_REVIEW_LETTERS
)
ALLOWED_ZAMANALIF = frozenset(
    "abcdefghijklmnopqrstuvwxyz"
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "0123456789"
    "äÄöÖüÜñÑıİğĞşŞçÇ"
    f"-/—{ZAMANALIF_APOSTROPHE}()"
)
@dataclass
class WordStats:
    normalized: str
    display: str
    label_counts: Counter[str] = field(default_factory=Counter)
    frequency: int = 0
    conditional_letters: set[str] = field(default_factory=set)
    context_excerpts: list[str] = field(default_factory=list)
    context_sentences: set[str] = field(default_factory=set)

    @property
    def label(self) -> str:
        if self.label_counts["U"]:
            return "U"
        if self.label_counts["RL"]:
            return "RL"
        return "N"


@dataclass(frozen=True)
class ExportResult:
    tasks: list[dict[str, Any]]
    report: dict[str, Any]
    exported_words: list[str]
    frequencies: tuple[int, ...] = ()


@dataclass(frozen=True)
class SplitExportResult:
    projects: dict[str, ExportResult]
    report: dict[str, Any]
    exported_words: list[str]
    contextual_occurrences: tuple[OccurrenceKey, ...] = ()


@dataclass(frozen=True)
class ReviewedWord:
    normalized_word: str
    zamanalif_dsl: str
    origin: str
    variants: tuple[ReviewedVariant, ...] = ()


@dataclass(frozen=True)
class CatchallWord:
    normalized_word: str
    origin: str
    frequency: int


@dataclass(frozen=True)
class _ExportUnit:
    task: dict[str, Any]
    normalized_word: str
    project_key: str
    frequency: int
    family_members: tuple[str, ...]


@dataclass(frozen=True)
class ConversionBranches:
    """Canonical native and loanword outputs for one normalized word."""

    native_dsl: str
    loanword_dsl: str

    @property
    def state(self) -> str:
        if self.native_dsl and self.loanword_dsl and self.native_dsl == self.loanword_dsl:
            return "origin_independent"
        if not self.native_dsl or not self.loanword_dsl:
            return "unconvertible"
        return "origin_dependent"

    def suggestion(self, label: str) -> str:
        if label == "N":
            return self.native_dsl
        if label == "RL":
            return self.loanword_dsl
        if self.state == "origin_independent":
            return self.native_dsl
        return ""


class AnnotationExportError(ValueError):
    """Raised when generated Label Studio tasks are internally inconsistent."""


def normalize_word(token: str) -> str:
    """Normalize a token for word-form deduplication."""
    matches = list(CYRILLIC_RE.finditer(token or ""))
    if not matches:
        return ""
    surface = token[matches[0].start() : matches[-1].end()]
    cleaned: list[str] = []
    for index, char in enumerate(surface):
        if (
            char in INTERNAL_DOUBLE_QUOTES
            and index > 0
            and index + 1 < len(surface)
            and CYRILLIC_RE.fullmatch(surface[index - 1])
            and CYRILLIC_RE.fullmatch(surface[index + 1])
            and surface[index + 1 :].casefold() in TATAR_SUFFIXES_AFTER_QUOTE
        ):
            continue
        cleaned.append(char)
    normalized = "".join(cleaned)
    if any(
        char in INTERNAL_DOUBLE_QUOTES
        and index > 0
        and index + 1 < len(normalized)
        and CYRILLIC_RE.fullmatch(normalized[index - 1])
        and CYRILLIC_RE.fullmatch(normalized[index + 1])
        for index, char in enumerate(normalized)
    ):
        return ""
    return normalized.casefold()


def contains_conditional_letter(word: str) -> bool:
    """Return true when a normalized word contains a conditional Cyrillic letter."""
    return any(char in CONDITIONAL_LETTERS for char in word)


def contains_rl_review_letter(word: str) -> bool:
    """Return true when a loanword has a non-deterministic review letter."""
    return any(char in CONDITIONAL_LETTERS or char in RL_REVIEW_LETTERS for char in word)


def annotation_suggestion(word: str, label: str) -> str:
    """Return the editable export suggestion."""
    branches = conversion_branches(word)
    if label != "U":
        return branches.suggestion(label)
    return branches.loanword_dsl or branches.native_dsl


def is_safe_family_member(
    representative: str,
    candidate: str,
    lemma: str,
) -> bool:
    """Return whether a review can safely cover another morphological form.

    Family propagation is useful only when the review-sensitive spelling is in
    the analyzer-confirmed, literally shared lemma.  The candidate may add or
    replace suffix material, but its part after the shared prefix must be fully
    deterministic.  Checking the literal lemma prefix also excludes surface
    stem alternations such as ``срок`` -> ``срогы``.
    """
    if candidate == representative:
        return False
    if (
        not lemma
        or not any(char in FAMILY_DIVERGENCE_RISK_LETTERS for char in lemma)
        or not representative.startswith(lemma)
        or not candidate.startswith(lemma)
    ):
        return False

    common_length = 0
    for source_char, candidate_char in zip(representative, candidate, strict=False):
        if source_char != candidate_char:
            break
        common_length += 1
    if common_length < len(lemma):
        return False

    divergent_suffix = candidate[common_length:]
    return all(
        CYRILLIC_RE.fullmatch(char)
        and char not in FAMILY_DIVERGENCE_RISK_LETTERS
        for char in divergent_suffix
    )


def is_compatible_family_member(
    representative: str,
    candidate: str,
    lemma: str,
    origin: str,
) -> bool:
    """Return whether family structure and conversion policies can propagate."""
    if origin not in {"N", "RL"} or not (
        is_safe_family_member(representative, candidate, lemma)
        or _has_deterministic_family_tails(representative, candidate, lemma)
    ):
        return False
    source_dsl = conversion_branches(representative).suggestion(origin)
    candidate_dsl = conversion_branches(candidate).suggestion(origin)
    if not source_dsl or not candidate_dsl:
        return False
    source_policies = {
        policy
        for variant in annotation_variants(source_dsl)
        for policy in variant.policies
    }
    return all(
        policy in source_policies
        for variant in annotation_variants(candidate_dsl)
        for policy in variant.policies
    )


def _has_deterministic_family_tails(source: str, candidate: str, lemma: str) -> bool:
    """Allow conditional suffix letters only with stable, equal N/RL tails."""
    if (source == candidate or not lemma
            or not any(c in FAMILY_DIVERGENCE_RISK_LETTERS for c in lemma)
            or not source.startswith(lemma) or not candidate.startswith(lemma)):
        return False
    length = 0
    for left, right in zip(source, candidate):
        if left != right:
            break
        length += 1
    if not all(CYRILLIC_RE.fullmatch(c) for c in source[length:] + candidate[length:]):
        return False
    prefix = conversion_branches(candidate[:length])
    if not prefix.native_dsl or not prefix.loanword_dsl:
        return False
    for word in (source, candidate):
        branches = conversion_branches(word)
        if (not branches.native_dsl.startswith(prefix.native_dsl)
                or not branches.loanword_dsl.startswith(prefix.loanword_dsl)):
            return False
        native_tail = branches.native_dsl[len(prefix.native_dsl):]
        loan_tail = branches.loanword_dsl[len(prefix.loanword_dsl):]
        if native_tail != loan_tail:
            return False
        try:
            if native_tail:
                parse_dsl(native_tail)
        except DslError:
            return False
    return True


def requires_dictionary_review(word: str, label: str) -> bool:
    """Return whether a word needs Project 1 approval before dataset export."""
    del label
    return conversion_branches(word).state != "origin_independent"


def vowel_harmony_class(word: str) -> str:
    """Classify simple front/back vowel harmony for one word."""
    has_front = any(char in FRONT_VOWELS for char in word)
    has_back = any(char in BACK_VOWELS for char in word)
    if has_front and has_back:
        return "mixed_front_back"
    if has_front:
        return "front_only"
    if has_back:
        return "back_only"
    return "no_vowels"


def export_labelstudio_tasks_from_db(
    db_path: str | Path,
    *,
    max_items: int | None = None,
    include_rl: bool = True,
    include_unknown: bool = True,
    min_frequency: int = 1,
    sort_by: str = "frequency_desc",
    reviewed_words: set[str] | None = None,
    word_resolutions: dict[str, str] | None = None,
) -> ExportResult:
    """Build Label Studio word-review tasks from annotated SQLite rows."""
    if reviewed_words is None:
        reviewed_words = set(load_reviewed_words(db_path))
    if word_resolutions is None:
        from .conflict_resolver import load_word_resolutions

        word_resolutions = {
            word: resolution.decision
            for word, resolution in load_word_resolutions(db_path).items()
        }
    return _export_from_records(
        _sqlite_records(db_path),
        max_items=max_items,
        include_rl=include_rl,
        include_unknown=include_unknown,
        min_frequency=min_frequency,
        sort_by=sort_by,
        reviewed_words=reviewed_words,
        word_resolutions=word_resolutions,
    )


def export_labelstudio_project_tasks_from_db(
    db_path: str | Path,
    *,
    max_items: int | None = None,
    include_rl: bool = True,
    include_unknown: bool = True,
    min_frequency: int = 1,
    sort_by: str = "frequency_desc",
    reviewed_words: set[str] | None = None,
    word_resolutions: dict[str, str] | None = None,
    morphology_analyzer: MorphologyAnalyzer | None = None,
) -> SplitExportResult:
    """Build focused Label Studio word-review project tasks from SQLite rows."""
    analyzer = morphology_analyzer or default_morphology_analyzer()
    if reviewed_words is None:
        reviewed_words = set(load_reviewed_words(db_path))
        reviewed_words.difference_update(
            _unsafe_inherited_review_words(db_path)
        )
    base = export_labelstudio_tasks_from_db(
        db_path,
        max_items=None,
        include_rl=include_rl,
        include_unknown=include_unknown,
        min_frequency=min_frequency,
        sort_by=sort_by,
        reviewed_words=reviewed_words,
        word_resolutions=word_resolutions,
    )
    return split_export_result(
        base,
        morphology_analyzer=analyzer,
        max_items=max_items,
        sort_by=sort_by,
    )


def split_export_result(
    result: ExportResult,
    *,
    morphology_analyzer: MorphologyAnalyzer,
    max_items: int | None,
    sort_by: str,
) -> SplitExportResult:
    """Split one export result into focused project buckets."""
    units = _export_units(result, morphology_analyzer)
    if sort_by == "frequency_desc":
        units.sort(key=lambda item: (-item.frequency, item.normalized_word))
    elif sort_by == "word":
        units.sort(key=lambda item: item.normalized_word)
    else:
        raise ValueError("--sort-by must be one of: frequency_desc, word")
    if max_items is not None:
        units = units[:max_items]

    grouped_tasks: dict[str, list[dict[str, Any]]] = {}
    grouped_words: dict[str, list[str]] = {}
    grouped_frequencies: dict[str, list[int]] = {}
    grouped_covered_words: dict[str, set[str]] = {}
    for unit in units:
        grouped_tasks.setdefault(unit.project_key, []).append(
            _task_with_project_meta(unit.task, unit.project_key)
        )
        grouped_words.setdefault(unit.project_key, []).append(unit.normalized_word)
        grouped_frequencies.setdefault(unit.project_key, []).append(unit.frequency)
        grouped_covered_words.setdefault(unit.project_key, set()).update(
            unit.family_members
        )

    projects: dict[str, ExportResult] = {}
    for project_key in _ordered_project_keys(grouped_tasks):
        tasks = grouped_tasks[project_key]
        words = grouped_words[project_key]
        projects[project_key] = ExportResult(
            tasks=tasks,
            report=_project_report(
                project_key,
                tasks,
                words,
                covered_word_count=len(grouped_covered_words[project_key]),
            ),
            exported_words=words,
            frequencies=tuple(grouped_frequencies[project_key]),
        )

    exported_words = [unit.normalized_word for unit in units]
    covered_words = len(
        {
            word
            for unit in units
            for word in unit.family_members
        }
    )
    return SplitExportResult(
        projects=projects,
        report=_split_report(
            result,
            projects,
            covered_word_count=covered_words,
            analyzer_revision=morphology_analyzer.revision,
        ),
        exported_words=exported_words,
    )


def attach_contextual_project(
    result: SplitExportResult,
    contextual: ContextualExportResult,
) -> SplitExportResult:
    """Attach the sentence-context project to a dictionary split export."""
    from .contextual_review import PROJECT_KEY

    if PROJECT_KEY in result.projects:
        raise AnnotationExportError(f"duplicate project key: {PROJECT_KEY}")
    projects = dict(result.projects)
    if contextual.tasks:
        projects[PROJECT_KEY] = ExportResult(
            tasks=contextual.tasks,
            report=contextual.report,
            exported_words=[
                f"{item.sample_id}:{item.token_index}"
                for item in contextual.occurrences
            ],
        )
    report = dict(result.report)
    report["contextual_occurrence_count"] = len(contextual.tasks)
    report["project_count"] = len(projects)
    return SplitExportResult(
        projects=projects,
        report=report,
        exported_words=result.exported_words,
        contextual_occurrences=tuple(contextual.occurrences),
    )


def classify_project(word: str, label: str) -> dict[str, Any]:
    """Return the focused Label Studio project metadata for one normalized word."""
    if label == "U":
        return {"key": "catchall", "title": "Catchall word review", "dsl_rules": []}
    result = conversion_result_for_annotation(word, label)
    rules = list(dict.fromkeys(result.rule_ids)) if result is not None else []
    if label == "N" and vowel_harmony_class(word) == "mixed_front_back":
        return {"key": "catchall", "title": "Catchall word review", "dsl_rules": rules}
    if len(rules) > 1:
        key = "complex_multi_rule"
        title = "Complex multi-rule words"
    elif len(rules) == 1:
        key = _project_key_for_rule(rules[0])
        title = project_title_for_key(key)
    else:
        key = "catchall"
        title = "Catchall word review"
    return {"key": key, "title": title, "dsl_rules": rules}


def word_belongs_to_project(word: str, origin: str, project_key: str) -> bool:
    """Return whether a word belongs to a current dictionary project."""
    classification = classify_project(word, origin)
    if classification["key"] == project_key:
        return True
    # Keep previously created focused backups importable after catchall routing.
    if origin == "N" and vowel_harmony_class(word) == "mixed_front_back":
        result = conversion_result_for_annotation(word, origin)
        rules = list(dict.fromkeys(result.rule_ids)) if result is not None else []
        previous = ("complex_multi_rule" if len(rules) > 1 else
                    _project_key_for_rule(rules[0]) if rules else "catchall")
        if project_key == previous:
            return True
    if project_key == LEGACY_E_GLIDE_PROJECT_KEY:
        # Old focused backups must remain importable even though a fresh export
        # now routes the same words through catchall.
        return (
            origin in {"N", "RL"}
            and not word.casefold().endswith(("иев", "иева", "әев", "әева"))
            and (
                word.casefold().startswith("проект")
                or "ие" in word.casefold()
            )
        )
    if project_key in LEGACY_STEM_PROJECT_PREFIXES:
        allowed_origins = {"N"} if project_key == "mostaqil" else {"N", "RL"}
        return origin in allowed_origins and word.casefold().startswith(
            LEGACY_STEM_PROJECT_PREFIXES[project_key],
        )
    return False


def _export_from_records(
    records: Iterable[dict[str, Any]],
    *,
    max_items: int | None,
    include_rl: bool,
    include_unknown: bool,
    min_frequency: int,
    sort_by: str,
    reviewed_words: set[str],
    word_resolutions: dict[str, str],
    include_origin_independent: frozenset[str] = frozenset(),
) -> ExportResult:
    stats: dict[str, WordStats] = {}
    total_sentences = 0
    total_tokens = 0
    homonym_words: set[str] = set()
    word_occurrences: Counter[str] = Counter()
    for record in records:
        total_sentences += 1
        if record.get("tatar") is not True:
            continue
        tokens = record.get("tokens")
        if not isinstance(tokens, list):
            continue
        sentence = record.get("text")
        context_spans = (
            _context_token_spans(sentence, tokens)
            if isinstance(sentence, str) and sentence
            else None
        )
        for token_index, token in enumerate(tokens):
            if not isinstance(token, dict):
                continue
            text = token.get("text")
            if not isinstance(text, str):
                continue
            label = token.get("label", "U")
            if label not in {"N", "RL", "U"}:
                label = "U"
            total_tokens += 1
            normalized = normalize_word(text)
            if not normalized:
                continue
            word_occurrences[normalized] += 1
            resolution = word_resolutions.get(normalized)
            if token.get("homonym") is True and resolution not in {"N", "RL", "U"}:
                homonym_words.add(normalized)

            entry = stats.get(normalized)
            if entry is None:
                entry = WordStats(normalized=normalized, display=_display_word(text, normalized))
                stats[normalized] = entry
            if (
                len(entry.context_excerpts) < CONTEXT_EXCERPT_LIMIT
                and isinstance(sentence, str)
                and context_spans is not None
                and sentence not in entry.context_sentences
            ):
                entry.context_sentences.add(sentence)
                entry.context_excerpts.append(
                    _context_excerpt(sentence, context_spans, token_index)
                )
            entry.frequency += 1
            effective_label = resolution if resolution in {"N", "RL", "U"} else label
            entry.label_counts[effective_label] += 1
            entry.conditional_letters.update(
                char for char in normalized if char in CONDITIONAL_LETTERS
            )

    decision_counts: Counter[str] = Counter()
    candidates: list[WordStats] = []
    mixed_harmony_n_skipped = 0
    reviewed_words_skipped = 0
    for entry in stats.values():
        branches = conversion_branches(entry.normalized)
        decision_counts[branches.state] += 1
        resolution = word_resolutions.get(entry.normalized)
        if resolution == "contextual_homonym":
            continue
        if entry.normalized in homonym_words:
            continue
        if entry.normalized in reviewed_words:
            reviewed_words_skipped += 1
            continue
        if entry.label == "RL" and not include_rl:
            continue
        if entry.label == "U" and not include_unknown:
            continue
        if (
            branches.state == "origin_independent"
            and entry.normalized not in include_origin_independent
        ):
            continue
        if entry.frequency < min_frequency:
            continue
        candidates.append(entry)
    if sort_by == "frequency_desc":
        candidates.sort(key=lambda item: (-item.frequency, item.normalized))
    elif sort_by == "word":
        candidates.sort(key=lambda item: item.normalized)
    else:
        raise ValueError("--sort-by must be one of: frequency_desc, word")
    if max_items is not None:
        candidates = candidates[:max_items]

    tasks = [
        {
            "data": {
                "cyrl_word": entry.display,
                "auto_zamanalif": annotation_suggestion(
                    entry.normalized, entry.label
                ),
                "gemini_origin": entry.label,
                "hints_html": decision_html(entry),
            }
        }
        for entry in candidates
    ]
    return ExportResult(
        tasks=tasks,
        report=_report(
            total_sentences=total_sentences,
            total_tokens=total_tokens,
            unique_word_forms=len(stats),
            exported=candidates,
            mixed_harmony_n_skipped=mixed_harmony_n_skipped,
            reviewed_words_skipped=reviewed_words_skipped,
            homonym_occurrences_skipped=sum(
                word_occurrences[word] for word in homonym_words
            ),
            homonym_words_skipped=len(homonym_words),
            decision_counts=decision_counts,
        ),
        exported_words=[entry.normalized for entry in candidates],
        frequencies=tuple(entry.frequency for entry in candidates),
    )


def _export_units(
    result: ExportResult,
    morphology_analyzer: MorphologyAnalyzer,
) -> list[_ExportUnit]:
    if len(result.frequencies) != len(result.tasks):
        raise AnnotationExportError("word frequencies do not match exported tasks")

    ordinary: list[_ExportUnit] = []
    family_candidates: list[tuple[dict[str, Any], str, int, str, str]] = []
    for task, normalized, frequency in zip(
        result.tasks,
        result.exported_words,
        result.frequencies,
        strict=True,
    ):
        label = task["data"]["gemini_origin"]
        project_key = classify_project(normalized, label)["key"]
        family_candidates.append(
            (task, normalized, frequency, label, project_key)
        )

    identities = morphology_analyzer.analyze(item[1] for item in family_candidates)
    grouped: dict[
        tuple[Any, ...],
        list[tuple[dict[str, Any], str, int, str, str]],
    ] = {}
    for item in family_candidates:
        _, normalized, _, label, project_key = item
        identity = identities.get(normalized)
        key = (
            (
                "family",
                identity.lemma,
                identity.part_of_speech,
            )
            if identity is not None
            else ("singleton", normalized, project_key)
        )
        grouped.setdefault(key, []).append(item)

    for items in grouped.values():
        identity = identities.get(items[0][1])
        if identity is None:
            representatives = items
        else:
            representatives = []
            for item in sorted(
                items,
                key=lambda value: (
                    value[3] == "U",
                    -len(value[1]),
                    -value[2],
                    value[1],
                ),
            ):
                if any(
                    is_compatible_family_member(
                        representative[1],
                        item[1],
                        identity.lemma,
                        representative[3],
                    )
                    for representative in representatives
                ):
                    continue
                representatives.append(item)
        for task, normalized, _, _, project_key in representatives:
            covered = [
                item
                for item in items
                if item[1] == normalized
                or (
                    identity is not None
                    and is_compatible_family_member(
                        normalized,
                        item[1],
                        identity.lemma,
                        task["data"]["gemini_origin"],
                    )
                )
            ]
            members = tuple(
                item[1]
                for item in sorted(
                    covered,
                    key=lambda item: (
                        item[1] != normalized,
                        -len(item[1]),
                        item[1],
                    ),
                )
            )
            ordinary.append(
                _ExportUnit(
                    task=task,
                    normalized_word=normalized,
                    project_key=project_key,
                    frequency=sum(item[2] for item in covered),
                    family_members=members,
                )
            )
    return ordinary


def _task_with_project_meta(
    task: dict[str, Any],
    project_key: str,
) -> dict[str, Any]:
    data = dict(task["data"])
    if project_key in SINGLE_SUGGESTION_PROJECT_KEYS:
        if project_key == "catchall":
            variants = annotation_variants(data["auto_zamanalif"])
            data["auto_zamanalif"] = variants[0].zamanalif if variants else ""
        meta = {
            "schema_version": CATCHALL_TASK_SCHEMA_VERSION,
            "project_key": project_key,
        }
    else:
        suggestion_dsl = data["auto_zamanalif"]
        variants = annotation_variants(suggestion_dsl)
        del data["auto_zamanalif"]
        data["zamanalif_variants"] = "\n".join(
            variant.zamanalif for variant in variants
        )
        meta = {
            "schema_version": FOCUSED_DICTIONARY_TASK_SCHEMA_VERSION,
            "project_key": project_key,
            "suggested_zamanalif_dsl": suggestion_dsl,
            "variant_policies": [
                [dict(policy) for policy in variant.policies]
                for variant in variants
            ],
        }
    return {
        "data": data,
        "meta": meta,
    }


def _sqlite_records(db_path: str | Path) -> Iterable[dict[str, Any]]:
    with closing(sqlite3.connect(db_path)) as conn:
        yield from _sqlite_records_from_connection(conn)


def _sqlite_records_from_connection(
    conn: sqlite3.Connection,
) -> Iterable[dict[str, Any]]:
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        """
        select s.id, s.text, p.tatar, p.tokens_json
        from preannotation_state p
        join samples s on s.id = p.sample_id
        where p.status = 'annotated'
          and p.tokens_json is not null
        order by s.id
        """
    )
    for row in rows:
        try:
            tokens = json.loads(row["tokens_json"])
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid tokens_json for {row['id']}: {exc}") from exc
        yield {
            "id": row["id"],
            "text": row["text"],
            "tatar": bool(row["tatar"]),
            "tokens": tokens,
        }


def eligible_catchall_words(
    conn: sqlite3.Connection,
) -> dict[str, CatchallWord]:
    """Return every observed word currently eligible for catchall review."""
    return eligible_project_words(conn, "catchall")


def eligible_dictionary_words(
    conn: sqlite3.Connection,
    *,
    include_origin_independent: frozenset[str] = frozenset(),
) -> dict[str, CatchallWord]:
    """Return eligible words, optionally retaining historical review targets.

    Import can preserve human reviews whose origin branches now agree. These
    targets still pass corpus, origin, and homonym checks; fresh exports omit
    them by default.
    """
    resolutions = {
        str(row[0]): str(row[1])
        for row in conn.execute(
            "select normalized_word, decision from word_resolutions"
        ).fetchall()
    }
    result = _export_from_records(
        _sqlite_records_from_connection(conn),
        max_items=None,
        include_rl=True,
        include_unknown=True,
        min_frequency=1,
        sort_by="word",
        reviewed_words=set(),
        word_resolutions=resolutions,
        include_origin_independent=include_origin_independent,
    )
    return {
        word: CatchallWord(word, task["data"]["gemini_origin"], frequency)
        for task, word, frequency in zip(
            result.tasks,
            result.exported_words,
            result.frequencies,
            strict=True,
        )
    }


def eligible_project_words(
    conn: sqlite3.Connection,
    project_key: str,
) -> dict[str, CatchallWord]:
    """Return observed unreviewed candidates for one dictionary project."""
    return {
        word: candidate
        for word, candidate in eligible_dictionary_words(conn).items()
        if word_belongs_to_project(word, candidate.origin, project_key)
    }


REVIEWED_SHIP_FORMS = frozenset({
    "кораб", "корабла-рын", "кораблар", "корабларын", "корабларына", "корабны", "корабын",
})


def convert_for_annotation(word: str, label: str) -> str:
    """Convert one normalized word using the branch implied by Gemini label."""
    label = label.strip()
    source_is_upper = word.isupper()
    source_is_title = bool(word) and word[0].isupper() and word[1:].islower()
    word = word.lower()
    if label not in {"N", "RL"}:
        converted = _best_effort_unknown(word)
    else:
        converted = _convert_known_label(word, label)
    # The noun кораб shares its first letters with forms of the verb кору.
    if word in REVIEWED_SHIP_FORMS and converted.startswith("qorab"):
        converted = "k" + converted[1:]
    converted = compact_stem_iya(word, converted)
    converted = UNDOTTED_YO_READINGS.get((word, converted), converted)
    converted = reviewed_russian_ending(word, converted)
    converted = reviewed_possessive_e(word, converted)
    if source_is_upper:
        converted = converted.upper()
    elif source_is_title and converted:
        converted = converted[0].upper() + converted[1:]
    return converted if _is_clean_zamanalif(converted) else ""


def conversion_result_for_annotation(word: str, label: str) -> ConversionResult | None:
    """Return structured output for active annotation choices only."""
    compact = convert_for_annotation(word, label)
    if not compact:
        return None
    return result_with_erzya_ya_choices(word, ConversionResult((Literal(compact),)))


def result_with_erzya_ya_choices(source: str, result: ConversionResult) -> ConversionResult:
    """Annotate ``ерзя`` with the generic Cyrillic ``я`` policy."""
    if "ерзя" not in source.casefold():
        return result

    segments: list[Literal | Choice] = []
    changed = False
    for segment in _merge_adjacent_literals(result).segments:
        if isinstance(segment, Choice):
            segments.append(segment)
            continue
        text = segment.text
        if not changed and "erzya" in text:
            prefix, suffix = text.split("erzya", 1)
            _append_literal_segment(segments, prefix + "erz")
            segments.append(Choice(YA_RULE.rule_id, YA_RULE.options))
            _append_literal_segment(segments, suffix)
            changed = True
            continue
        _append_literal_segment(segments, text)
    return ConversionResult(tuple(segments)) if changed else result


def _append_literal_segment(segments: list[Literal | Choice], text: str) -> None:
    if not text:
        return
    if segments and isinstance(segments[-1], Literal):
        segments[-1] = Literal(segments[-1].text + text)
        return
    segments.append(Literal(text))


def _merge_adjacent_literals(result: ConversionResult) -> ConversionResult:
    segments: list[Literal | Choice] = []
    for segment in result.segments:
        if isinstance(segment, Literal):
            _append_literal_segment(segments, segment.text)
        else:
            segments.append(segment)
    return ConversionResult(tuple(segments))


def convert_for_annotation_dsl(word: str, label: str) -> str:
    """Return canonical DSL for Label Studio, or an empty string on conversion failure."""
    result = conversion_result_for_annotation(word, label)
    return result.to_dsl() if result is not None else ""


@lru_cache(maxsize=200_000)
def conversion_branches(word: str) -> ConversionBranches:
    """Return canonical outputs for both possible origin classifications."""
    return ConversionBranches(
        native_dsl=convert_for_annotation_dsl(word, "N"),
        loanword_dsl=convert_for_annotation_dsl(word, "RL"),
    )


def decision_html(entry: WordStats) -> str:
    """Build compact review context for Label Studio."""
    items: list[str] = []
    effective_label = entry.label
    if entry.label == "U":
        effective_label = "N"
    result = conversion_result_for_annotation(entry.normalized, effective_label)
    items.append(f"Gemini's origin prediction: <b>{_origin_prediction(entry.label)}</b>")
    if result is None:
        items.append("Automatic converter produced no clean Latin suggestion")
    context_html = ""
    if (
        classify_project(entry.normalized, entry.label)["key"]
        in SINGLE_SUGGESTION_PROJECT_KEYS
        and entry.context_excerpts
    ):
        context_html = (
            "<p><b>Examples in context:</b></p><ul>"
            + "".join(f"<li>{excerpt}</li>" for excerpt in entry.context_excerpts)
            + "</ul>"
        )
    return (
        context_html
        + "<ul>"
        + "".join(f"<li>{item}</li>" for item in items)
        + "</ul>"
    )


def _context_token_spans(
    sentence: str,
    tokens: list[Any],
) -> list[tuple[int, int]] | None:
    """Return ordered token spans, or None when source alignment is invalid."""
    try:
        return token_spans(sentence, tokens)
    except TokenAlignmentError:
        return None


def _context_excerpt(
    sentence: str,
    spans: list[tuple[int, int]],
    target_index: int,
) -> str:
    """Render a safely escaped token window around one source occurrence."""
    first_index = max(0, target_index - CONTEXT_EXCERPT_TOKEN_RADIUS)
    last_index = min(
        len(spans) - 1,
        target_index + CONTEXT_EXCERPT_TOKEN_RADIUS,
    )
    excerpt_start = 0 if first_index == 0 else spans[first_index][0]
    excerpt_end = (
        len(sentence) if last_index == len(spans) - 1 else spans[last_index][1]
    )
    target_start, target_end = spans[target_index]
    pieces = [
        escape(sentence[excerpt_start:target_start]),
        f"<mark>{escape(sentence[target_start:target_end])}</mark>",
        escape(sentence[target_end:excerpt_end]),
    ]
    if excerpt_start:
        pieces.insert(0, "… ")
    if excerpt_end < len(sentence):
        pieces.append(" …")
    return "".join(pieces)


def write_split_outputs(
    result: SplitExportResult,
    output_dir: str | Path,
    *,
    batch_size: int = LABELSTUDIO_SPLIT_BATCH_SIZE,
) -> list[Path]:
    """Write split Label Studio project JSON import files and return their paths."""
    if batch_size < 1:
        raise AnnotationExportError("batch_size must be positive")
    validate_split_export_result(result)
    root = Path(output_dir)
    root.parent.mkdir(parents=True, exist_ok=True)
    output_names: list[str] = []
    with TemporaryDirectory(prefix=f".{root.name}.staging-", dir=root.parent) as tmpdir:
        staging = Path(tmpdir)
        for project_key, project in result.projects.items():
            batches = list(_task_batches(project.tasks, batch_size))
            batch_total = len(batches)
            for batch_index, tasks in enumerate(batches, start=1):
                output_name = (
                    f"project_{project_key}_batch_{batch_index:03d}_"
                    f"of_{batch_total:03d}.json"
                )
                (staging / output_name).write_text(
                    _json_text(tasks),
                    encoding="utf-8",
                )
                output_names.append(output_name)

            rule_ids = (
                rule_id
                for task, word in zip(
                    project.tasks,
                    project.exported_words,
                    strict=True,
                )
                for rule_id in classify_project(
                    word,
                    task["data"]["gemini_origin"],
                )["dsl_rules"]
            )
            if project_key == "contextual_homonym":
                from .contextual_review import contextual_project_instructions

                instructions = contextual_project_instructions()
            else:
                instructions = render_project_instructions(
                    project_key,
                    project_title_for_key(project_key),
                    rule_ids,
                )
            (staging / f"project_{project_key}_instructions.html").write_text(
                instructions,
                encoding="utf-8",
            )

        _validate_serialized_split_outputs(staging, result, batch_size=batch_size)
        root.mkdir(parents=True, exist_ok=True)
        for existing in root.iterdir():
            if existing.is_file() and _is_managed_export_name(existing.name):
                existing.unlink()
        for staged in staging.iterdir():
            staged.replace(root / staged.name)

    return [root / name for name in output_names]


def validate_export_result(result: ExportResult) -> None:
    """Validate one unsplit Label Studio export before it is persisted."""
    if len(result.tasks) != len(result.exported_words):
        raise AnnotationExportError(
            "task count does not match exported-word count: "
            f"{len(result.tasks)} != {len(result.exported_words)}"
        )

    seen_words: set[str] = set()
    for index, (task, expected_word) in enumerate(
        zip(result.tasks, result.exported_words, strict=True)
    ):
        _validate_task(
            task,
            expected_word=expected_word,
            context=f"task {index}",
            seen_words=seen_words,
        )


def validate_split_export_result(result: SplitExportResult) -> None:
    """Validate project routing and global uniqueness in a split export."""
    seen_words: set[str] = set()
    contextual_words: set[str] = set()
    flattened_words: list[str] = []
    contextual_index = 0

    for project_key, project in result.projects.items():
        if not project.tasks:
            raise AnnotationExportError(f"project {project_key!r} is empty")
        if len(project.tasks) != len(project.exported_words):
            raise AnnotationExportError(
                f"project {project_key!r} task count does not match exported words"
            )
        expected_title = project_title_for_key(project_key)
        if project.report.get("project_key") != project_key:
            raise AnnotationExportError(f"project {project_key!r} has inconsistent report key")
        if project.report.get("project_title") != expected_title:
            raise AnnotationExportError(
                f"project {project_key!r} has inconsistent report title"
            )

        if project_key == "contextual_homonym":
            contextual_index = _validate_contextual_project(
                project,
                result.contextual_occurrences,
                contextual_index,
                contextual_words,
            )
            continue

        for index, (task, expected_word) in enumerate(
            zip(project.tasks, project.exported_words, strict=True)
        ):
            context = f"project {project_key!r} task {index}"
            data = _validate_task(
                task,
                expected_word=expected_word,
                context=context,
                seen_words=seen_words,
                project_key=project_key,
            )
            suggestion = (
                data["auto_zamanalif"]
                if project_key in SINGLE_SUGGESTION_PROJECT_KEYS
                else task["meta"]["suggested_zamanalif_dsl"]
            )
            suggestion_for_rules = (
                annotation_suggestion(expected_word, data["gemini_origin"])
                if project_key == "catchall"
                else suggestion
            )
            suggestion_rules = (
                list(dict.fromkeys(parse_dsl(suggestion_for_rules).rule_ids))
                if suggestion_for_rules
                else []
            )
            expected_project = classify_project(expected_word, data["gemini_origin"])
            if expected_project["key"] != project_key:
                raise AnnotationExportError(
                    f"{context} belongs to project {expected_project['key']!r}"
                )
            if (
                data["gemini_origin"] != "U"
                and suggestion_rules != expected_project["dsl_rules"]
            ):
                raise AnnotationExportError(f"{context} has inconsistent DSL rules")
        flattened_words.extend(project.exported_words)

    if contextual_index != len(result.contextual_occurrences):
        raise AnnotationExportError(
            "contextual project does not contain exactly the exported occurrences"
        )
    overlap = sorted(seen_words & contextual_words)
    if overlap:
        raise AnnotationExportError(
            "contextual homonyms also appear in dictionary projects: "
            + ", ".join(overlap[:20])
        )
    if set(flattened_words) != set(result.exported_words):
        raise AnnotationExportError(
            "split projects do not contain exactly the exported words"
        )
    if len(flattened_words) != len(result.exported_words):
        raise AnnotationExportError(
            "split project word count does not match base exported-word count"
        )


def _validate_contextual_project(
    project: ExportResult,
    occurrences: tuple[OccurrenceKey, ...],
    start_index: int,
    contextual_words: set[str],
) -> int:
    from .contextual_review import PROJECT_KEY

    end_index = start_index + len(project.tasks)
    expected_occurrences = occurrences[start_index:end_index]
    if len(expected_occurrences) != len(project.tasks):
        raise AnnotationExportError("contextual task count does not match occurrence count")
    seen_occurrences: set[tuple[str, int]] = set()
    for index, (task, occurrence) in enumerate(
        zip(project.tasks, expected_occurrences, strict=True)
    ):
        context = f"project {PROJECT_KEY!r} task {index}"
        if not isinstance(task, dict) or set(task) != {"data", "meta"}:
            raise AnnotationExportError(
                f"{context} must contain exactly data and meta objects"
            )
        data = task.get("data")
        if not isinstance(data, dict) or set(data) != CONTEXTUAL_DATA_FIELDS:
            raise AnnotationExportError(
                f"{context}.data must contain exactly the contextual display fields"
            )
        meta = task.get("meta")
        if not isinstance(meta, dict) or set(meta) != CONTEXTUAL_META_FIELDS:
            raise AnnotationExportError(
                f"{context}.meta must contain exactly the contextual metadata fields"
            )
        if meta.get("schema_version") != TASK_SCHEMA_VERSION:
            raise AnnotationExportError(f"{context} has unsupported schema_version")
        if meta.get("project_key") != PROJECT_KEY:
            raise AnnotationExportError(f"{context} has wrong project_key")
        key = (meta.get("sample_id"), meta.get("token_index"))
        expected_key = (occurrence.sample_id, occurrence.token_index)
        if key != expected_key:
            raise AnnotationExportError(f"{context} has inconsistent occurrence identity")
        if key in seen_occurrences:
            raise AnnotationExportError(f"duplicate contextual occurrence: {key!r}")
        seen_occurrences.add(key)
        if not isinstance(data.get("sentence"), str) or not data["sentence"]:
            raise AnnotationExportError(f"{context} has invalid sentence")
        if not isinstance(data.get("context_html"), str) or "<mark>" not in data["context_html"]:
            raise AnnotationExportError(f"{context} has invalid context_html")
        surface = data.get("cyrl_word")
        if not isinstance(surface, str) or not normalize_word(surface):
            raise AnnotationExportError(f"{context} has invalid cyrl_word")
        contextual_words.add(normalize_word(surface))
        if data.get("gemini_origin") not in {"N", "RL", "U"}:
            raise AnnotationExportError(f"{context} has invalid gemini_origin")
        for field_name in (
            "auto_zamanalif",
            "native_zamanalif",
            "loanword_zamanalif",
        ):
            value = data.get(field_name)
            if not isinstance(value, str):
                raise AnnotationExportError(f"{context} has invalid {field_name}")
            if value:
                try:
                    parse_dsl(value)
                except DslError as exc:
                    raise AnnotationExportError(
                        f"{context} has invalid {field}: {exc}"
                    ) from exc
        if not isinstance(data.get("hints_html"), str):
            raise AnnotationExportError(f"{context} has invalid hints_html")
    return end_index


def _validate_task(
    task: Any,
    *,
    expected_word: str,
    context: str,
    seen_words: set[str],
    project_key: str | None = None,
) -> dict[str, Any]:
    expected_task_fields = {"data"} if project_key is None else {"data", "meta"}
    if not isinstance(task, dict) or set(task) != expected_task_fields:
        raise AnnotationExportError(
            f"{context} must contain exactly {sorted(expected_task_fields)}"
        )
    data = task.get("data")
    expected_data_fields = (
        FOCUSED_DICTIONARY_DATA_FIELDS
        if project_key is not None
        and project_key not in SINGLE_SUGGESTION_PROJECT_KEYS
        else DICTIONARY_DATA_FIELDS
    )
    if not isinstance(data, dict) or set(data) != expected_data_fields:
        raise AnnotationExportError(
            f"{context}.data must contain exactly the dictionary display fields"
        )
    if project_key is not None:
        meta = task.get("meta")
        expected_meta_fields = (
            CATCHALL_META_FIELDS
            if project_key in SINGLE_SUGGESTION_PROJECT_KEYS
            else DICTIONARY_META_FIELDS
        )
        if not isinstance(meta, dict) or set(meta) != expected_meta_fields:
            raise AnnotationExportError(
                f"{context}.meta must contain exactly the dictionary metadata fields"
            )
        expected_schema_version = (
            CATCHALL_TASK_SCHEMA_VERSION
            if project_key in SINGLE_SUGGESTION_PROJECT_KEYS
            else FOCUSED_DICTIONARY_TASK_SCHEMA_VERSION
        )
        if meta.get("schema_version") != expected_schema_version:
            raise AnnotationExportError(f"{context} has unsupported schema_version")
        if meta.get("project_key") != project_key:
            raise AnnotationExportError(f"{context} has wrong project_key")

    surface = data.get("cyrl_word")
    if not isinstance(surface, str) or not surface:
        raise AnnotationExportError(f"{context} has invalid cyrl_word")
    normalized = normalize_word(surface)
    if normalized != expected_word:
        raise AnnotationExportError(
            f"{context} normalized word {normalized!r} does not match {expected_word!r}"
        )

    origin = data.get("gemini_origin")
    if origin not in {"N", "RL", "U"}:
        raise AnnotationExportError(f"{context} has invalid gemini_origin")
    if normalized in seen_words:
        raise AnnotationExportError(f"duplicate normalized word: {normalized!r}")
    seen_words.add(normalized)

    expected_suggestion = annotation_suggestion(normalized, origin)
    if project_key is not None and project_key not in SINGLE_SUGGESTION_PROJECT_KEYS:
        display_variants = data.get("zamanalif_variants")
        if not isinstance(display_variants, str):
            raise AnnotationExportError(f"{context} has invalid zamanalif_variants")
        hidden_suggestion = task["meta"].get("suggested_zamanalif_dsl")
        if hidden_suggestion != expected_suggestion:
            raise AnnotationExportError(
                f"{context} hidden suggestion does not match canonical conversion"
            )
        variants = annotation_variants(hidden_suggestion)
        expected_display = "\n".join(variant.zamanalif for variant in variants)
        if display_variants != expected_display:
            raise AnnotationExportError(
                f"{context} visible variants do not match resolved conversion"
            )
        expected_policies = [
            [dict(policy) for policy in variant.policies]
            for variant in variants
        ]
        if task["meta"].get("variant_policies") != expected_policies:
            raise AnnotationExportError(f"{context} has inconsistent variant policies")
    else:
        display_suggestion = data.get("auto_zamanalif")
        if not isinstance(display_suggestion, str):
            raise AnnotationExportError(f"{context} has invalid auto_zamanalif")
        if not display_suggestion:
            if origin != "U" and expected_suggestion:
                raise AnnotationExportError(
                    f"{context} has an empty suggestion for origin {origin}"
                )
        else:
            try:
                parse_dsl(display_suggestion)
            except DslError as exc:
                raise AnnotationExportError(
                    f"{context} has invalid visible Zamanalif suggestion: {exc}"
                ) from exc
        expected_display_suggestion = expected_suggestion
        if project_key == "catchall":
            variants = annotation_variants(expected_suggestion)
            expected_display_suggestion = variants[0].zamanalif if variants else ""
        if display_suggestion != expected_display_suggestion:
            raise AnnotationExportError(
                f"{context} suggestion does not match canonical conversion"
            )
    if not isinstance(data.get("hints_html"), str):
        raise AnnotationExportError(f"{context} has invalid hints_html")
    return data


def _validate_serialized_split_outputs(
    staging: Path,
    result: SplitExportResult,
    *,
    batch_size: int = LABELSTUDIO_SPLIT_BATCH_SIZE,
) -> None:
    expected_names: set[str] = set()
    seen_words: set[str] = set()
    seen_occurrences: set[tuple[str, int]] = set()

    for project_key, project in result.projects.items():
        batches = list(_task_batches(project.tasks, batch_size))
        batch_total = len(batches)
        for batch_index, tasks in enumerate(batches, start=1):
            name = (
                f"project_{project_key}_batch_{batch_index:03d}_"
                f"of_{batch_total:03d}.json"
            )
            expected_names.add(name)
            payload = _read_json_array(staging / name)
            if payload != tasks:
                raise AnnotationExportError(f"serialized batch {name} changed task data")
            if not 1 <= len(payload) <= batch_size:
                raise AnnotationExportError(f"batch {name} has invalid task count")
            for task in payload:
                data = task["data"]
                if project_key == "contextual_homonym":
                    meta = task["meta"]
                    occurrence = (meta["sample_id"], meta["token_index"])
                    if occurrence in seen_occurrences:
                        raise AnnotationExportError(
                            "duplicate contextual occurrence across serialized batches: "
                            f"{occurrence!r}"
                        )
                    seen_occurrences.add(occurrence)
                else:
                    normalized = normalize_word(data["cyrl_word"])
                    if normalized in seen_words:
                        raise AnnotationExportError(
                            "duplicate normalized word across serialized batches: "
                            f"{normalized!r}"
                        )
                    seen_words.add(normalized)

        instruction_name = f"project_{project_key}_instructions.html"
        expected_names.add(instruction_name)
        instruction_path = staging / instruction_name
        if not instruction_path.exists() or not instruction_path.read_text(
            encoding="utf-8"
        ).strip():
            raise AnnotationExportError(
                f"project {project_key!r} has empty instructions"
            )

    staged_names = {path.name for path in staging.iterdir() if path.is_file()}
    if staged_names != expected_names:
        raise AnnotationExportError(
            "staged export files differ from expected managed files"
        )


def _read_json_array(path: Path) -> list[Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise AnnotationExportError(f"cannot validate {path.name}: {exc}") from exc
    if not isinstance(payload, list):
        raise AnnotationExportError(f"{path.name} must contain a JSON array")
    return payload


def _json_text(payload: Any) -> str:
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def _is_managed_export_name(name: str) -> bool:
    return bool(MANAGED_BATCH_RE.fullmatch(name) or MANAGED_INSTRUCTIONS_RE.fullmatch(name))


def _task_batches(tasks: list[dict[str, Any]], batch_size: int) -> Iterable[list[dict[str, Any]]]:
    for start in range(0, len(tasks), batch_size):
        yield tasks[start : start + batch_size]


def save_reviewed_word(
    db_path: str | Path,
    normalized_word: str,
    zamanalif_dsl: str,
    origin: str,
) -> None:
    """Store one human-approved word conversion in the shared SQLite dictionary."""
    normalized = normalize_word(normalized_word)
    if not normalized or normalized != normalized_word:
        raise ValueError("normalized_word must be a lowercase normalized Cyrillic word")
    if origin not in {"N", "RL", "U"}:
        raise ValueError("origin must be one of: N, RL, U")
    try:
        parse_dsl(zamanalif_dsl)
    except DslError as exc:
        raise ValueError(f"invalid reviewed Zamanalif DSL: {exc}") from exc

    now = datetime.now(timezone.utc).isoformat()
    with closing(sqlite3.connect(db_path)) as conn, conn:
        ensure_review_state_schema(conn)
        conn.execute(
            """
            insert into reviewed_words(normalized_word, zamanalif_dsl, origin, updated_at)
            values (?, ?, ?, ?)
            on conflict(normalized_word) do update set
                zamanalif_dsl=excluded.zamanalif_dsl,
                origin=excluded.origin,
                updated_at=excluded.updated_at
            """,
            (normalized, zamanalif_dsl, origin, now),
        )
        conn.execute(
            "delete from reviewed_word_variants where normalized_word = ?",
            (normalized,),
        )
        conn.execute(
            "delete from reviewed_word_compound_derivations where normalized_word = ?",
            (normalized,),
        )


def load_reviewed_words(
    db_path: str | Path, *, connection: sqlite3.Connection | None = None,
) -> dict[str, ReviewedWord]:
    """Load the human-approved word dictionary keyed by normalized Cyrillic form."""
    manager = nullcontext(connection) if connection is not None else closing(sqlite3.connect(db_path))
    with manager as conn:
        if connection is None:
            with conn:
                ensure_review_state_schema(conn)
        rows = conn.execute(
            """
            select normalized_word, zamanalif_dsl, origin
            from reviewed_words
            order by normalized_word
            """
        ).fetchall()
        variants_by_word = load_stored_variants(conn)
    reviewed = {
        row[0]: ReviewedWord(
            normalized_word=row[0],
            zamanalif_dsl=row[1],
            origin=row[2],
            variants=variants_by_word.get(row[0], ()),
        )
        for row in rows
    }
    return _filter_valid_compound_reviews(db_path, reviewed, connection=connection)


def _filter_valid_compound_reviews(
    db_path: str | Path, reviewed: dict[str, ReviewedWord],
    *, connection: sqlite3.Connection | None = None,
) -> dict[str, ReviewedWord]:
    """Keep bounded compound recoveries only while their component evidence holds.

    Compound rows use U: each component retains its own origin in provenance,
    and the whole spelling must not become a direct N/RL family-review donor.
    Human edits invalidate dependent compounds until they are recomposed; a
    direct whole-word review clears this provenance and takes precedence.
    """
    query = ("select normalized_word, components_json, analyzer_revision "
             "from reviewed_word_compound_derivations")
    if connection is None:
        with closing(sqlite3.connect(db_path)) as conn:
            rows = conn.execute(query).fetchall()
    else:
        rows = connection.execute(query).fetchall()
    invalid: set[str] = set()
    signatures: dict[str, Any] = {}

    def signature(word: str) -> Any:
        if word not in signatures:
            value = reviewed.get(word)
            signatures[word] = json.loads(json.dumps(asdict(value))) if value else None
        return signatures[word]

    for word, raw_components, revision in rows:
        approval = reviewed.get(word)
        try:
            components = json.loads(raw_components)
            valid = (
                revision == APERTIUM_TAT_REVISION
                and approval is not None and approval.origin == "U"
                and not approval.variants
                and "-".join(c["word"] for c in components) == word
                and "-".join(c["dsl"] for c in components) == approval.zamanalif_dsl
            )
            for component in components:
                part = component["word"]
                valid &= all(signature(s["word"]) == s["signature"]
                             for s in component["source_reviews"])
                status = component["status"]
                if status == "deterministic":
                    branches = conversion_branches(part)
                    valid &= branches.state == "origin_independent" and branches.native_dsl == component["dsl"]
                    current = reviewed.get(part)
                    if current is not None:
                        valid &= current.zamanalif_dsl == component["dsl"] and not current.variants
                elif status in {"direct_review", "inherited_review"}:
                    valid &= signature(part) == component["component_review"]
                    if status == "inherited_review":
                        source, lemma, _, _ = component["derivation"]
                        valid &= is_compatible_family_member(source, part, lemma, reviewed[source].origin)
                elif status == "existing_family_rule":
                    proof = component["family"]
                    source = proof["source_word"]
                    origin = reviewed[source].origin
                    valid &= is_compatible_family_member(source, part, proof["lemma"], origin)
                    valid &= family_member_zamanalif(
                        conversion_branches(source).suggestion(origin),
                        reviewed[source].zamanalif_dsl,
                        conversion_branches(part).suggestion(origin),
                    ) == component["dsl"]
                else:
                    valid = False
            if not valid:
                invalid.add(word)
        except (KeyError, TypeError, ValueError):
            invalid.add(word)
    return {word: value for word, value in reviewed.items() if word not in invalid}


def _unsafe_inherited_review_words(
    db_path: str | Path,
) -> set[str]:
    """Return inherited reviews that no longer satisfy family safety rules."""
    with closing(sqlite3.connect(db_path)) as conn:
        rows = conn.execute(
            """
            select d.normalized_word, d.source_word, d.lemma,
                   d.part_of_speech, s.origin
            from reviewed_word_derivations d
            left join reviewed_words s on s.normalized_word = d.source_word
            """
        ).fetchall()
    unsafe: set[str] = set()
    for normalized, source, lemma, part_of_speech, source_origin in rows:
        normalized = str(normalized)
        source = str(source)
        lemma = str(lemma)
        part_of_speech = str(part_of_speech)
        if source_origin is None or not is_compatible_family_member(
            source,
            normalized,
            lemma,
            str(source_origin),
        ):
            unsafe.add(normalized)
    return unsafe


def _display_word(surface: str, normalized: str) -> str:
    stripped = surface.strip()
    if len(stripped) >= 2 and stripped.isupper():
        return stripped
    return normalized


def _origin_prediction(label: str) -> str:
    return {
        "N": "native",
        "RL": "loanword",
        "U": "unknown",
    }.get(label, "unknown")


def _char_conversion(char: str, word: str, index: int, label: str) -> str:
    if char in {"-", "/"}:
        return char
    if char in APOSTROPHE_VARIANTS:
        return ZAMANALIF_APOSTROPHE
    if char == "ё" and index > 0 and word[index - 1] in "жчшщ":
        return "o"
    if char == "ц":
        if index > 0 and word[index - 1] == "ц":
            return ""
        if word.startswith(("сценар", "киносценар", "сценограф")) and index == word.index("ц"):
            return ""  # The preceding с supplies the single s in these stems.
        reviewed = REVIEWED_C_AS_S.match(word)
        if (
            reviewed
            and index in (reviewed.end() - 1, reviewed.start("concept_second"))
            and word[index + 1 : index + 2] != "ц"
        ):
            return "s"
        return "ts"
    if char in {"к", "я"}:
        stem_start = index if char == "к" else index - 4
        if (stem_start >= 0 and word.startswith("казыят", stem_start)
                and (stem_start == 0 or word[stem_start - 1] in "-.")):
            return "q" if char == "к" else "yä"
    if (char == "ү" and index >= 2
            and word.startswith(("тәүфик", "тәүфыйк"), index - 2)
            and (index == 2 or word[index - 3] in "-.")):
        return "ü"
    if char in CONDITIONAL_LETTERS:
        # An unresolved conditional letter must invalidate the suggestion,
        # rather than disappear from an otherwise clean-looking Latin word.
        return _conditional_char_conversion(char, word, index, label) or char
    if label == "RL" and char in {"ь", "ъ"}:
        following = word[index + 1 : index + 2]
        if char == "ь" and any(
            index >= offset and word.startswith(stem, index - offset)
            for stem, offset in GLIDE_ONLY_LOANWORD_STEMS
        ):
            return ""
        if (
            char == "ь" and following == "и"
            and not word.startswith(("контрольисәп", "тәнкыйтьител", "әльислах"))
        ):
            # Separating ь supplies the glide before и in Russian spellings.
            return "y"
        if (
            char == "ь"
            and word[index - 1 : index] == "ж"
            and following in {"е", "я"}
        ):
            return ""
        if char == "ъ" and following in {"е", "ю"}:
            # The following vowel already supplies the glide in объект and адъютант.
            return ""
        return ZAMANALIF_APOSTROPHE
    return _deterministic_char(char)


def _convert_known_label(word: str, label: str) -> str:
    if word == "зе-леная":
        word = "зе-лёная"
    if word == "яп-яш":
        return "yäp-yäş"
    if word.startswith(("яп-яшь", "япь-яшь")):
        return "yäp-" + _convert_known_label(word.split("-", 1)[1], "N")
    if "-" in word:
        parts = word.split("-")
        joined = "".join(parts)
        offset = 0
        converted = []
        for part in parts:
            part_label = _guess_hyphen_part_label(part, label)
            value = _convert_known_label_without_hyphen(part, part_label) if part else ""
            # A printed hyphen can split a reviewed stem just before ц.
            if (
                part.startswith("ц") and value.startswith("ts")
                and _char_conversion("ц", joined, offset, part_label) == "s"
            ):
                value = "s" + value[2:]
            converted.append(value)
            offset += len(part)
        return "-".join(converted)
    return _convert_known_label_without_hyphen(word, label)


def _convert_known_label_without_hyphen(word: str, label: str) -> str:
    if word in {"пугачев", "пугачева", "пугачевның", "чебышев"}:
        # The reviewed surnames have stressed ё in these forms.
        word = word.replace("чев", "чёв").replace("шев", "шёв")
    # Russian derivatives such as счетовой need a separate stress decision.
    if word.startswith(("счет", "субсчет")):
        prefix, _, ending = word.partition("счет")
        if not ending or ending.startswith(("лар", "та", "ны", "ы", "чик")) or ending == "ка":
            word = prefix + "счёт" + ending
    if word == "счёттагы":
        return "sçottağı"
    if word in ("березовая", "березовый", "березовские", "березовскийдан", "березовканы"):
        word = word.replace("рез", "рёз")
    if word in ("кишинев", "кишинёв"):
        return "kişinyov"
    if word in ("орелга", "орёлга"):
        return "oryolğa"
    if word in ("орел", "орелдан"):
        word = word.replace("рел", "рёл")
    if word in ("молодежь", "молодёжь"):
        return "molodyoj"
    if word in ("молодежная", "молодежный", "молодежи"):
        word = word.replace("деж", "дёж")
    # These Tatar endings attach to чертёж. Russian чертежи has unstressed е.
    if word.startswith(("чертежлар", "чертежлы")):
        word = word.replace("теж", "тёж", 1)
    if word in ("казенный", "казенно"):
        word = word.replace("зен", "зён")
    if word in ("зеленая", "зеленый"):
        word = word.replace("лен", "лён")
    if word in ("озелененные", "озеленённые"):
        return "ozelenyonnıye"
    if word == "озелененных":
        word = "озеленённых"
    if word in ("зеленые", "зелёные"):
        return "zelyonıye"
    if word in ("расчетные", "расчётные"):
        return "rasçotnıye"
    if word in REDUCED_LOAN_INFLECTIONS:
        return REDUCED_LOAN_INFLECTIONS[word]
    if word in PERSONAL_NAMES_WITHOUT_FRONT_SOFTNESS_MARK:
        return PERSONAL_NAMES_WITHOUT_FRONT_SOFTNESS_MARK[word]
    converted: list[str] = []
    index = 0
    # Use reviewed stems before converting the written endings.
    for prefixes, latin_stem in (
        (("гыйнвар",), "ğinwar"),
        (("гинвар",), "ğinwar"),
        (("гыйнврыннан",), "ğinwrınnan"),
        (("камзул",), "kamzul"),
        (("карават",), "karawat"),
        (("якшәмбе",), "yäkşämbe"),
        (("мияубикә",), "miyawbikä"),
        (("иҗтимагый",), "ictimağıy"),
        (("мөстәкыйл",), "möstäqıyl"),
        (("кәгаз",), "qäğaz"),
        (("кагаз",), "qağaz"),
        (("кагәз",), "qağäz"),
        (("фигыл",), "fiğıl"),
        (("билфигыл",), "bilfiğıl"),
        (("шигыр",), "şiğır"),
        (("шагыйр",), "şağıyr"),
        (("үзмәшгулмәшгул",), "üzmäşğulmäşğul"),
        (("үзмәшгул",), "üzmäşğul"),
        (("үзмәшгүл",), "üzmäşğül"),
        (("мәшгул",), "mäşğul"),
        (("мәшгүл",), "mäşğül"),
        (("әүвәл",), "äüwäl"),
        (("зәук", "зәүк"), "zäwq"),
        (("саксаул",), "saqsaul"),
        (("поселок", "посёлок"), "posyolok"),
        (("поселог", "посёлог"), "posyolog"),
        # The reviewed plural means miners. Bare Шахтер also occurs as a farm name.
        (("шахтерлар",), "şaxtyorlar"),
        # Bare Волонтер also occurs in the name of a French association.
        (("волонтерлар",), "volontyorlar"),
        (("волонтерлык",), "volontyorlıq"),
        (("контролер", "контролёр"), "kontrolyor"),
        (("призер", "призёр"), "prizyor"),
        (("путевка", "путёвка"), "putyovka"),
        (("гимнастерка", "гимнастёрка"), "gimnastyorka"),
        (("летчик", "лётчик"), "lyotçik"),
        (("переплетчик", "переплётчик"), "pereplyotçik"),
        (("ларек", "ларёк"), "laryok"),
        (("козырек", "козырёк"), "kozıryok"),
        (("партнер", "партнёр"), "partnyor"),
        (("расчет", "расчёт"), "rasçot"),
        (("хозрасчет", "хозрасчёт"), "xozrasçot"),
        (("учет", "учёт"), "uçot"),
        (("зачет", "зачёт"), "zaçot"),
        (("почет", "почёт"), "poçot"),
        (("отчет", "отчёт"), "otçot"),
        (("стажер", "стажёр"), "stajor"),
        (("тренажер", "тренажёр"), "trenajor"),
        (("дирижер", "дирижёр"), "dirijor"),
        (("режиссер", "режиссёр"), "rejissyor"),
        (("кинорежиссер", "кинорежиссёр"), "kinorejissyor"),
        (("шофер", "шофёр"), "şofyor"),
        (("актер", "актёр"), "aktyor"),
        (("самолет", "самолёт"), "samolyot"),
        (("пулемет", "пулемёт"), "pulemyot"),
        (("миномет", "миномёт"), "minomyot"),
        (("хрущев", "хрущёв"), "xruşçov"),
        (("елаур",), "yelaur"),
        (("бьярмия",), "byarmiä"),
        (("бьярмланд",), "byarmland"),
        (("хива",), "xiva"),
        (("ркаил",), "rkail"),
        (("рабигыльәүвәл",), "rabiğıläüwäl"),
        (("әфкяр",), "äfqär"),
        (("бәлягат",), "bäläğat"),
        (("бәлагат",), "bälağat"),
        (("хәлляж",), "xälläj"),
        (("хәлляҗ",), "xälläc"),
        (("сәнгатькяр", "сәнгатькәр"), "sänğatkär"),
        (("фидакяр", "фидакәр", "фидакар", "фидәкар"), "fidakär"),
        (("ядкяр", "ядкәр", "ядкар"), "yädkär"),
        (("йәдкәр",), "yädkär"),
        (("пәрһизкяр",), "pärhizkär"),
        # Preserve the final k of Мөбарәк before the surname ending.
        (("мөбарәков",), "möbaräkov"),
        # A non-separating ь in these Tatar names does not add a Latin mark.
        (("абульханов",), "abulxanov"),
        (("альбиков",), "albikov"),
        (("бигильдин",), "bigildin"),
        (("гильфанов",), "gilfanov"),
        (("гульчечек",), "gulçeçek"),
        (("ильдар",), "ildar"),
        (("ильдус",), "ildus"),
        (("ильмира",), "ilmira"),
        (("ильсур",), "ilsur"),
        (("кульдяшев",), "kuldyaşev"),
        (("кульдяш",), "kuldyaş"),
        (("уразгильдеев",), "urazgildeyev"),
        # Preserve the reviewed Tatar reading of Рафаиль.
        (("рафаиль",), "rafail"),
        (("альберт",), "albert"),
        (("альмира",), "almira"),
        (("эльвина",), "elvina"),
        (("эльвира",), "elvira"),
        (("ильясов",), "ilyasov"),
        (("вильдан", "вилдан"), "wildan"),
        (("вильсур",), "wilsur"),
        (("көрьән",), "qörʼän"),
        (("куръән",), "qurʼän"),
        (("кызылармеец",), "qızılarmeyes"),
        (("акгвардеец",), "aqgvardeyes"),
        (("акгвардейц",), "aqgvardeys"),
    ):
        if word.startswith(prefixes):
            converted.append(latin_stem)
            index = len(prefixes[0])
            if word[index:index + 1] in {"ь", "ъ"}:
                index += 1
            break
    while index < len(word):
        char = word[index]
        surname_conversion = _surname_sequence_conversion(word, index)
        if surname_conversion is not None:
            latin, consumed = surname_conversion
            converted.append(latin)
            index += consumed - 1
        elif label == "N" and char in {"г", "к"} and _next_char(word, index) == "ъ":
            converted.append("ğ" if char == "г" else "q")
            index += 1
        else:
            converted.append(_char_conversion(char, word, index, label))
        index += 1
    output = "".join(converted)
    if label == "N":
        output = _apply_native_lexical_conventions(word, output)
    if label == "RL":
        output = _apply_loanword_lexical_conventions(word, output)
    return output


def _apply_loanword_lexical_conventions(word: str, converted: str) -> str:
    folded = word.casefold()
    for cyrillic_prefix, plain_text, expected_text in LOANWORD_HAMZA_PREFIX_REPLACEMENTS:
        if folded.startswith(cyrillic_prefix) and converted.startswith(plain_text):
            converted = expected_text + converted[len(plain_text) :]
            break
    for cyrillic_prefix, plain_text, expected_text in LOANWORD_MIXED_SUFFIX_REPLACEMENTS:
        if not folded.startswith(cyrillic_prefix) or not converted.startswith(plain_text):
            continue
        return expected_text + converted[len(plain_text) :]
    if folded.startswith("интриг") and converted.startswith("intriğ"):
        return "intrig" + converted[len("intriğ") :]
    if folded.startswith("боулинг") and converted.startswith("bouling"):
        return "bowling" + converted[len("bouling") :]
    if folded.endswith("лау") and converted.endswith("lau"):
        return converted[:-3] + "law"
    if (folded.endswith("ләү") and converted.endswith("läü")) or (
        folded == "инвентаризацияәү" and converted.endswith("äü")
    ):
        return converted[:-1] + "w"
    return converted


# Verified positions shared by the native and loanword branches.
COMMON_HAMZA_PREFIX_REPLACEMENTS: tuple[tuple[str, str, str], ...] = (
    ("яэҗүҗ", "yäecüc", "yäʼcüc"),
    ("мәэҗүҗ", "mäecüc", "mäʼcüc"),
    ("маэмай", "maemay", "maʼmay"),
    ("таэмин", "taemin", "täʼmin"),
    ("тәэмин", "täemin", "täʼmin"),
    ("тәэсир", "täesir", "täʼsir"),
    ("тәэсис", "täesis", "täʼsis"),
    ("тәэкид", "täekid", "täʼkid"),
    ("мөэмин", "möemin", "möʼmin"),
    ("мәэзүн", "mäezün", "mäʼzün"),
    ("маэзун", "maezun", "maʼzun"),
    ("мәэмүн", "mäemün", "mäʼmün"),
    ("мәэмүр", "mäemür", "mäʼmür"),
    ("мээмүр", "meemür", "meʼmür"),
    ("мөәллиф", "möällif", "möʼällif"),
    ("мөэллиф", "möellif", "möʼellif"),
    ("мөәссир", "möässir", "möʼässir"),
    ("тәэссорат", "täessorat", "täʼssorat"),
    ("теэмин", "teemin", "teʼmin"),
    ("тээмин", "teemin", "teʼmin"),
    ("төэмин", "töemin", "töʼmin"),
)


LOANWORD_HAMZA_PREFIX_REPLACEMENTS = (
    ("иэтиляф", "ietilyaf", "iʼtilaf"),
) + COMMON_HAMZA_PREFIX_REPLACEMENTS


LOANWORD_MIXED_SUFFIX_REPLACEMENTS: tuple[tuple[str, str, str], ...] = (
    ("закончалык", "zakonçalık", "zakonçalıq"),
)

# Verified loanword stems observed with an attached Tatar dative suffix.  Other
# final -ка forms default to Russian stem k and remain editable in catchall.
LOANWORD_FINAL_KA_SUFFIX_STEMS = frozenset(
    {"алфавит", "архив", "вирус", "ишниязов", "каталог", "конус", "концерт", "мадияров", "ризванов", "цех"}
)


# In these reviewed loans the final г belongs to the stem before -ын (§§58–59).
LOAN_STEMS_ENDING_IN_G = frozenset({
    "диалог", "лизинг", "мониторинг", "монолог", "предлог", "рейтинг", "стоматолог", "тюрколог",
})


# In these reviewed nouns, the к of -лык voices to ğ before a vowel (§20).
LOANS_WITH_LYQ_SUFFIX = frozenset({
    "авторлык", "агентлык", "бернштейнчылык", "гражданлык", "закончалык",
    "императорлык", "интенсивлык", "командалык", "министрлык",
})


# These short loan stems also take the Tatar dative -га.
SHORT_LOAN_DATIVE_STEMS = frozenset({
    "анна", "асср", "бюро", "вена", "газ", "дан", "еней", "июль", "м.", "мау",
    "метр", "найм", "пеня", "раса", "эра", "юм", "юфен",
})


# Retain the suffix reading when another ending follows the reviewed locative or verb.
REVIEWED_BACK_LOCATIVES = frozenset({"заводында", "мартта", "планда", "флотта", "цехта", "штатта", "январенда"})
REVIEWED_BACK_VERB_STEMS = frozenset({
    "ачыл", "демонтажла", "планлаштыр", "формалаштыр", "характерла",
})


# Only these verified lexical prefixes identify hamza. Ordinary э/ь/ъ do not.
# The loanword branch already preserves ь/ъ in the last four families.
NATIVE_HAMZA_PREFIX_REPLACEMENTS: tuple[tuple[str, str, str], ...] = (
    ("иэтиляф", "ietilyäf", "iʼtiläf"),
) + COMMON_HAMZA_PREFIX_REPLACEMENTS + (
    ("мәсьәлә", "mäsälä", "mäsʼälä"),
    ("мәсьүл", "mäsül", "mäsʼül"),
    ("җөрьәт", "cörät", "cörʼät"),
    ("коръән", "qorän", "qorʼän"),
)


# Section 39(a) prints qiämät. The Academy dictionary records kinayä.
REVIEWED_NATIVE_YA_PREFIXES = (
    ("кыямәт", "qıyamät", "qiämät"),
    ("киная", "kinaya", "kinayä"),
)

NATIVE_PREFIX_REPLACEMENTS: tuple[tuple[str, str, str], ...] = NATIVE_HAMZA_PREFIX_REPLACEMENTS + REVIEWED_NATIVE_YA_PREFIXES + (
    ("аек", "ayık", "ayıq"),
    ("беркай", "berkay", "berqay"),
    ("беркая", "berkaya", "berqaya"),
    ("беркат", "berkat", "berqat"),
    ("берникадәр", "bernikadär", "berniqadär"),
    ("боек", "boyık", "boyıq"),
    ("вазифа", "wazifa", "wazıyfa"),
    ("вәкаләт", "wäkalät", "wäqalät"),
    ("гадел", "ğadel", "ğädel"),
    ("гадәт", "ğadät", "ğädät"),
    ("гаеп", "ğayıp", "ğäyep"),
    ("гая", "ğaya", "ğäyä"),
    ("гаск", "ğasq", "ğäsk"),
    ("гаҗ", "ğac", "ğäc"),
    ("гамә", "ğamä", "ğämä"),
    ("гарә", "ğarä", "ğärä"),
    ("гарип", "ğarip", "ğärip"),
    ("гарь", "ğar", "ğär"),
    ("гаск", "ğask", "ğäsk"),
    ("галәм", "ğaläm", "ğäläm"),
    ("гамь", "ğam", "ğäm"),
    ("ганимәт", "ğanimät", "ğänimät"),
    ("газиз", "ğaziz", "ğäziz"),
    ("гаилә", "ğailä", "ğäilä"),
    ("гай", "ğay", "ğäy"),
    ("гәлим", "gälim", "ğälim"),
    ("гәрәп", "gäräp", "ğäräp"),
    ("гилем", "gilem", "ğilem"),
    ("гилм", "gilm", "ğilm"),
    ("дикъкать", "diqkat", "diqqat"),
    ("инкыйлаб", "inkıylab", "inqıylab"),
    ("инкар", "inkar", "inqar"),
    ("игътибар", "iğtibar", "iğtibar"),
    ("каек", "qayık", "qayıq"),
    ("каракүл", "qaraqül", "qarakül"),
    ("кыек", "qıyık", "qıyıq"),
    ("лаек", "layık", "layıq"),
    ("мыек", "mıyık", "mıyıq"),
    ("мөкатдәс", "mökatdäs", "möqatdäs"),
    ("мәкал", "mäkal", "mäqal"),
    ("мәкәлә", "mäkälä", "mäqälä"),
    ("мәхкүл", "mäxkül", "mäxqül"),
    ("мәгъсум", "mäğsum", "mäğsüm"),
    ("мәгариф", "mäğarif", "mäğärif"),
    ("мәшәкать", "mäşäkat", "mäşäqat"),
    ("мөгаллим", "möğallim", "möğällim"),
    ("мөгамәлә", "möğamälä", "möğämälä"),
    ("нәкыш", "näkış", "näqış"),
    ("оек", "oyık", "oyıq"),
    ("оеш", "oyışk", "oyışq"),
    ("пәйгамбәр", "päyğambär", "päyğämbär"),
    ("сыек", "sıyık", "sıyıq"),
    ("сөякк", "söyäqq", "söyäkk"),
    ("сөяк", "söyäq", "söyäk"),
    ("сәркатип", "särkatip", "särqatip"),
    ("тәкать", "täkat", "täqat"),
    ("тәрәккый", "täräkqıy", "täräqqıy"),
    ("тәнкыйть", "tänkıyt", "tänqıyt"),
    ("тәшрик", "täşrik", "täşriq"),
    ("вакиф", "wakif", "waqif"),
    ("фәкать", "fäkat", "fäqat"),
    ("фәкыйрь", "fäkıyr", "fäqıyr"),
    ("әхлак", "äxlak", "äxlaq"),
    ("югыйсә", "yuğıysä", "yuğisä"),
    ("шәфкать", "şäfkat", "şäfqat"),
    ("нигмәт", "nigmät", "niğmät"),
    ("нәгим", "nägim", "näğim"),
    ("кәбәхәт", "käbäxät", "qäbäxät"),
    ("кәдер", "käder", "qäder"),
    ("кәдими", "kädimi", "qädimi"),
    ("кәдәр", "kädär", "qädär"),
    ("көдрәт", "ködrät", "qödrät"),
    ("һичкая", "hiçkaya", "hiçqaya"),
    ("һичкай", "hiçkay", "hiçqay"),
    ("һәркай", "härkay", "härqay"),
    ("юкә", "yüqä", "yükä"),
)

NATIVE_FRAGMENT_REPLACEMENTS: tuple[tuple[str, str, str], ...] = (
    ("сөякк", "söyäqq", "söyäkk"),
    ("сөяк", "söyäq", "söyäk"),
    ("төяк", "töyäq", "töyäk"),
    ("гүяки", "güyäqi", "güyäki"),
    ("өянке", "öyänqe", "öyänke"),
    ("мияу", "miyäw", "miyaw"),
    ("җилкуар", "cilkuar", "cilquar"),
    ("гыйбад", "ğıybad", "ğibäd"),
    ("гыйбар", "ğıybar", "ğibär"),
    ("гыйльм", "ğıylm", "ğilm"),
    ("зәгыйф", "zäğıyf", "zäğif"),
    ("шигри", "şigri", "şiğri"),
    ("кагыйдә", "qağıydä", "qağidä"),
    ("табигый", "tabiğıy", "tabiği"),
    ("васыять", "wasıyat", "wasıyät"),
    ("елан", "elan", "yılan"),
    ("итагать", "itağat", "itağät"),
    ("канәгать", "qanäğat", "qanäğät"),
    ("риваять", "riwayat", "riwayät"),
    ("сәгәт", "sägät", "säğät"),
    ("табигать", "tabiğat", "tabiğät"),
    ("җәмәгать", "cämäğat", "cämäğät"),
    ("мөрәҗәгать", "möräcäğat", "möräcäğät"),
)


def _allows_native_lexical_replacement(
    word: str, rule: tuple[str, str, str],
) -> bool:
    """Keep mixed-word vowels except in reviewed hamza and я spellings."""
    if (
        vowel_harmony_class(word) != "mixed_front_back"
        or rule in NATIVE_HAMZA_PREFIX_REPLACEMENTS
        or rule in REVIEWED_NATIVE_YA_PREFIXES
    ):
        return True
    vowels = frozenset("aeiouäöüı")
    return (
        tuple(char for char in rule[1] if char in vowels)
        == tuple(char for char in rule[2] if char in vowels)
    )


def _apply_native_lexical_conventions(word: str, converted: str) -> str:
    folded = word.casefold()
    for cyrillic_prefix, plain_text, expected_text in NATIVE_PREFIX_REPLACEMENTS:
        if not folded.startswith(cyrillic_prefix) or not converted.startswith(plain_text):
            continue
        if not _allows_native_lexical_replacement(
            folded, (cyrillic_prefix, plain_text, expected_text),
        ):
            continue
        return _apply_native_surname_suffix_conventions(
            folded,
            expected_text + converted[len(plain_text) :],
        )
    for cyrillic_fragment, plain_text, expected_text in NATIVE_FRAGMENT_REPLACEMENTS:
        if cyrillic_fragment not in folded or plain_text not in converted:
            continue
        if not _allows_native_lexical_replacement(
            folded, (cyrillic_fragment, plain_text, expected_text),
        ):
            continue
        return _apply_native_surname_suffix_conventions(
            folded,
            converted.replace(plain_text, expected_text, 1),
        )
    return _apply_native_surname_suffix_conventions(folded, converted)


def _apply_native_surname_suffix_conventions(folded: str, converted: str) -> str:
    if folded.endswith("ова") and converted.endswith("owa"):
        return converted[:-3] + "ova"
    if folded.endswith("ов") and converted.endswith("ow"):
        return converted[:-2] + "ov"
    if folded.endswith("ева") and converted.endswith("ewa"):
        return converted[:-3] + "eva"
    if folded.endswith("ев") and converted.endswith("ew"):
        return converted[:-2] + "ev"
    return converted


def _next_char(word: str, index: int) -> str:
    return word[index + 1] if index + 1 < len(word) else ""


def _surname_sequence_conversion(word: str, index: int) -> tuple[str, int] | None:
    # Keep the reviewed surname stem before Tatar suffixes.
    if index == 0:
        for source, target in (
            ("кияев", "kiyayev"),
            ("вәлиев", "wäliev"),
            ("габделвәлиев", "ğabdelwäliev"),
            ("шәвәлиев", "şäwäliev"),
            ("ризванов", "rizwanov"),
            ("яушев", "yauşev"),
            ("голль", "gollʼ"),
            ("эйзенхауэр", "eyzenxauer"),
            ("азертюрк", "azertürk"),
            ("алявия", "aläviya"),
            ("гилязов", "gilyazov"),
            ("корбангалиев", "qorbanğaliev"),
            ("гыймадиев", "ğıymadiev"),
            ("гыйльмиев", "ğıylmiev"),
            ("мингалиев", "minğaliev"),
            ("миңнегалиев", "miñneğaliev"),
            ("дәүләтгильдиев", "däwlätğildiev"),
            ("дәүлэтгильдиев", "däwletğildiev"),
        ):
            if word.startswith(source):
                return target, len(source)
    # Exact surname endings preserve v. Longer forms use their own stem rules.
    if index and word[index:] not in {"иева", "әева", "иев", "әев"}:
        return None
    for cyrillic, latin in (
        ("иева", "ieva"),
        ("әева", "äyeva"),
        ("иев", "iev"),
        ("әев", "äyev"),
    ):
        if word.startswith(cyrillic, index):
            return latin, len(cyrillic)
    return None


def _conditional_char_conversion(char: str, word: str, index: int, label: str) -> str:
    if label == "RL":
        return _loanword_conditional_char(char, word, index)
    if label == "N":
        return _native_conditional_char(char, word, index)
    loan = _loanword_conditional_char(char, word, index)
    native = _native_conditional_char(char, word, index)
    return loan if loan == native else ""


def _loanword_conditional_char(char: str, word: str, index: int) -> str:
    if char == "е":
        return _e_conversion(word, index, "RL")
    if char == "г":
        return _loanword_suffix_gk_conversion(char, word, index) or "g"
    if char == "к":
        return _loanword_suffix_gk_conversion(char, word, index) or "k"
    if char == "я":
        return _ya_conversion(word, index, "RL")
    if char in {"ү", "в"} and word[:index].endswith("циялә"):
        return "w"
    return {
        "в": "v",
        "ю": "yu",
        "у": "u",
        "ү": "ü",
    }.get(char, "")


def _loanword_suffix_gk_conversion(char: str, word: str, index: int) -> str:
    suffix = word[index:]
    prefix = word[:index]
    if char == "г" and word == "тревога":
        # The final -га belongs to the Russian noun.
        return "g"
    if suffix == "га" and prefix in SHORT_LOAN_DATIVE_STEMS:
        return "ğ"
    if char == "г" and suffix in {
        "га",
        "гә",
        "ларга",
        "ләргә",
    } and len(prefix) >= 5:
        return "ğ" if suffix in {"га", "ларга"} else "g"
    if suffix.startswith("гы") and prefix in REVIEWED_BACK_LOCATIVES:
        return "ğ"
    if suffix.startswith(("ган", "гач")) and prefix in REVIEWED_BACK_VERB_STEMS:
        return "ğ"
    if suffix.startswith("гы") and prefix + "к" in LOANS_WITH_LYQ_SUFFIX:
        return "ğ"
    if suffix == "гын" and word[:index + 1] in LOAN_STEMS_ENDING_IN_G:
        return "g"
    if char == "г" and suffix in {"ган", "гән", "гын", "ген"} and len(prefix) >= 5:
        return "ğ" if suffix in {"ган", "гын"} else "g"
    if char == "г" and suffix in {"гы", "ге"} and word.endswith(("лыгы", "леге")):
        stem = word[:-4]
        if len(stem) >= 4:
            return "ğ" if suffix == "гы" else "g"
    if char == "г" and index == len(word) - 2 and word.endswith(
        ("дагы", "дәге", "тагы", "тәге")
    ):
        stem = word[: -4]
        if len(stem) >= 5:
            return "ğ" if word.endswith(("дагы", "тагы")) else "g"
    if char == "к" and suffix == "ка":
        return "q" if prefix.casefold() in LOANWORD_FINAL_KA_SUFFIX_STEMS else "k"
    if char == "к" and suffix == "кә" and len(prefix) >= 5:
        if prefix.endswith("л"):
            return ""
        return "k"
    if char == "к" and index == len(word) - 1 and word.endswith(
        ("лык", "лек", "лыкка", "леккә", "лыгын", "леген")
    ):
        stem = word[: -3]
        if len(stem) >= 4:
            return "q" if word.endswith(("лык", "лыкка", "лыгын")) else "k"
    return ""


def _native_conditional_char(char: str, word: str, index: int) -> str:
    harmony = vowel_harmony_class(word)
    if char == "в":
        return "w"
    if char == "г":
        right_context = _right_vowel_context(word, index)
        if right_context == "front":
            return "g"
        if right_context == "back":
            return "ğ"
        context = _local_vowel_context(word, index)
        if context == "front":
            return "g"
        if context == "back":
            return "ğ"
        return "g" if harmony == "front_only" else "ğ" if harmony == "back_only" else ""
    if char == "к":
        if word[:index] in {"ия", "кәүҗия", "кәүжия", "һәфтия"}:
            return "k"
        suffix = word[index:]
        if suffix.startswith("кыч"):
            return "q"
        if suffix.startswith("кеч"):
            return "k"
        right_context = _right_vowel_context(word, index)
        if right_context == "front":
            return "k"
        if right_context == "back":
            return "q"
        context = _local_vowel_context(word, index)
        if context == "front":
            return "k"
        if context == "back":
            return "q"
        return "k" if harmony == "front_only" else "q" if harmony == "back_only" else ""
    if char == "у":
        if index > 0 and word[index - 1] in {"а", "ә", "я"}:
            return "w"
        return "u"
    if char == "ү":
        if index > 0 and word[index - 1] in {"а", "ә", "я"}:
            return "w"
        return "ü"
    if char == "я":
        return _ya_conversion(word, index, "N")
    if char == "ю":
        if word == "ю":
            return "yü"
        if index > 0 and word[index - 1] == "и":
            return "yü"
        context = _local_vowel_context(word, index)
        if context == "front":
            return "yü"
        if context == "back":
            return "yu"
        if harmony == "no_vowels":
            return "yu"
        return "yü" if harmony == "front_only" else "yu" if harmony == "back_only" else ""
    if char == "е":
        return _e_conversion(word, index, "N")
    return ""


def _ya_conversion(word: str, index: int, label: str) -> str:
    prefix = word[:index].replace("\xad", "")
    # Keep the draft's ädäbiyat pattern in the reviewed spelling variants.
    if prefix in {"әдәби", "одаби"}:
        return "ya"
    component_prefix = prefix.rsplit("-", 1)[-1]
    if (
        component_prefix in {"иде", "батаре", "ассамбле", "галантере"}
        or (component_prefix == "маки" and word.startswith("яж", index))
        or (component_prefix == "вила" and word.startswith("ят", index))
        or (not component_prefix and word.startswith("ящик", index))
    ):
        return "ya"
    if (
        component_prefix == "шәргы"
        or (component_prefix == "ө" and word.startswith("яз", index))
        or (component_prefix == "хы" and word.startswith("янәт", index))
        or (component_prefix == "кы" and word.startswith("яфәт", index))
        or (
            component_prefix in {"җина", "жина", "җәмгы", "шика", "вазгы", "вәзгы", "тәрәкъкы"}
            and word.startswith("ят", index)
        )
        or (not component_prefix and word.startswith("ямь", index))
    ):
        return "yä"
    previous = word[index - 1] if index > 0 else ""
    if previous == "и":
        # The retained typo ассоцияция uses ya in its first ия.
        if word[:index] == "ассоци" and word.startswith("яция", index):
            return "ya"
        if word.casefold().startswith((
            "әүлия", "приямк", "приямок", "риялы",
            "алияров", "андриян", "диятков", "кемиярви", "киприян",
            "киясов", "куприян", "руссиянов", "свияжск",
        )):
            return "ya"
        return "yä"
    if previous in {"ь", "ъ"}:
        return "ya"
    if label == "RL" and index > 0:
        return "ya"
    if index == 0:
        if word == "я" or word.startswith("яшь"):
            return "yä"

    context = _local_vowel_context(word, index)
    if context == "front":
        return "yä"
    if context == "back":
        return "ya"

    harmony = _vowel_harmony_without_index(word, index)
    if harmony == "front_only":
        return "yä"
    if harmony == "back_only":
        return "ya"
    if harmony == "no_vowels":
        return "ya"
    return ""


def _e_conversion(word: str, index: int, label: str) -> str:
    previous = word[index - 1] if index > 0 else ""
    if index >= 3 and word.startswith(PLAIN_E_LOAN_STEMS, index - 3):
        # The loan stem has adjacent vowels, including in joined compounds.
        return "e"
    if previous == "и":
        return "e"
    if previous == "ү":
        return "e"
    if previous in {"ь", "ъ"}:
        if label == "N" and previous == "ъ":
            return "ye"
        if label == "N" and word[index:].startswith("ел"):
            return "yı"
        return "ye"
    if label == "RL":
        if index == 0:
            return _initial_e_conversion(word, index)
        if previous == "ә" and index + 1 < len(word) and word[index + 1] == "в":
            return "ye"
        if previous == "у":
            return "e"
        if previous in BACK_VOWELS and index == len(word) - 1:
            return "yı"
        if previous in FRONT_VOWELS | BACK_VOWELS:
            return "ye"
        return "e"
    if index == 0:
        return _initial_e_conversion(word, index)
    if previous in FRONT_VOWELS | BACK_VOWELS:
        return _native_vowel_e_conversion(previous)
    return "e"


def _native_vowel_e_conversion(previous: str) -> str:
    return {
        "а": "yı",
        "о": "yı",
        "у": "yı",
        "ы": "yı",
        "ә": "ye",
        "ө": "ye",
    }.get(previous, "e")


def _initial_e_conversion(word: str, index: int) -> str:
    # Preserve the attested ерзя spelling, including as a hyphen component;
    # its я still receives the existing YA policy choice.
    if word.startswith("ерзя"):
        return "e"
    if word.startswith(("европ", "евраз", "епископ", "ефәк")):
        return "ye"
    harmony = _vowel_harmony_without_index(word, index)
    if harmony == "front_only":
        return "ye"
    if harmony in {"back_only", "no_vowels"}:
        return "yı"
    context = _local_vowel_context(word, index)
    if context == "front":
        return "ye"
    if context == "back":
        return "yı"
    return ""


def _vowel_harmony_without_index(word: str, index: int) -> str:
    front_vowels = FRONT_VOWELS | {"э"}
    back_vowels = BACK_VOWELS
    has_front = any(i != index and char in front_vowels for i, char in enumerate(word))
    has_back = any(i != index and char in back_vowels for i, char in enumerate(word))
    if has_front and has_back:
        return "mixed_front_back"
    if has_front:
        return "front_only"
    if has_back:
        return "back_only"
    return "no_vowels"


def _local_vowel_context(word: str, index: int) -> str:
    local_front_vowels = FRONT_VOWELS | {"э"}
    local_back_vowels = BACK_VOWELS | {"ю", "я"}
    for char in reversed(word[:index]):
        if char == "-":
            break
        if char in local_front_vowels:
            return "front"
        if char in local_back_vowels:
            return "back"
    for char in word[index + 1 :]:
        if char == "-":
            break
        if char in local_front_vowels:
            return "front"
        if char in local_back_vowels:
            return "back"
    return ""


def _right_vowel_context(word: str, index: int) -> str:
    next_char = word[index + 1] if index + 1 < len(word) else ""
    if next_char in FRONT_VOWELS | {"э"}:
        return "front"
    if next_char in BACK_VOWELS | {"я"}:
        return "back"
    return ""


def _deterministic_char(char: str) -> str:
    return {
        "а": "a",
        "ә": "ä",
        "о": "o",
        "ө": "ö",
        "ы": "ı",
        "э": "e",
        "и": "i",
        "б": "b",
        "җ": "c",
        "ч": "ç",
        "д": "d",
        "ф": "f",
        "һ": "h",
        "ж": "j",
        "л": "l",
        "м": "m",
        "н": "n",
        "ң": "ñ",
        "п": "p",
        "р": "r",
        "с": "s",
        "ш": "ş",
        "т": "t",
        "х": "x",
        "й": "y",
        "з": "z",
        "ё": "yo",
        "щ": "şç",
        "ь": "",
        "ъ": "",
    }.get(char, "")


def _best_effort_unknown(word: str) -> str:
    return "".join(_char_conversion(char, word, index, "U") for index, char in enumerate(word))


def _is_clean_zamanalif(value: str | None) -> bool:
    if not value:
        return False
    value = normalize_zamanalif_apostrophes(value)
    return all(char in ALLOWED_ZAMANALIF for char in value)


def ensure_review_state_schema(conn: sqlite3.Connection) -> None:
    """Create SQLite tables used by word-review export and import."""
    conn.execute("drop table if exists exported_words")
    conn.execute(
        """
        create table if not exists reviewed_words (
            normalized_word text primary key,
            zamanalif_dsl text not null,
            origin text not null check(origin in ('N', 'RL', 'U')),
            updated_at text not null
        )
        """
    )
    conn.execute(
        """
        create table if not exists reviewed_word_derivations (
            normalized_word text primary key,
            source_word text not null,
            lemma text not null,
            part_of_speech text not null,
            analyzer_revision text not null,
            created_at text not null,
            foreign key(normalized_word) references reviewed_words(normalized_word),
            foreign key(source_word) references reviewed_words(normalized_word)
        )
        """
    )
    conn.execute(
        """
        create table if not exists reviewed_word_variants (
            normalized_word text not null,
            position integer not null,
            zamanalif text not null,
            policies_json text not null,
            updated_at text not null,
            primary key(normalized_word, position),
            foreign key(normalized_word) references reviewed_words(normalized_word)
        )
        """
    )
    conn.execute(
        """
        create table if not exists reviewed_word_compound_derivations (
            normalized_word text primary key,
            components_json text not null,
            analyzer_revision text not null,
            created_at text not null,
            foreign key(normalized_word) references reviewed_words(normalized_word)
                on delete cascade
        )
        """
    )


def _report(
    *,
    total_sentences: int,
    total_tokens: int,
    unique_word_forms: int,
    exported: list[WordStats],
    mixed_harmony_n_skipped: int,
    reviewed_words_skipped: int,
    homonym_occurrences_skipped: int,
    homonym_words_skipped: int,
    decision_counts: Counter[str],
) -> dict[str, Any]:
    conditional_counts = Counter()
    dsl_rule_occurrence_count = 0
    for entry in exported:
        conditional_counts.update(entry.conditional_letters)
        result = conversion_result_for_annotation(entry.normalized, entry.label)
        if result is not None:
            dsl_rule_occurrence_count += len(result.rule_ids)
    return {
        "total_input_sentences": total_sentences,
        "total_tokens": total_tokens,
        "unique_word_forms": unique_word_forms,
        "exported_word_count": len(exported),
        "count_by_conditional_letter": dict(sorted(conditional_counts.items())),
        "rl_exported_word_count": sum(entry.label == "RL" for entry in exported),
        "u_exported_word_count": sum(entry.label == "U" for entry in exported),
        "mixed_harmony_n_word_skipped_count": mixed_harmony_n_skipped,
        "reviewed_words_skipped_count": reviewed_words_skipped,
        "homonym_occurrences_skipped_count": homonym_occurrences_skipped,
        "homonym_words_deferred_count": homonym_words_skipped,
        "origin_independent_word_count": decision_counts["origin_independent"],
        "origin_dependent_word_count": decision_counts["origin_dependent"],
        "unconvertible_word_count": decision_counts["unconvertible"],
        "dsl_rule_occurrence_count": dsl_rule_occurrence_count,
        "top_50_exported_words_by_frequency": [
            {"word": entry.normalized, "frequency": entry.frequency}
            for entry in sorted(exported, key=lambda item: (-item.frequency, item.normalized))[:50]
        ],
    }


def _ordered_project_keys(projects: dict[str, list[dict[str, Any]]]) -> list[str]:
    priority = [
        "contextual_homonym",
        "complex_multi_rule",
        *(_project_key_for_rule(rule_id) for rule_id in ACTIVE_RULES),
        "catchall",
    ]
    known = [key for key in priority if key in projects]
    unknown = sorted(key for key in projects if key not in set(priority))
    return known + unknown


def _project_key_for_rule(rule_id: str) -> str:
    return rule_id.lower()


def project_title_for_key(project_key: str) -> str:
    if project_key == "contextual_homonym":
        return "Contextual homonyms"
    if project_key == "complex_multi_rule":
        return "Complex multi-rule words"
    if project_key == "catchall":
        return "Catchall word review"
    return project_key.upper().replace("_", " ")


def dictionary_project_keys() -> set[str]:
    """Return active keys plus legacy keys accepted by backup import."""
    return {
        "complex_multi_rule",
        *(_project_key_for_rule(rule_id) for rule_id in ACTIVE_RULES),
        LEGACY_E_GLIDE_PROJECT_KEY,
        *LEGACY_STEM_PROJECT_PREFIXES,
        "catchall",
    }


def _project_report(
    project_key: str,
    tasks: list[dict[str, Any]],
    words: list[str],
    *,
    covered_word_count: int,
) -> dict[str, Any]:
    rule_counts: Counter[str] = Counter()
    for task, word in zip(tasks, words, strict=True):
        rule_counts.update(
            classify_project(word, task["data"]["gemini_origin"])["dsl_rules"]
        )
    return {
        "project_key": project_key,
        "project_title": project_title_for_key(project_key),
        "exported_word_count": len(tasks),
        "covered_word_count": covered_word_count,
        "dsl_rule_counts": dict(sorted(rule_counts.items())),
        "exported_words": words,
    }


def _split_report(
    result: ExportResult,
    projects: dict[str, ExportResult],
    *,
    covered_word_count: int,
    analyzer_revision: str,
) -> dict[str, Any]:
    return {
        "exported_word_count": sum(len(project.tasks) for project in projects.values()),
        "covered_word_count": covered_word_count,
        "morphology_analyzer_revision": analyzer_revision,
        "project_count": len(projects),
        "projects": [
            {
                "project_key": key,
                "project_title": project.report["project_title"],
                "exported_word_count": len(project.tasks),
                "covered_word_count": project.report["covered_word_count"],
            }
            for key, project in projects.items()
        ],
        "base_report": result.report,
    }


def _guess_hyphen_part_label(part: str, parent_label: str) -> str:
    folded = part.casefold()
    if parent_label == "RL" and folded.startswith(BORROWED_COMPOUND_STEMS):
        return "RL"
    if folded in TATAR_COMPOUND_FORMS or any(char in TATAR_SPECIFIC_PART_LETTERS for char in folded):
        return "N"
    return parent_label
