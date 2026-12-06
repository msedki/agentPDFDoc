"""Paired development probes only; no extraction, native model or final oracle."""

import json
import sys
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(repo))
sys.path.insert(0, str(repo / "tests/unit"))

# Import only after selecting the reference or candidate checkout above.
from test_enhanced_answers import catalogue, excerpt, render  # noqa: E402


def case(name, requested, source, expected, *, main="input", leading=False):
    question = (f"At {requested} = 17 mA, what is the {main} voltage of AX920?" if leading else
                f"What is the {main} voltage of AX920 at {requested} = 17 mA?")
    text = (f"At {source} = 17 mA, the {main} voltage of AX920 is 4.1 V." if leading else
            f"The {main} voltage of AX920 is 4.1 V at {source} = 17 mA.")
    return {"id": name, "question": question, "text": text, "expected_covered": expected}


cases = [
    case("known_input_exact", "input current", "input current", True),
    case("known_output_exact", "output current", "output current", True),
    case("known_input_vs_output", "input current", "output current", False),
    case("known_output_vs_input", "output current", "input current", False),
    case("literal_peak_input_exact", "peak input current", "peak input current", True),
    case("literal_peak_output_exact", "peak output current", "peak output current", True),
    case("literal_peak_symbol_exact", "peak Iout", "peak Iout", True),
    case("literal_under_load_exact", "output current under load", "output current under load", True),
    case("literal_peak_vs_average_input", "peak input current", "average input current", False),
    case("literal_peak_vs_average_output", "peak output current", "average output current", False),
    case("literal_positive_vs_negative_input", "positive input current", "negative input current", False),
    case("literal_source_modifier_only", "input current", "peak input current", False),
    case("literal_source_suffix_only", "output current", "output current under load", False),
    case("literal_oversized_exact", "one two three four five six seven eight input current",
         "one two three four five six seven eight input current", True),
    case("known_leading_exact", "output current", "output current", True, leading=True),
    case("literal_leading_exact", "peak Iout", "peak Iout", True, leading=True),
    case("literal_leading_mismatch", "peak input current", "average input current", False, leading=True),
    case("bound_condition_maximum_exact", "maximum current", "maximum current", True),
]
cases.extend([
    {"id": "literal_bare_exact", "question": "What is the input voltage of AX920, peak Iout = 17 mA?",
     "text": "The input voltage of AX920 is 4.1 V, peak Iout = 17 mA.", "expected_covered": True},
    {"id": "literal_bare_mismatch", "question": "What is the input voltage of AX920, peak Iout = 17 mA?",
     "text": "The input voltage of AX920 is 4.1 V, average Iout = 17 mA.", "expected_covered": False},
    {"id": "literal_french_exact", "question": "Quelle est la tension d’entrée du AX920 à courant de crête de sortie = 17 mA ?",
     "text": "La tension d’entrée du AX920 est de 4.1 V à courant de crête de sortie = 17 mA.", "expected_covered": True},
])
for label, exception, established, expected in [
    ("exception_other_variable_equal", "output current = 17 mA", "", False),
    ("exception_other_variable_different", "output current = 19 mA", "", False),
    ("exception_same_variable_equal", "input current = 17 mA", "", False),
    ("exception_same_variable_different", "input current = 19 mA", "", True),
    ("exception_other_variable_disjoint_established", "output current = 19 mA", " and output current = 17 mA", True),
]:
    cases.append({"id": label, "question": "What is the input voltage of AX920 at input current = 17 mA?",
                  "text": f"The input voltage of AX920 is 4.1 V at input current = 17 mA{established} except at {exception}.",
                  "expected_covered": expected})

results = []
for item in cases:
    cat = catalogue(item["question"], [excerpt("R001", item["text"])])
    result = render(cat, ["R001"])
    assessment = result["answer_contract"]
    results.append({**item, "status": assessment["status"],
                    "matched": len(assessment["matched_relations"]),
                    "missing": [part["requirement"] for part in assessment["missing"]],
                    "full_quote": item["text"] in result["text"],
                    "support": result["support_validation"]["status"]})
print(json.dumps({"repo": str(repo), "cases": results}, ensure_ascii=False, indent=2))
