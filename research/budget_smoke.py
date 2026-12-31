"""Synthetic control matrix only. Run with PYTHONPATH=src python research/budget_smoke.py."""

import hashlib
import json
import platform
from pathlib import Path

import numpy as np
import sklearn
from sklearn.tree import DecisionTreeClassifier

from driftguard.m5.evaluation import benchmark_predict, delayed_prequential, paired_block_interval


def exercise():
    rows = []
    for seed in range(41, 46):
        x = np.random.default_rng(seed).normal(size=(160, 3))
        y = (x[:, 0] > 0).astype(int)
        y[100:] = 1 - y[100:]
        clock = np.arange(120) * 5
        tree = DecisionTreeClassifier(max_depth=3, random_state=seed)
        for delay in (0, 60, 300, None):
            release = clock + (delay if delay is not None else 600)
            predictions = {}
            for policy, cap in [
                ("frozen", None),
                ("periodic", 2),
                ("error_triggered", 2),
                ("error_triggered", 0),
                ("error_triggered", None),
            ]:
                run = delayed_prequential(
                    tree,
                    x[:40],
                    y[:40],
                    x[40:],
                    y[40:],
                    initial_time=np.arange(-40, 0),
                    event_time=clock,
                    label_time=release,
                    policy=policy,
                    period=20,
                    error_window=20,
                    error_threshold=0.3,
                    max_retrain_rows=40,
                    max_updates=cap,
                )
                updates = run["updates"]
                indices = run["fit_stream_indices"]
                if cap is not None and len(updates) > cap:
                    raise ValueError("budget exceeded")
                for event, used in zip(updates, indices, strict=True):
                    if len(used) > 40 or np.any(release[used] >= event["at"]):
                        raise ValueError("invalid window or premature label")
                pred = run["predictions"]
                predictions[policy, cap] = pred
                if cap == 0 or delay is None:
                    np.testing.assert_array_equal(pred, predictions["frozen", None])
                rows.append(
                    {
                        "seed": seed,
                        "delay_seconds": delay,
                        "policy": policy,
                        "cap": cap,
                        "refits": len(updates),
                        "fit_rows": sum(map(len, indices)),
                        "distinct_refit_labels": len(set().union(*indices)),
                        "refit_seconds": sum(run["refit_seconds"]),
                    }
                )
            if seed == 41 and delay == 60:
                interval = paired_block_interval(
                    y[40:],
                    predictions["periodic", 2],
                    predictions["error_triggered", 2],
                    classes=[0, 1],
                    block_size=10,
                    repeats=1000,
                    seed=seed,
                )
    model = tree.fit(x[:40], y[:40])
    paths = [Path(__file__), Path("src/driftguard/m5/evaluation.py")]
    return {
        "reportable": False,
        "kind": "synthetic mechanics only",
        "rows": rows,
        "versions": [platform.python_version(), np.__version__, sklearn.__version__],
        "platform": platform.platform(),
        "bootstrap_check": interval,
        "host_only": benchmark_predict(model.predict, x[:1]),
        "sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
    }


if __name__ == "__main__":
    print(json.dumps(exercise(), allow_nan=False, indent=2))
