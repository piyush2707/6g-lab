"""
6G Lab — Integration validation tests.

These tests verify the integration between:

- Network evidence profiles
- Application scenarios
- Requirement validation
- Comparison engine
- MCP tool response structure

They validate software behavior, not real-world
network performance or scientific correctness
of the underlying source documents.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import json
import unittest
from pathlib import Path

from engine.models import UseCase
from engine.compare import compare_network
from engine.profiles import (
    FOUR_G,
    FIVE_G,
    SIX_G,
    METRIC_FIELDS,
    ProfileEvidence,
    list_profiles,
)

from tools.compare_networks import (
    compare_networks,
    SCENARIOS,
    METRICS,
    _load_scenario,
    _validate_requirements,
)


ROOT = Path(__file__).resolve().parent.parent

REQUIREMENT_FIELDS = {
    "min_downlink_mbps",
    "min_uplink_mbps",
    "max_latency_ms",
    "min_reliability",
}


class TestProfileIntegration(unittest.TestCase):
    """Validate evidence-aware network profiles."""

    def test_exactly_three_profiles(self):
        profiles = list_profiles()

        self.assertEqual(len(profiles), 3)

        self.assertEqual(
            {profile.name for profile in profiles},
            {"4G", "5G", "6G"},
        )

    def test_profiles_have_correct_type(self):
        for profile in list_profiles():
            with self.subTest(network=profile.name):
                self.assertIsInstance(
                    profile,
                    ProfileEvidence,
                )

    def test_4g_unknown_metrics_remain_unknown(self):
        self.assertIsNone(FOUR_G.downlink_mbps)
        self.assertIsNone(FOUR_G.uplink_mbps)
        self.assertIsNone(FOUR_G.latency_ms)
        self.assertIsNone(FOUR_G.reliability)

    def test_5g_is_standard_target(self):
        self.assertEqual(
            FIVE_G.evidence_type,
            "standard_target",
        )

        self.assertFalse(FIVE_G.is_projection)

    def test_6g_is_always_projected(self):
        self.assertTrue(SIX_G.is_projection)

        self.assertEqual(
            SIX_G.evidence_type,
            "research_projection",
        )

    def test_6g_unknown_uplink_is_not_inferred(self):
        self.assertIsNone(SIX_G.uplink_mbps)

    def test_metric_evidence_covers_every_metric(self):
        expected = set(METRIC_FIELDS)

        for profile in list_profiles():
            with self.subTest(network=profile.name):
                actual = {
                    item.metric
                    for item in profile.metric_evidence
                }

                self.assertEqual(actual, expected)

    def test_known_metrics_have_evidence(self):
        for profile in list_profiles():
            for metric in METRIC_FIELDS:
                with self.subTest(
                    network=profile.name,
                    metric=metric,
                ):
                    value = getattr(profile, metric)

                    evidence = profile.get_metric_evidence(
                        metric
                    )

                    self.assertIsNotNone(evidence)

                    if value is not None:
                        self.assertNotEqual(
                            evidence.classification,
                            "unknown",
                        )

                        self.assertTrue(
                            evidence.source.strip()
                        )

                        self.assertTrue(
                            evidence.scope.strip()
                        )

    def test_unknown_metrics_have_unknown_evidence(self):
        for profile in list_profiles():
            for metric in METRIC_FIELDS:
                value = getattr(profile, metric)

                evidence = profile.get_metric_evidence(
                    metric
                )

                if value is None:
                    with self.subTest(
                        network=profile.name,
                        metric=metric,
                    ):
                        self.assertEqual(
                            evidence.classification,
                            "unknown",
                        )

    def test_incomplete_profile_cannot_convert(self):
        with self.assertRaises(ValueError):
            FOUR_G.to_network_profile()

        with self.assertRaises(ValueError):
            SIX_G.to_network_profile()

    def test_complete_profile_can_convert(self):
        self.assertTrue(FIVE_G.is_complete)

        profile = FIVE_G.to_network_profile()

        self.assertEqual(profile.name, "5G")

        self.assertFalse(profile.is_projection)


class TestScenarioIntegration(unittest.TestCase):
    """Validate scenario files and their integration."""

    def test_expected_scenarios_are_registered(self):
        self.assertEqual(
            set(SCENARIOS),
            {
                "remote_surgery",
                "cloud_gaming",
                "drone_fleet",
            },
        )

    def test_scenario_files_exist(self):
        for name, filename in SCENARIOS.items():
            with self.subTest(scenario=name):
                path = ROOT / "scenarios" / filename

                self.assertTrue(path.is_file())

    def test_scenario_files_are_valid_json(self):
        for name, filename in SCENARIOS.items():
            with self.subTest(scenario=name):
                path = ROOT / "scenarios" / filename

                with path.open(encoding="utf-8") as file:
                    data = json.load(file)

                self.assertIsInstance(data, dict)

    def test_scenarios_have_required_fields(self):
        required = {
            "name",
            "description",
            "status",
            "requirements",
            "evidence",
        }

        for name in SCENARIOS:
            with self.subTest(scenario=name):
                data = _load_scenario(name)

                self.assertTrue(
                    required.issubset(data.keys())
                )

                self.assertTrue(data["name"].strip())

                self.assertTrue(
                    data["description"].strip()
                )

                self.assertIsInstance(
                    data["evidence"],
                    list,
                )

    def test_scenario_requirements_are_valid(self):
        for name in SCENARIOS:
            with self.subTest(scenario=name):
                data = _load_scenario(name)

                requirements = _validate_requirements(
                    data["requirements"]
                )

                self.assertEqual(
                    set(requirements),
                    REQUIREMENT_FIELDS,
                )

    def test_scenario_evidence_has_provenance(self):
        for name in SCENARIOS:
            data = _load_scenario(name)

            for evidence in data["evidence"]:
                with self.subTest(
                    scenario=name,
                    source=evidence.get("title"),
                ):
                    self.assertTrue(
                        evidence["title"].strip()
                    )

                    self.assertTrue(
                        evidence["url"].startswith(
                            "https://"
                        )
                    )

    def test_unknown_scenario_is_rejected(self):
        with self.assertRaises(ValueError):
            _load_scenario("unknown_scenario")


class TestRequirementIntegration(unittest.TestCase):
    """Validate custom requirement handling."""

    def test_empty_requirements_remain_unknown(self):
        result = _validate_requirements({})

        self.assertEqual(
            set(result),
            REQUIREMENT_FIELDS,
        )

        self.assertTrue(
            all(
                value is None
                for value in result.values()
            )
        )

    def test_explicit_zero_is_preserved(self):
        result = _validate_requirements({
            "min_downlink_mbps": 0,
            "min_uplink_mbps": 0,
            "max_latency_ms": 0,
            "min_reliability": 0,
        })

        self.assertTrue(
            all(
                value == 0
                for value in result.values()
            )
        )

    def test_unknown_fields_are_rejected(self):
        with self.assertRaises(ValueError):
            _validate_requirements({
                "invented_metric": 100
            })

    def test_negative_requirements_are_rejected(self):
        for field in REQUIREMENT_FIELDS:
            with self.subTest(metric=field):
                with self.assertRaises(ValueError):
                    _validate_requirements({
                        field: -1
                    })

    def test_boolean_requirements_are_rejected(self):
        for field in REQUIREMENT_FIELDS:
            with self.subTest(metric=field):
                with self.assertRaises(ValueError):
                    _validate_requirements({
                        field: True
                    })

    def test_non_finite_requirements_are_rejected(self):
        for value in (
            float("nan"),
            float("inf"),
            float("-inf"),
        ):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    _validate_requirements({
                        "max_latency_ms": value
                    })

    def test_invalid_reliability_is_rejected(self):
        with self.assertRaises(ValueError):
            _validate_requirements({
                "min_reliability": 1.1
            })

    def test_valid_complete_requirements(self):
        requirements = {
            "min_downlink_mbps": 10,
            "min_uplink_mbps": 5,
            "max_latency_ms": 20,
            "min_reliability": 0.99,
        }

        result = _validate_requirements(
            requirements
        )

        self.assertEqual(result, requirements)


class TestComparisonIntegration(unittest.TestCase):
    """Validate comparison engine integration."""

    def setUp(self):
        self.use_case = UseCase(
            name="Integration test",
            description=(
                "Synthetic requirements for "
                "software validation only."
            ),
            min_downlink_mbps=10,
            min_uplink_mbps=5,
            max_latency_ms=20,
            min_reliability=0.99,
        )

    def test_incomplete_4g_is_inconclusive(self):
        result = compare_network(
            FOUR_G,
            self.use_case,
        )

        self.assertEqual(
            result.status,
            "inconclusive",
        )

        self.assertFalse(result.passed)

        self.assertEqual(
            len(result.unknowns),
            4,
        )

    def test_incomplete_6g_is_inconclusive(self):
        result = compare_network(
            SIX_G,
            self.use_case,
        )

        self.assertEqual(
            result.status,
            "inconclusive",
        )

        self.assertTrue(result.is_projection)

        self.assertFalse(result.passed)

    def test_complete_5g_profile_executes(self):
        result = compare_network(
            FIVE_G,
            self.use_case,
        )

        self.assertIn(
            result.status,
            {"pass", "fail", "inconclusive"},
        )

        self.assertEqual(result.network, "5G")

        self.assertFalse(result.is_projection)

    def test_failure_takes_precedence_over_unknown(self):
        impossible = UseCase(
            name="Synthetic failure",
            description=(
                "Test failure precedence only."
            ),
            min_downlink_mbps=1000000,
            min_uplink_mbps=1,
            max_latency_ms=100,
            min_reliability=0,
        )

        result = compare_network(
            SIX_G,
            impossible,
        )

        self.assertEqual(result.status, "fail")

        self.assertGreater(
            len(result.failures),
            0,
        )

        self.assertGreater(
            len(result.unknowns),
            0,
        )

    def test_projection_flag_survives_comparison(self):
        result = compare_network(
            SIX_G,
            self.use_case,
        )

        self.assertTrue(result.is_projection)

        self.assertEqual(
            result.evidence_type,
            "research_projection",
        )


class TestMCPToolIntegration(unittest.TestCase):
    """Test the underlying MCP comparison function.

    These tests call the Python function directly.
    They do not establish HTTP or MCP transport
    connectivity.
    """

    def assert_valid_response(self, response):
        self.assertIsInstance(response, dict)

        self.assertIn("input", response)
        self.assertIn("results", response)
        self.assertIn("disclaimer", response)

        self.assertEqual(
            len(response["results"]),
            3,
        )

        expected_networks = {"4G", "5G", "6G"}

        actual_networks = {
            result["network"]
            for result in response["results"]
        }

        self.assertEqual(
            actual_networks,
            expected_networks,
        )

        for result in response["results"]:
            self.assertIn(
                result["status"],
                {"pass", "fail", "inconclusive"},
            )

            self.assertIsInstance(
                result["failures"],
                list,
            )

            self.assertIsInstance(
                result["unknowns"],
                list,
            )

            self.assertIsInstance(
                result["is_projection"],
                bool,
            )

            self.assertTrue(
                result["source"].strip()
            )

    def test_remote_surgery_scenario(self):
        response = compare_networks(
            scenario="remote_surgery"
        )

        self.assert_valid_response(response)

        for result in response["results"]:
            self.assertEqual(
                result["status"],
                "inconclusive",
            )

    def test_cloud_gaming_scenario(self):
        response = compare_networks(
            scenario="cloud_gaming"
        )

        self.assert_valid_response(response)

        for result in response["results"]:
            self.assertEqual(
                result["status"],
                "inconclusive",
            )

    def test_drone_fleet_scenario(self):
        response = compare_networks(
            scenario="drone_fleet"
        )

        self.assert_valid_response(response)

        for result in response["results"]:
            self.assertEqual(
                result["status"],
                "inconclusive",
            )

    def test_empty_custom_requirements(self):
        response = compare_networks(
            requirements={}
        )

        self.assert_valid_response(response)

        for result in response["results"]:
            self.assertEqual(
                result["status"],
                "inconclusive",
            )

            self.assertEqual(
                len(result["unknowns"]),
                4,
            )

    def test_partial_custom_requirements(self):
        response = compare_networks(
            requirements={
                "min_downlink_mbps": 10
            }
        )

        self.assert_valid_response(response)

        for result in response["results"]:
            self.assertNotEqual(
                result["status"],
                "pass",
            )

    def test_complete_custom_requirements(self):
        response = compare_networks(
            requirements={
                "min_downlink_mbps": 10,
                "min_uplink_mbps": 5,
                "max_latency_ms": 20,
                "min_reliability": 0.99,
            }
        )

        self.assert_valid_response(response)

    def test_6g_response_is_projected(self):
        response = compare_networks(
            requirements={}
        )

        six_g = next(
            result
            for result in response["results"]
            if result["network"] == "6G"
        )

        self.assertTrue(six_g["is_projection"])

    def test_response_contains_scenario_evidence(self):
        response = compare_networks(
            scenario="drone_fleet"
        )

        self.assertIn(
            "application_evidence",
            response["input"],
        )

        self.assertTrue(
            response["input"]["application_evidence"]
        )

    def test_response_contains_disclaimer(self):
        response = compare_networks(
            requirements={}
        )

        disclaimer = response["disclaimer"].lower()

        self.assertIn("6g", disclaimer)

        self.assertIn("projected", disclaimer)

        self.assertIn("not measured", disclaimer)

    def test_missing_input_is_rejected(self):
        with self.assertRaises(ValueError):
            compare_networks()

    def test_multiple_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            compare_networks(
                scenario="drone_fleet",
                requirements={},
            )

    def test_invalid_scenario_is_rejected(self):
        with self.assertRaises(ValueError):
            compare_networks(
                scenario="invalid"
            )

    def test_invalid_custom_requirement_is_rejected(self):
        with self.assertRaises(ValueError):
            compare_networks(
                requirements={
                    "min_reliability": 2
                }
            )


if __name__ == "__main__":
    unittest.main()
