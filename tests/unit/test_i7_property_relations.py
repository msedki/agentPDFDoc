"""Development checks for property-local admission and unchanged literal evidence.

The catalogue, admission, renderer and support verification are real. The
existing character tokenizer is a unit double; no retrieval, extraction or
native generator is qualified by this file. These cases are not the I7 final.
"""

import copy

import pytest
from test_enhanced_answers import catalogue, excerpt, render

from services.api import point_conditions
from services.api.literal_evidence import proof_envelope
from services.api.point_conditions import condition_measures

PROPERTY_CASES = [
    pytest.param(
        "voltage", ("input", "output"),
        ("What is the input voltage of AX920?", "What is the output voltage of AX920?"),
        "The input voltage of AX920 is 4.1 V and the output voltage of AX920 is 8.3 V.",
        ("4.1", "8.3"), id="voltage-en",
    ),
    pytest.param(
        "voltage", ("input", "output"),
        ("Quelle est la tension d’entrée du AX920 ?", "Quelle est la tension de sortie du AX920 ?"),
        "La tension d’entrée du AX920 est de 4.1 V et la tension de sortie du AX920 est de 8.3 V.",
        ("4.1", "8.3"), id="voltage-fr",
    ),
    pytest.param(
        "current", ("input", "output"),
        ("What is the input current of AX920?", "What is the output current of AX920?"),
        "The input current of AX920 is 7 mA and the output current of AX920 is 19 mA.",
        ("7", "19"), id="current-en",
    ),
    pytest.param(
        "current", ("input", "output"),
        ("Quel est le courant d’entrée du AX920 ?", "Quel est le courant de sortie du AX920 ?"),
        "Le courant d’entrée du AX920 est de 7 mA et le courant de sortie du AX920 est de 19 mA.",
        ("7", "19"), id="current-fr",
    ),
    pytest.param(
        "temperature", ("ambient", "junction"),
        ("What is the ambient temperature of AX920?", "What is the junction temperature of AX920?"),
        "The ambient temperature of AX920 is 31 °C and the junction temperature of AX920 is 57 °C.",
        ("31", "57"), id="temperature-en",
    ),
    pytest.param(
        "temperature", ("ambient", "junction"),
        ("Quelle est la température ambiante du AX920 ?", "Quelle est la température de jonction du AX920 ?"),
        "La température ambiante du AX920 est de 31 °C et la température de jonction du AX920 est de 57 °C.",
        ("31", "57"), id="temperature-fr",
    ),
    pytest.param(
        "time", ("startup", "conversion"),
        ("What is the startup time of AX920?", "What is the conversion time of AX920?"),
        "The startup time of AX920 is 3 ms and the conversion time of AX920 is 9 ms.",
        ("3", "9"), id="time-en",
    ),
    pytest.param(
        "time", ("startup", "conversion"),
        ("Quel est le temps de démarrage du AX920 ?", "Quel est le temps de conversion du AX920 ?"),
        "Le temps de démarrage du AX920 est de 3 ms et le temps de conversion du AX920 est de 9 ms.",
        ("3", "9"), id="time-fr",
    ),
]


@pytest.mark.parametrize(("quantity", "properties", "questions", "text", "values"), PROPERTY_CASES)
@pytest.mark.parametrize("requested", [0, 1])
def test_only_the_requested_relation_is_admitted_without_shortening_its_quote(
        quantity, properties, questions, text, values, requested):
    references = [excerpt("R001", text)]
    original = copy.deepcopy(references)
    cat = catalogue(questions[requested], references)
    before = cat.assess()
    result = render(cat, ["R001"])
    for assessment in (before, result["answer_contract"]):
        assert assessment["status"] == "covered"
        fact, = assessment["matched_relations"]
        assert (fact["quantity"], fact["property"], fact["values"]) == (
            quantity, properties[requested], [values[requested]])
        assert fact["quote"] == text[fact["source_start"]:fact["source_end"]] == text
        assert fact["reference_ids"] == ["R001"]
        assert fact["source_ids"] == ["S001"]
    assert text in result["text"]
    assert result["citation_spans"]
    assert result["support_validation"]["status"] == "passed"
    assert references == original


