# DriftGuard-IoT: Python Software for Drift-Aware Intrusion Detection with Delayed Labels

This code simulates delayed supervision on synthetic IoT streams. It compares frozen, periodic, error-triggered, ADWIN and windowed ADWIN policies across three classifiers. No external traffic corpus, MQTT broker or edge device is required for this experiment.

## Run from the extracted archive

Use a fresh Python 3.11 environment. On Linux or macOS run

```sh
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install -c requirements/constraints-py311.txt -e '.[explain]' river matplotlib
python paper_calculations/sim_study.py run
python paper_calculations/analysis.py run figures
python paper_calculations/arch_fig.py figures
```

The simulation creates stream_results.csv, resource_results.csv, shap.json and traces.json. Analysis reads the regenerated traces and writes summaries, recovery ratios and plots. Use a fresh output directory to protect the archived tables. Timing depends on the host. The repository constraints are a starting point and do not pin every plotting library.

For the optional circuit diagram and geographic calculations use a separate Python 3.11 environment with matplotlib, schemdraw and geopandas==0.14.4 (the script uses its bundled Natural Earth dataset). Run `python paper_calculations/circuit_and_map.py figures`. The schematic and distances are illustrative. No hardware validation is implied.

The archive contains the source package for the simulation. Consult the source repository for other workflows that depend on external configuration, services or data.
