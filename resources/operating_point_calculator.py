"""Illustrative expected counts for a specified operating point; not a clinical tool."""
from argparse import ArgumentParser
import json
import math


def project(n, prevalence, sensitivity, specificity):
    if not isinstance(n, int) or n <= 0:
        raise ValueError("n must be a positive integer")
    if any(not math.isfinite(v) or not 0 <= v <= 1 for v in (prevalence, sensitivity, specificity)):
        raise ValueError("proportions must be finite and between 0 and 1")
    cases = n * prevalence
    noncases = n * (1 - prevalence)
    tp = cases * sensitivity
    fn = cases * (1 - sensitivity)
    tn = noncases * specificity
    fp = noncases * (1 - specificity)
    return {"N": n, "prevalence": prevalence, "sensitivity": sensitivity,
            "specificity": specificity, "expected_TP": tp, "expected_FP": fp,
            "expected_TN": tn, "expected_FN": fn,
            "PPV": tp / (tp + fp) if tp + fp else None,
            "NPV": tn / (tn + fn) if tn + fn else None,
            "expected_positive_tests": tp + fp,
            "FP_per_TP": fp / tp if tp else None}


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--n", type=int, default=100000)
    p.add_argument("--prevalence", type=float, default=0.005, help="proportion, e.g. 0.005 for 0.5%%")
    p.add_argument("--sensitivity", type=float, default=0.5, help="proportion")
    p.add_argument("--specificity", type=float, default=0.99, help="proportion")
    a = p.parse_args()
    try:
        print(json.dumps(project(a.n, a.prevalence, a.sensitivity, a.specificity), indent=2, allow_nan=False))
    except ValueError as e:
        p.error(str(e))