@pytest.mark.parametrize("question", [
    "What are the voltages of AX920?",
    "Quelles sont les tensions du AX920 ?",
    "What are the input and output voltages of AX920?",
    "Quelles sont les tensions d’entrée et de sortie du AX920 ?",
    "What are the output and input voltages of AX920?",
    "Quelles sont les tensions de sortie et d’entrée du AX920 ?",
])
def test_generic_and_explicit_multiple_property_questions_keep_their_facts(question):
    text = "The input voltage of AX920 is 4.1 V and the output voltage of AX920 is 8.3 V."
    cat = catalogue(question, [excerpt("R001", text)])
    result = render(cat, ["R001"])
    assert result["answer_contract"]["status"] == "covered"
    assert {(fact["property"], tuple(fact["values"])) for fact in result["answer_contract"]["matched_relations"]} == {
        ("input", ("4.1",)), ("output", ("8.3",)),
    }
    assert text in result["text"]
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize("question", [
    "What are the input voltage and output current of AX920?",
    "What are the output current and input voltage of AX920?",
    "Quels sont la tension d’entrée et le courant de sortie du AX920 ?",
    "Quels sont le courant de sortie et la tension d’entrée du AX920 ?",
])
def test_compound_questions_bind_properties_to_their_own_quantities(question):
    voltage = "The input voltage of AX920 is 4.1 V and the output voltage of AX920 is 8.3 V."
    current = "The input current of AX920 is 7 mA and the output current of AX920 is 19 mA."
    cat = catalogue(question, [excerpt("R001", voltage + " " + current)])
    assert cat.contract.kind == "composite"
    result = render(cat, ["R001"])
    assert result["answer_contract"]["status"] == "covered"
    assert {(fact["quantity"], fact["property"], tuple(fact["values"]))
            for fact in result["answer_contract"]["matched_relations"]} == {
        ("voltage", "input", ("4.1",)), ("current", "output", ("19",)),
    }
    assert voltage in result["text"] and current in result["text"]
    assert result["support_validation"]["status"] == "passed"


def test_a_generic_component_is_not_restricted_by_another_components_property():
    text = ("The input voltage of AX920 is 4.1 V and the output voltage of AX920 is 8.3 V. "
            "The input current of AX920 is 7 mA and the output current of AX920 is 19 mA.")
    result = render(catalogue("What are the input voltage and the currents of AX920?", [excerpt("R001", text)]), ["R001"])
    assert result["answer_contract"]["status"] == "covered"
    assert {(fact["quantity"], fact["property"]) for fact in result["answer_contract"]["matched_relations"]} == {
        ("voltage", "input"), ("current", "input"), ("current", "output"),
    }
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize("text", [
    "The output voltage of AX920 is 8.3 V.",
    "The voltage of AX920 is 8.3 V.",
    "The input or output voltage of AX920 is 8.3 V.",
])
def test_a_missing_or_ambiguous_requested_property_never_promotes_another_value(text):
    references = [excerpt("R001", text)]
    original = copy.deepcopy(references)
    cat = catalogue("What is the input voltage of AX920?", references)
    for assessment in (cat.assess(), render(cat, ["R001"])["answer_contract"]):
        assert assessment["status"] != "covered"
        assert not assessment["matched_relations"]
        assert not assessment["comparisons"]
        assert any(item["property"] == "input" and not item["covered"] for item in assessment["obligations"])
    assert references == original


@pytest.mark.parametrize(("question", "text"), [
    ("What is the input voltage of AX920?",
     "The input voltage of AX920 is not 4.1 V and the output voltage of AX920 is 8.3 V."),
    ("Quelle est la tension d’entrée du AX920 ?",
     "La tension d’entrée du AX920 n’est pas de 4.1 V et la tension de sortie du AX920 est de 8.3 V."),
])
def test_a_denied_requested_property_stays_a_cited_limit(question, text):
    result = render(catalogue(question, [excerpt("R001", text)]), ["R001"])
    assessment = result["answer_contract"]
    assert assessment["status"] == "partial"
    assert not assessment["matched_relations"]
    denied, = assessment["rejected_relations"]
    assert denied["property"] == "input"
    assert "source_assertion_negated" in denied["reasons"]
    assert denied["quote"] == text == text[denied["source_start"]:denied["source_end"]]
    assert text in result["text"] and result["citation_spans"]
    assert result["support_validation"]["status"] == "passed"


