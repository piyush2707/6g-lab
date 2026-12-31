"""V1 MCP tool for evidence-aware network comparisons."""

import json
from math import isfinite
from pathlib import Path

from engine.compare import compare_network
from engine.models import UseCase
from engine.profiles import list_profiles


SCENARIOS = {
    "remote_surgery": "remote_surgery.json",
    "cloud_gaming": "cloud_gaming.json",
    "drone_fleet": "drone_fleet.json",
}

METRICS = (
    (
        "min_downlink_mbps",
        "downlink_mbps",
        "Downlink",
        ">=",
    ),
    (
        "min_uplink_mbps",
        "uplink_mbps",
        "Uplink",
        ">=",
    ),
    (
        "max_latency_ms",
        "latency_ms",
        "One-way radio latency",
        "<=",
    ),
    (
        "min_reliability",
        "reliability",
        "Reliability",
        ">=",
    ),
)


def _validate_requirements(requirements):
    """Validate optional application requirements."""

    if not isinstance(requirements, dict):
        raise ValueError(
            "requirements must be an object"
        )

    keys = {item[0] for item in METRICS}
    extra = set(requirements) - keys

    if extra:
        raise ValueError(
            "Unknown requirement fields: "
            + ", ".join(sorted(extra))
        )

    result = {}

    for key, _, _, _ in METRICS:
        value = requirements.get(key)

        if value is not None:
            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
            ):
                raise ValueError(
                    f"{key} must be a number or null"
                )

            if not isfinite(value) or value < 0:
                raise ValueError(
                    f"{key} must be finite "
                    "and non-negative"
                )

            if key == "min_reliability" and value > 1:
                raise ValueError(
                    "min_reliability must be at most 1"
                )

        result[key] = value

    return result


def _load_scenario(name):
    """Load only an explicitly supported scenario."""

    if name not in SCENARIOS:
        raise ValueError(
            "Unknown scenario. Available: "
            + ", ".join(SCENARIOS)
        )

    path = (
        Path(__file__).resolve().parent.parent
        / "scenarios"
        / SCENARIOS[name]
    )

    with path.open(encoding="utf-8") as file:
        data = json.load(file)

    return data


def _partial_result(profile, requirements):
    """Compare without inventing missing requirements."""

    failures = []
    unknowns = []

    for req_key, profile_key, label, operator in METRICS:
        required = requirements[req_key]
        actual = getattr(profile, profile_key)

        if required is None:
            unknowns.append(
                f"{label}: application "
                "requirement not verified"
            )

        elif actual is None:
            unknowns.append(
                f"{label}: no verified network value"
            )

        elif not (
            actual >= required
            if operator == ">="
            else actual <= required
        ):
            failures.append(
                f"{label}: {actual} does not meet "
                f"{operator} {required}"
            )

    status = (
        "fail" if failures
        else "inconclusive" if unknowns
        else "pass"
    )

    return {
        "network": profile.name,
        "status": status,
        "failures": failures,
        "unknowns": unknowns,
        "is_projection": profile.is_projection,
        "evidence_type": profile.evidence_type,
        "source": profile.source,
        "notes": profile.notes,
    }


def _result(profile, requirements, name, description):
    """Use the engine for complete requirements."""

    if any(
        value is None
        for value in requirements.values()
    ):
        return _partial_result(profile, requirements)

    use_case = UseCase(
        name=name,
        description=description,
        **requirements,
    )

    result = compare_network(profile, use_case)

    return {
        "network": result.network,
        "status": result.status,
        "failures": list(result.failures),
        "unknowns": list(result.unknowns),
        "is_projection": result.is_projection,
        "evidence_type": result.evidence_type,
        "source": result.source,
        "notes": result.notes,
    }


def compare_networks(
    scenario: str | None = None,
    requirements: dict | None = None,
) -> dict:
    """Compare an application against 4G, 5G and projected 6G.

    Provide exactly one of scenario or requirements.

    Supported scenarios:
        remote_surgery
        cloud_gaming
        drone_fleet

    Custom requirement fields:
        min_downlink_mbps
        min_uplink_mbps
        max_latency_ms
        min_reliability

    Latency means one-way radio access delay.
    Reliability is expressed from 0 to 1.

    Omitted or null requirements are unknown.
    No actual network is measured.
    """

    if (scenario is None) == (requirements is None):
        raise ValueError(
            "Provide exactly one of scenario "
            "or requirements"
        )

    if scenario is not None:
        if not isinstance(scenario, str):
            raise ValueError(
                "scenario must be a string"
            )

        data = _load_scenario(scenario)

        reqs = _validate_requirements(
            data["requirements"]
        )

        name = data["name"]
        description = data["description"]

        input_info = {
            "type": "scenario",
            "name": name,
            "scenario_status": data.get("status"),
            "requirements": reqs,
            "application_evidence": data.get(
                "evidence", []
            ),
        }

    else:
        reqs = _validate_requirements(requirements)

        name = "Custom use case"
        description = (
            "User-supplied connectivity requirements"
        )

        input_info = {
            "type": "custom",
            "name": name,
            "requirements": reqs,
            "application_evidence": (
                "User supplied; not independently "
                "verified"
            ),
        }

    return {
        "input": input_info,
        "results": [
            _result(
                profile,
                reqs,
                name,
                description,
            )
            for profile in list_profiles()
        ],
        "disclaimer": (
            "Screening estimates only. "
            "6G is projected, not measured. "
            "Standard targets are not typical "
            "user performance. Radio latency "
            "is not end-to-end application latency. "
            "A pass is not a guarantee or safety "
            "certification. Missing evidence "
            "is not treated as zero."
        ),
    }
