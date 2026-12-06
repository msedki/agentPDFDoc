"""Explicit source point conditions shared by obligations and literal scopes.

This is the existing bounded point grammar, with exact Decimal unit conversion.
Ranges and unknown symbols are not inferred as scalar test points.
"""

import re
from decimal import Decimal, localcontext

from .deterministic_calculations import (
    NUMBER_PATTERN,
    UNIT_PATTERN,
    UNITS,
    CalculationRefusal,
    decimal_text,
    parse_quantity,
)

SYMBOL = r"[A-Za-z][A-Za-z0-9_+−-]{0,15}"
# A named quantity is one condition variable, not its final word alone.
# Keep the bounded nominal phrase intact so input/output, min/max and
# coordinated alternatives cannot silently become the same variable.
NOMINAL_QUANTITY = (
    r"(?:voltages?|tensions?|currents?|courants?|temp[eé]ratures?|times?|temps|dur[eé]es?|"
    r"powers?|puissances?|frequenc(?:y|ies)|fr[eé]quences?|resistances?|r[eé]sistances?|"
    r"pressures?|pressions?|lengths?|longueurs?|capacitances?|capacit[eé]s?)")
NOMINAL_MODIFIER = (
    r"(?:input|output|supply|bus|shunt|common[ -]mode|quiescent|leakage|ambient|junction|"
    r"storage|conversion|start[ -]?up|erase|read|nominal\w*|typical|operating|recommended|"
    r"absolute|minimum|min\.?|maximum|max\.?|entr[eé]e|sortie|alimentation|repos|fuite|"
    r"ambiante?|jonction|stockage|d[eé]marrage|effacement|lecture|typique\w*|"
    r"fonctionnement|recommand[eé]\w*|absolu\w*|minimal\w*|maximal\w*)")
NOMINAL_LABEL = re.compile(
    rf"(?i:(?:(?:the|le|la|les|un|une)\s+)?(?:"
    rf"(?:{NOMINAL_MODIFIER}\s+(?:(?:and|or|et|ou)\s+)?){{1,4}}{NOMINAL_QUANTITY}"
    rf"|{NOMINAL_QUANTITY}(?:\s+(?:(?:de|du|des|d['’])\s*)?{NOMINAL_MODIFIER}){{1,4}}))")
POINT_SYMBOL = rf"(?:{NOMINAL_LABEL.pattern}|{SYMBOL})"
LITERAL_NAME_WORD = re.compile(r"[^\W\d_][\w'’+−-]*")
NAME_OPERATOR = re.compile(
    r"\b(?:and|or|et|ou|but|mais|not|never|ne|pas|non|without|sans|unless|except|sauf|"
    r"if|si|when|lorsque|quand|is|are|was|were|be|has|have|had|est|sont|sera|seront|"
    r"must|may|can|shall|will|only|uniquement|seulement)\b", re.IGNORECASE)

CONDITION_MEASURE = re.compile(
    rf"(?<!\w)(?:(?i:at|à|a|when|for|pour|sous)\s+"
    rf"(?:(?P<prefixed_symbol>{POINT_SYMBOL})\s*=\s*)?"
    rf"|(?P<symbol>{POINT_SYMBOL})\s*=\s*)"
    rf"(?:(?P<alias>[A-Za-z][A-Za-z0-9_+−-]{{0,15}})\s*=\s*)?"
    rf"(?P<value>{NUMBER_PATTERN})\s*(?P<unit>{UNIT_PATTERN})(?![\w/])")
# Nominal exclusions and direct exception words share one grammar. The
# caller keeps their exact source offsets; spelling normalization is not an
# offset conversion and no component, quantity or value is inferred here.
EXCEPTION_INTRODUCER = (
    r"(?:unless|except(?:\s+(?:at|when|if|for))?|sauf(?:\s+(?:[àa]|si|quand|lorsque))?|"
    r"[àa]\s+l['’]\s*(?:exception|exclusion)\s+de|"
    r"exception\s+faite\s+de|"
    r"with\s+(?:the\s+)?exception\s+of)")
EXCEPTION_CONTINUATION = re.compile(r"^\s*" + EXCEPTION_INTRODUCER + r"\b", re.IGNORECASE)
EXCLUDED_POINT_OPERATOR = (
    r"(?:" + EXCEPTION_INTRODUCER + r"|without|sans(?:\s+que)?|"
    r"not(?:\s+(?:at|when|for))?|pas(?:\s+[àa])?)")
EXCLUDED_POINT_PREFIX = re.compile(r"\b" + EXCLUDED_POINT_OPERATOR + r"\s*$", re.IGNORECASE)
POINT_COORDINATION = re.compile(r"\s*(?:\)|\])?\s*(?:,|and|or|et|ou)\s*(?:\(|\[)?\s*", re.IGNORECASE)
POINT_NAME_MARKER = re.compile(
    r"(?<!\w)(?:(?P<excluded>" + EXCLUDED_POINT_OPERATOR
    + r")|(?P<positive>at|à|a|when|for|pour|sous|if|si|lorsque|quand))\s+", re.IGNORECASE)
POINT_NAME_BOUNDARY = re.compile(r"(?<!\d)[.,]|[.,](?!\d)|[;:!?\n()\[\]{}]")