def test_unrequested_values_do_not_enter_a_comparison_or_change_its_verdict():
    texts = [
        "The nominal input voltage of AX920 is 4.1 V and the nominal output voltage of AX920 is 8.3 V.",
        "The nominal input voltage of AX921 is 4.1 V and the nominal output voltage of AX921 is 12 V.",
    ]
    cat = catalogue("Compare the nominal input voltages of AX920 and AX921.", [
        excerpt("R001", texts[0], document="first"), excerpt("R002", texts[1], document="second"),
    ], mode="comparison")
    result = render(cat, ["R001", "R002"], required_documents=["first", "second"])
    assessment = result["answer_contract"]
    assert assessment["status"] == "covered"
    assert len(assessment["matched_relations"]) == 2
    assert all(fact["property"] == "input" for fact in assessment["matched_relations"])
    comparison, = assessment["comparisons"]
    assert comparison["property"] == "input" and comparison["status"] == "equal"
    assert all(text in result["text"] for text in texts)
    assert result["support_validation"]["status"] == "passed"


def test_the_filter_preserves_conflicting_values_of_the_requested_property():
    references = [
        excerpt("R001", "The input voltage of AX920 is 4.1 V and the output voltage of AX920 is 8.3 V."),
        excerpt("R002", "The input voltage of AX920 is 5.2 V and the output voltage of AX920 is 8.3 V."),
    ]
    result = render(catalogue("What is the input voltage of AX920?", references), ["R001"])
    assessment = result["answer_contract"]
    assert assessment["status"] == "conflict"
    assert {(fact["property"], tuple(fact["values"])) for fact in assessment["matched_relations"]} == {
        ("input", ("4.1",)), ("input", ("5.2",)),
    }
    assert set(assessment["required_reference_ids"]) == {"R001", "R002"}
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize(("question", "condition", "french"), [
    ("What is the input voltage of AX920 at output current = 17 mA?", "at output current = 17 mA", False),
    ("At output current = 17 mA, what is the input voltage of AX920?", "at output current = 17 mA", False),
    ("What is the input voltage of AX920 when the output is enabled?", "when the output is enabled", False),
    ("When the output is enabled, what is the input voltage of AX920?", "when the output is enabled", False),
    ("Quelle est la tension d’entrée du AX920 lorsque la sortie est activée ?", "lorsque la sortie est activée", True),
    ("Lorsque la sortie est activée, quelle est la tension d’entrée du AX920 ?", "lorsque la sortie est activée", True),
])
def test_a_condition_descriptor_does_not_become_a_requested_property(question, condition, french):
    clauses = ([f"La tension d’entrée du AX920 est de 4.1 V {condition}.",
                f"La tension de sortie du AX920 est de 8.3 V {condition}."] if french else
               [f"The input voltage of AX920 is 4.1 V {condition}.",
                f"The output voltage of AX920 is 8.3 V {condition}."])
    cat = catalogue(question, [excerpt("R001", " ".join(clauses))])
    assert cat.contract.requested_properties == ["input"]
    result = render(cat, ["R001"])
    for assessment in (cat.assess(), result["answer_contract"]):
        assert assessment["status"] == "covered"
        fact, = assessment["matched_relations"]
        assert (fact["quantity"], fact["property"], fact["values"]) == ("voltage", "input", ["4.1"])
        assert condition in fact["condition"]
    assert clauses[0] in result["text"]
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize("question", [
    "What are the voltages of AX920 when the output is enabled?",
    "Quelles sont les tensions du AX920 lorsque la sortie est activée ?",
])
def test_a_generic_request_stays_generic_when_a_condition_names_an_output(question):
    condition = "lorsque la sortie est activée" if question.startswith("Quelles") else "when the output is enabled"
    text = (f"The input voltage of AX920 is 4.1 V {condition}. "
            f"The output voltage of AX920 is 8.3 V {condition}.")
    cat = catalogue(question, [excerpt("R001", text)])
    assert cat.contract.requested_properties == []
    result = render(cat, ["R001"])
    assert result["answer_contract"]["status"] == "covered"
    assert {fact["property"] for fact in result["answer_contract"]["matched_relations"]} == {"input", "output"}
    assert result["support_validation"]["status"] == "passed"


