# Reproduction and remaining gates

After the README install, from project root run

```sh
python -m unittest discover -s tests -p test_budget.py
python research/budget_smoke.py > /tmp/driftguard-smoke.json
driftguard m5-audit --root data
pytest -m 'not slow and not real_data'
```

The smoke generates 100 synthetic cases across five seeds, four feedback schedules and five configurations. It includes one bootstrap mechanics check and host timing. Preserve reportable=false. Never import into the portal. The cap limits refits, not seconds or joules.

1. Complete paper/search-protocol.md screening. Obtain authorized local inputs, verify checksums, feature semantics, consent and capture clocks. Exit 2 at audit means blocked.
2. Freeze comparisons in a reviewed protocol amendment. Reproduce baselines before extensions. Log failures, per-capture outcomes, CPU, peak memory, latency and measured device characteristics.
3. Generate tables from verified manifests. Audit claims, software rights, contributors and authors. Obtain explicit approval before any public release, DOI or submission.
