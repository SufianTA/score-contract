# When zero is a valid grade

Audit a batch of benchmark results without turning evaluation failures into incorrect answers.

The four positions are score, total tokens, input tokens and output tokens. Supply null for an exception. Counts must be nonnegative integers and the score must be finite. Differences between token totals and the two components are warnings because providers can account for overhead separately. The mean includes valid zeros and omits invalid records. Report coverage with it. The mixed batch mirrors the failure mode in [Kramabench #52](https://github.com/mitdbg/Kramabench/issues/52).

## Try it

Run these commands in a checkout with Python 3.10 or newer. The calculation has no third-party dependencies.

```sh
python score_contract.py example.json
python -m unittest -v
```

The input in [example.json](example.json) gives this result.

```json
{
  "coverage": 0.5,
  "mean": 0.5,
  "errors": {
    "bad_shape": "expected four fields",
    "raised": "no result"
  },
  "token_differences": {}
}
```

## Reuse

Run `python -m pip install .` in a virtual environment to install `score-contract`. Pass a JSON file or pipe one object to standard input. Invalid input exits with code 2. The same keys are keyword arguments to `score_contract.audit`.

```sh
docker run --rm -i ghcr.io/sufianta/score-contract:0.1.0 - < example.json
```
