"""
6G Lab — Network comparison foundation tests.

Run from the repository root:

    python -m unittest discover -s tests -v

These tests validate deterministic behavior.

They do not validate real-world network performance,
clinical suitability, or future 6G projections.
"""

import unittest

from engine.latency import (
    one_way_latency,
    round_trip_latency,
)

from engine.profiles import (
    FOUR_G,
    FIVE_G,
    SIX_G,
    get_profile,
    list_profiles,
)


class TestNetworkProfiles(unittest.TestCase):
    """Validate the public network-profile interface."""

    def test_list_profiles_is_not_empty(self):
        profiles = list_profiles()
        self.assertGreater(len(profiles), 0)

    def test_profile_lookup_4g(self):
        self.assertEqual(get_profile("4G"), FOUR_G)

    def test_profile_lookup_5g(self):
        self.assertEqual(get_profile("5G"), FIVE_G)

    def test_profile_lookup_6g(self):
        self.assertEqual(get_profile("6G"), SIX_G)

    def test_unknown_profile_is_rejected(self):
        with self.assertRaises(ValueError):
            get_profile("UNKNOWN_NETWORK")

    def test_profiles_are_distinct(self):
        self.assertNotEqual(FOUR_G, FIVE_G)
        self.assertNotEqual(FIVE_G, SIX_G)
        self.assertNotEqual(FOUR_G, SIX_G)


class TestLatencyCalculations(unittest.TestCase):
    """Validate modeled latency calculations."""

    def test_round_trip_symmetric(self):
        self.assertAlmostEqual(
            round_trip_latency(10.0, 10.0),
            20.0,
        )

    def test_round_trip_asymmetric(self):
        self.assertAlmostEqual(
            round_trip_latency(10.0, 15.0),
            25.0,
        )

    def test_one_way_components(self):
        self.assertAlmostEqual(
            one_way_latency(
                radio_ms=10.0,
                transport_ms=5.0,
                processing_ms=3.0,
                queueing_ms=2.0,
            ),
            20.0,
        )

    def test_zero_latency(self):
        self.assertAlmostEqual(
            round_trip_latency(0.0, 0.0),
            0.0,
        )

        self.assertAlmostEqual(
            one_way_latency(0.0),
            0.0,
        )

    def test_fractional_latency(self):
        self.assertAlmostEqual(
            round_trip_latency(0.5, 0.5),
            1.0,
        )

    def test_round_trip_direction_order(self):
        self.assertAlmostEqual(
            round_trip_latency(12.75, 8.25),
            round_trip_latency(8.25, 12.75),
        )

    def test_negative_latency_rejected(self):
        with self.assertRaises(ValueError):
            round_trip_latency(-1.0, 10.0)

        with self.assertRaises(ValueError):
            one_way_latency(-1.0)

    def test_non_finite_latency_rejected(self):
        with self.assertRaises(ValueError):
            one_way_latency(float("nan"))

        with self.assertRaises(ValueError):
            round_trip_latency(1.0, float("inf"))

    def test_boolean_latency_rejected(self):
        with self.assertRaises(ValueError):
            one_way_latency(True)


if __name__ == "__main__":
    unittest.main()
