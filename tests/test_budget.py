"""Synthetic controls for the M5 update budget and label accounting."""

import unittest

import numpy as np
from sklearn.tree import DecisionTreeClassifier

from driftguard.m5.evaluation import delayed_prequential


def replay(cap, policy="periodic", delay=0):
    times = np.arange(2, 12)
    return delayed_prequential(
        DecisionTreeClassifier(random_state=42),
        np.array([[0], [1]]),
        np.array([0, 1]),
        times[:, None],
        times % 2,
        initial_time=np.array([0, 1]),
        event_time=times,
        label_time=times + delay,
        policy=policy,
        period=3,
        max_updates=cap,
        max_retrain_rows=2,
    )


class TestBudget(unittest.TestCase):
    def test_rolling_window_excludes_old_labels(self):
        result = replay(1)
        self.assertEqual(result["updates"][0]["released_indices"], [0, 1, 2])
        self.assertEqual(result["fit_stream_indices"], [[1, 2]])
        self.assertEqual(result["budget_blocked_times"], [8, 9, 10, 11])

    def test_zero_matches_frozen(self):
        frozen = replay(None, "frozen")["predictions"]
        np.testing.assert_array_equal(replay(0)["predictions"], frozen)
        self.assertEqual(replay(0)["updates"], [])

    def test_unlimited_and_no_feedback(self):
        self.assertEqual(len(replay(None)["updates"]), 3)
        self.assertEqual(replay(None, delay=100)["fit_stream_indices"], [])

    def test_invalid_budget(self):
        for cap in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                replay(cap)