def test_compound_component_does_not_borrow_its_conditions_property():
    text = ("The input voltage of AX920 is 4.1 V. "
            "The input current of AX920 is 7 mA when the input is enabled. "
            "The output current of AX920 is 19 mA when the input is enabled.")
    cat = catalogue("What are the input voltage and output current of AX920 when the input is enabled?",
                    [excerpt("R001", text)])
    assert [(part.quantity, part.requested_properties) for part in cat.contract.components] == [
        ("voltage", ["input"]), ("current", ["output"]),
    ]
    result = render(cat, ["R001"])
    assert {(fact["quantity"], fact["property"]) for fact in result["answer_contract"]["matched_relations"]} == {
        ("voltage", "input"), ("current", "output"),
    }
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize("requested", ["input", "output"])
@pytest.mark.parametrize("source", ["input", "output", ""])
@pytest.mark.parametrize("leading", [False, True])
def test_condition_names_cannot_collapse_distinct_input_and_output_currents(requested, source, leading):
    condition = f"at {requested} current = 17 mA"
    question = (f"At {requested} current = 17 mA, what is the input voltage of AX920?" if leading else
                f"What is the input voltage of AX920 {condition}?")
    source_condition = f"at {source + ' ' if source else ''}current = 17 mA"
    text = (f"At {source + ' ' if source else ''}current = 17 mA, the input voltage of AX920 is 4.1 V." if leading else
            f"The input voltage of AX920 is 4.1 V {source_condition}.")
    cat = catalogue(question, [excerpt("R001", text)])
    result = render(cat, ["R001"])
    for assessment in (cat.assess(), result["answer_contract"]):
        assert (assessment["status"] == "covered") is (requested == source)
        assert bool(assessment["matched_relations"]) is (requested == source)
        if requested != source:
            assert any("requested_condition_not_established" in fact["reasons"] for fact in assessment["rejected_relations"])
    assert text in result["text"]
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize(("requested", "source", "covered"), [
    ("maximum current", "minimum current", False),
    ("minimum current", "maximum current", False),
    ("maximum current", "maximum current", True),
    ("minimum current", "minimum current", True),
])
def test_the_bound_in_a_condition_is_part_of_its_identity(requested, source, covered):
    question = f"What is the maximum input voltage of AX920 at {requested} = 17 mA?"
    text = f"The maximum input voltage of AX920 is 4.1 V at {source} = 17 mA."
    result = render(catalogue(question, [excerpt("R001", text)]), ["R001"])
    assert (result["answer_contract"]["status"] == "covered") is covered
    assert bool(result["answer_contract"]["matched_relations"]) is covered
    assert text in result["text"]
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize("name", ["output current", "courant de sortie"])
@pytest.mark.parametrize("exclusion", ["unless", "except at", "à l’exception de"])
def test_a_qualified_numeric_condition_keeps_its_exclusion(name, exclusion):
    text = f"The input voltage of AX920 is 4.1 V {exclusion} {name} = 17 mA."
    cat = catalogue(f"What is the input voltage of AX920 at {name} = 17 mA?", [excerpt("R001", text)])
    result = render(cat, ["R001"])
    assert not condition_measures(text)
    point, = condition_measures(text, excluded=True)
    assert text[point["start"]:point["end"]] == point["text"]
    assert point["symbol"] == name
    assert result["answer_contract"]["status"] != "covered"
    assert not result["answer_contract"]["matched_relations"]
    assert text in result["text"]
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize(("raw", "symbol"), [
    ("at output current = 17 mA", "output current"),
    ("at Output Current = 17 mA", "output current"),
    ("à courant de sortie = 17 mA", "courant de sortie"),
    ("à Courant De Sortie = 17 mA", "courant de sortie"),
    ("at maximum current = 17 mA", "maximum current"),
    ("at max. current = 17 mA", "max. current"),
    ("at min. current = 17 mA", "min. current"),
    ("at nominal input voltage = 4.1 V", "nominal input voltage"),
])
def test_nominal_condition_names_preserve_their_complete_literal_span(raw, symbol):
    text = f"Qualification: {raw}."
    point, = condition_measures(text)
    assert point["symbol"] == symbol
    assert text[point["start"]:point["end"]] == point["text"] == raw