def point_is_excluded(text: str, start: int) -> bool:
    """A directly excluded point is not an asserted test condition.

    ``not established at TA = 25 °C`` still exposes its point: the negation
    belongs to the predicate, and literal scope checks need that location.
    ``unless otherwise noted`` is not interpreted as an excluded numeric point.
    """
    cursor = start
    words: list[str] = []
    # Four bounded tokens cover the longest operator. An elision is one
    # token; punctuation outside these tokens stops the scan. Whitespace
    # is skipped locally, without rescanning the preceding document.
    for index in range(4):
        while cursor and text[cursor - 1].isspace():
            cursor -= 1
        if index == 0 and cursor and text[cursor - 1] in "([":
            cursor -= 1
            while cursor and text[cursor - 1].isspace():
                cursor -= 1
        end = cursor
        while cursor and (text[cursor - 1].isalpha() or text[cursor - 1] in "'’") and end - cursor <= 16:
            cursor -= 1
        if cursor == end or end - cursor > 16:
            break
        words.insert(0, text[cursor:end])
        if EXCLUDED_POINT_PREFIX.fullmatch(" ".join(words)) is not None:
            return True
        if cursor and not text[cursor - 1].isspace():
            break
    return False


def _point_name_scope(text, match, previous_end):
    """Keep the entire literal name between explicit syntactic boundaries.

    Each segment is scanned only since the previous point, never again from
    the start of the document. No adjective vocabulary or word-count cutoff
    can turn a long name into its final word. Verbs and logical operators do
    not establish a variable name and remain an explicit grammar limitation.
    """
    group = "prefixed_symbol" if match["prefixed_symbol"] else "symbol"
    if not match[group]:
        return match.start(), None, True
    name_end = match.end(group)
    segment_start = previous_end or 0
    boundary_end = max((boundary.end() for boundary in POINT_NAME_BOUNDARY.finditer(
        text, segment_start, match.start())), default=segment_start)
    if previous_end is not None:
        coordination = POINT_COORDINATION.match(text, previous_end, match.start())
        if coordination:
            boundary_end = max(boundary_end, coordination.end())
    markers = list(POINT_NAME_MARKER.finditer(text, boundary_end, name_end))
    positive = [marker for marker in markers if marker["positive"]]
    strong = [marker for marker in positive if marker["positive"].casefold() not in {"for", "pour"}]
    candidates = strong or positive or markers
    marker = candidates[0] if candidates else None
    name_start = marker.end() if marker else boundary_end
    while name_start < name_end and text[name_start].isspace():
        name_start += 1
    symbol = text[name_start:name_end]
    start = marker.start() if marker and marker["positive"] else min(match.start(), name_start)
    supported = bool(symbol and not NAME_OPERATOR.search(symbol)
                     and (NOMINAL_LABEL.fullmatch(symbol)
                          or all(LITERAL_NAME_WORD.fullmatch(word) for word in symbol.split())))
    return start, symbol, supported


def _scoped_conditions(text: str):
    previous_end, previous_excluded = None, False
    for match in CONDITION_MEASURE.finditer(text):
        start, symbol, supported = _point_name_scope(text, match, previous_end)
        # The full-name boundary exposes the governing operator to the one
        # exclusion predicate; name parsing does not classify polarity again.
        excluded = point_is_excluded(text, start)
        if (previous_excluded
                and POINT_COORDINATION.fullmatch(text[previous_end:start]) is not None):
            excluded = True
        yield match, excluded, start, symbol, supported
        previous_end, previous_excluded = match.end(), excluded


def has_excluded_point_condition(text: str) -> bool:
    return any(excluded for _, excluded, _, _, _ in _scoped_conditions(text))


def unsupported_point_conditions(text):
    """Expose exact spans whose names the closed point grammar cannot prove.

    These spans are diagnostics and scope guards only. They must not become
    numeric evidence, silently disappear from a question, or establish that
    a subsequent restriction concerns a different point.
    """
    return [{"text": text[start:match.end()], "start": start, "end": match.end(), "excluded": excluded}
            for match, excluded, start, _, supported in _scoped_conditions(text) if not supported]


def condition_measures(text, *, excluded=False):
    """Recognize explicit point conditions without guessing a variable name.

    ``at 25 °C`` is a temperature condition; it is not silently called ambient
    temperature. ``TJ = 25 °C`` keeps TJ distinct from TA. Unit conversion for
    matching uses the same checked Decimal registry as answer calculations.
    """
    measures = []
    for match, point_excluded, start, symbol, supported in _scoped_conditions(text):
        if not supported or point_excluded != excluded:
            continue
        if re.match(rf"\s*(?:(?i:to|a|à)|[-–—])\s*{NUMBER_PATTERN}", text[match.end():]):
            continue  # a range endpoint is not a separately asserted point
        try:
            value, unit = parse_quantity(match["value"] + " " + match["unit"])
        except CalculationRefusal:
            continue
        dimension, scale, offset = UNITS[unit]
        with localcontext() as context:
            context.prec = 96
            base = decimal_text(value * Decimal(scale) + Decimal(offset))
        if symbol and NOMINAL_LABEL.fullmatch(symbol):
            # Natural labels ignore case and spacing; technical symbols keep
            # their existing case-sensitive identity and explicit aliases.
            symbol = " ".join(symbol.casefold().replace("’", "'").split())
            symbol = re.sub(r"^(?:the|le|la|les|un|une)\s+", "", symbol)
        elif symbol:
            # An opaque name may contain case-sensitive technical symbols.
            # Keep every literal token, including its case; only spacing folds.
            symbol = " ".join(symbol.split())
        measures.append({"quantity": dimension, "symbol": symbol.replace("−", "-") if symbol else None,
                         "aliases": [match["alias"].replace("−", "-")] if match["alias"] else [],
                         "value": base, "text": text[start:match.end()], "start": start, "end": match.end()})
    return measures
