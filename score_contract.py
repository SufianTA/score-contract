"""Audit a batch of benchmark results without turning evaluation failures into incorrect answers."""

import argparse
import json
import math
import sys


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def number(value):
    need(type(value) in (int, float) and math.isfinite(value), "expected a finite number")
    return value


def integer(value, minimum=1):
    need(type(value) is int and value >= minimum, f"expected integer >= {minimum}")
    return value


def audit(results):
    need(isinstance(results,dict) and results, "provide at least one record")
    errors, warnings, valid = {}, {}, []
    for name, record in results.items():
        if record is None:
            errors[name] = "no result"
        elif not isinstance(record,list) or len(record) != 4:
            errors[name] = "expected four fields"
        else:
            score,total,inputs,outputs = record
            try:
                number(score)
                for x in (total,inputs,outputs):
                    integer(x,0)
            except ValueError as exc:
                errors[name] = str(exc)
                continue
            if total != inputs + outputs:
                warnings[name] = total - inputs - outputs
            valid.append(score)
    return dict(coverage=len(valid)/len(results), mean=math.fsum(valid)/len(valid) if valid else None,
                errors=errors, token_differences=warnings)


EXAMPLE = {'results': {'miss': [0, 0, 0, 0], 'ok': [1, 6, 2, 4], 'bad_shape': [0, 0], 'raised': None}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default="-", help="JSON file or - for standard input")
    parser.add_argument("--example", action="store_true", help="run the example from the README")
    args = parser.parse_args()
    try:
        if args.example:
            data = EXAMPLE
        elif args.path == "-":
            data = json.load(sys.stdin)
        else:
            with open(args.path, encoding="utf-8") as stream:
                data = json.load(stream)
        need(isinstance(data, dict), "expected a JSON object")
        print(json.dumps(audit(**data), indent=2, allow_nan=False, ensure_ascii=False))
    except (OSError, TypeError, ValueError, KeyError, ArithmeticError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