def test_symbolic_point_aliases_keep_case_and_exact_offsets():
    text = "At VDD = VS = 4.1 V and at Iout = 17 mA."
    points = condition_measures(text)
    assert [point["symbol"] for point in points] == ["VDD", "Iout"]
    assert points[0]["aliases"] == ["VS"]
    assert points[1]["aliases"] == []
    assert all(text[point["start"]:point["end"]] == point["text"] for point in points)


@pytest.mark.parametrize(("requested", "source", "covered"), [
    ("peak output current", "average output current", False),
    ("average output current", "peak output current", False),
    ("positive output current", "negative output current", False),
    ("output current under load", "output current without load", False),
    ("peak output current", "peak output current", True),
    ("peak Iout", "peak Iout", True),
    ("peak Iout", "peak iout", False),
    ("one two three four five six seven eight output current", "one two three four five six seven eight output current", True),
])
@pytest.mark.parametrize("leading", [False, True])
def test_a_literal_condition_name_is_compared_whole_without_an_adjective_vocabulary(requested, source, covered, leading):
    question = (f"At {requested} = 17 mA, what is the input voltage of AX920?" if leading else
                f"What is the input voltage of AX920 at {requested} = 17 mA?")
    text = (f"At {source} = 17 mA, the input voltage of AX920 is 4.1 V." if leading else
            f"The input voltage of AX920 is 4.1 V at {source} = 17 mA.")
    cat = catalogue(question, [excerpt("R001", text)])
    result = render(cat, ["R001"])
    for assessment in (cat.assess(), result["answer_contract"]):
        assert (assessment["status"] == "covered") is covered
        assert bool(assessment["matched_relations"]) is covered
    assert text in result["text"] and result["citation_spans"]
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize("source_name", ["peak output current", "negative output current", "output current under load"])
def test_a_supported_question_cannot_drop_unknown_qualifiers_from_a_source_condition(source_name):
    question = "What is the input voltage of AX920 at output current = 17 mA?"
    text = f"The input voltage of AX920 is 4.1 V at {source_name} = 17 mA."
    result = render(catalogue(question, [excerpt("R001", text)]), ["R001"])
    assert result["answer_contract"]["status"] != "covered"
    assert not result["answer_contract"]["matched_relations"]
    assert text in result["text"] and result["citation_spans"]
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize("name", ["peak output current", "positive output current", "output current under load", "peak Iout"])
def test_a_literal_point_name_keeps_every_word_and_the_original_offsets(name):
    text = f"at {name} = 17 mA"
    point, = condition_measures(text)
    assert point["symbol"] == name
    assert text[point["start"]:point["end"]] == point["text"] == text


@pytest.mark.parametrize("operator", ["not at", "except at", "unless", "à l’exception de"])
def test_an_unknown_nominal_prefix_cannot_strip_a_point_exclusion(operator):
    text = f"The input voltage of AX920 is 4.1 V {operator} peak output current = 17 mA."
    assert condition_measures(text) == []
    result = render(catalogue("What is the input voltage of AX920 at output current = 17 mA?",
                              [excerpt("R001", text)]), ["R001"])
    assert result["answer_contract"]["status"] != "covered"
    assert not result["answer_contract"]["matched_relations"]
    assert text in result["text"] and result["citation_spans"]
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize(("second_name", "disjoint"), [("average output current", False), ("peak output current", True)])
def test_a_literal_point_name_proves_disjointness_only_for_a_different_value_of_that_same_name(second_name, disjoint):
    first = "The input voltage of AX920 is 4.1 V at peak output current = 17 mA."
    following = f"The input voltage of AX920 is not established at {second_name} = 23 mA."
    text = first + " " + following
    assert proof_envelope(text, 0, len(first)) == (0, len(first) if disjoint else len(text))


