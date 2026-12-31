"""
6G Lab — Network comparison foundation tests.

Run from the repository root:

    python -m unittest discover -s tests -v

These tests validate deterministic behavior.

They do not validate real-world network performance,
clinical suitability, or the accuracy of future 6G projections.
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
    """Validate mathematical latency transformations."""

    def test_round_trip_from_one_way(self):
        self.assertAlmostEqual(
            round_trip_latency(10.0),
            20.0,
        )

    def test_one_way_from_round_trip(self):
        self.assertAlmostEqual(
            one_way_latency(20.0),
            10.0,
        )

    def test_zero_latency(self):
        self.assertAlmostEqual(
            round_trip_latency(0.0),
            0.0,
        )

        self.assertAlmostEqual(
            one_way_latency(0.0),
            0.0,
        )

    def test_fractional_latency(self):
        self.assertAlmostEqual(
            round_trip_latency(0.5),
            1.0,
        )

    def test_round_trip_conversion_is_reversible(self):
        original = 12.75

        reconstructed = one_way_latency(
            round_trip_latency(original)
        )

        self.assertAlmostEqual(
            reconstructed,
            original,
        )


if __name__ == "__main__":
    unittest.main()
