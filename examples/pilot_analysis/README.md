# Synthetic pilot-analysis fixture

These rows are entirely synthetic and test the aggregation method. They are not pilot findings, product claims or evidence about any jurisdiction. Product names are deliberately abstract.

Run:

```bash
python3 scripts/analyse_pilot.py examples/pilot_analysis --expect examples/pilot_analysis/expected.json
```

The expected result demonstrates that analysis set (confirmatory or exploratory), scenario and evidence grade remain separate and that two occurrences in one case are counted independently.