@pytest.mark.parametrize("condition", [
    "at output current is enabled = 17 mA",
    "at output current or input current = 17 mA",
    "at peak output current / channel = 17 mA",
])
def test_a_condition_outside_the_bounded_name_grammar_remains_an_explicit_limit(condition):
    question = f"What is the input voltage of AX920, {condition}?"
    text = f"The input voltage of AX920 is 4.1 V, {condition}."
    assert condition_measures(condition) == []
    result = render(catalogue(question, [excerpt("R001", text)]), ["R001"])
    assert result["answer_contract"]["status"] != "covered"
    assert not result["answer_contract"]["matched_relations"]
    assert any(item["requirement"] == "point_condition_name_not_supported"
               for item in result["answer_contract"]["missing"])
    assert text in result["text"] and result["citation_spans"]
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize(("exception", "established", "covered"), [
    ("input current = 17 mA", "", False),
    ("input current = 19 mA", "", False),
    ("output current = 17 mA", "", False),
    ("output current = 19 mA", "", True),
    ("input current = 17 mA", " and input current = 19 mA", True),
    ("input current = 17 mA", " and input current = 17 mA", False),
])
def test_an_exception_requires_proof_of_disjointness_for_the_same_variable(exception, established, covered):
    question = "What is the input voltage of AX920 at output current = 17 mA?"
    text = f"The input voltage of AX920 is 4.1 V at output current = 17 mA{established} except at {exception}."
    result = render(catalogue(question, [excerpt("R001", text)]), ["R001"])
    assert (result["answer_contract"]["status"] == "covered") is covered
    assert bool(result["answer_contract"]["matched_relations"]) is covered
    assert text in result["text"] and result["citation_spans"]
    assert result["support_validation"]["status"] == "passed"


def test_an_exception_about_supply_voltage_is_disjoint_only_when_that_voltage_is_established():
    question = "What output current at TA = 25 °C and VDD = 3.3 V?"
    text = "Output current is 8 mA at TA = 25 °C and VDD = 3.3 V, except at VDD = 0 V."
    result = render(catalogue(question, [excerpt("R001", text)]), ["R001"])
    assert result["answer_contract"]["status"] == "covered"
    fact, = result["answer_contract"]["matched_relations"]
    assert fact["values"] == ["8"]
    assert text in result["text"] and result["citation_spans"]
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize(("requested", "source", "covered"), [
    ("peak Iout", "peak Iout", True),
    ("peak Iout", "average Iout", False),
    ("peak Iout", "peak iout", False),
])
def test_a_literal_name_after_a_clause_delimiter_is_preserved(requested, source, covered):
    question = f"What is the input voltage of AX920, {requested} = 17 mA?"
    text = f"The input voltage of AX920 is 4.1 V, {source} = 17 mA."
    result = render(catalogue(question, [excerpt("R001", text)]), ["R001"])
    assert (result["answer_contract"]["status"] == "covered") is covered
    assert bool(result["answer_contract"]["matched_relations"]) is covered
    assert text in result["text"] and result["citation_spans"]
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize("condition_name", ["maximum current", "minimum current", "typical output current", "nominal output current"])
def test_a_condition_role_does_not_become_a_role_of_the_requested_voltage(condition_name):
    question = f"What is the input voltage of AX920 at {condition_name} = 17 mA?"
    text = f"The input voltage of AX920 is 4.1 V at {condition_name} = 17 mA."
    cat = catalogue(question, [excerpt("R001", text)])
    assert cat.contract.requested_bound is None
    assert cat.contract.requested_role is None
    result = render(cat, ["R001"])
    assert result["answer_contract"]["status"] == "covered"
    assert result["answer_contract"]["matched_relations"]
    assert text in result["text"] and result["citation_spans"]
    assert result["support_validation"]["status"] == "passed"


@pytest.mark.parametrize("name", ["output current", "peak Iout"])
@pytest.mark.parametrize("operator", ["unless", "except at", "à l’exception de"])
def test_exclusion_is_decided_once_at_the_complete_name_boundary(monkeypatch, name, operator):
    text = f"The input voltage of AX920 is 4.1 V {operator} {name} = 17 mA."
    expected, = condition_measures(text, excluded=True)
    assert not condition_measures(text)
    decisions = []

    def no_exclusion(source, start):
        decisions.append((source, start))
        return False

    monkeypatch.setattr(point_conditions, "point_is_excluded", no_exclusion)
    actual, = condition_measures(text)
    assert actual == expected
    assert decisions == [(text, expected["start"])]
    assert text[actual["start"]:actual["end"]] == actual["text"]
    assert actual["symbol"] == name
    assert not condition_measures(text, excluded=True)
