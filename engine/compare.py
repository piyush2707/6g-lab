"""Compare application requirements with sourced network evidence."""

from dataclasses import dataclass
from typing import Literal

from engine.models import UseCase
from engine.profiles import ProfileEvidence


@dataclass(frozen=True)
class ComparisonResult:
    """Estimated comparison outcome, not a deployment guarantee."""

    network: str
    status: Literal["pass", "fail", "inconclusive"]
    failures: tuple[str, ...]
    unknowns: tuple[str, ...]
    is_projection: bool
    evidence_type: str
    source: str
    notes: str

    @property
    def passed(self) -> bool:
        """True only when all modeled requirements are met."""
        return self.status == "pass"


def compare_network(
    profile: ProfileEvidence,
    use_case: UseCase,
) -> ComparisonResult:
    """Evaluate known metrics and report missing evidence.

    Latency is compared as one-way radio delay only.
    Application-level latency is not evaluated here.
    """

    if not isinstance(profile, ProfileEvidence):
        raise TypeError("profile must be ProfileEvidence")

    if not isinstance(use_case, UseCase):
        raise TypeError("use_case must be UseCase")

    failures = []
    unknowns = []

    checks = (
        (
            "Downlink",
            profile.downlink_mbps,
            use_case.min_downlink_mbps,
            ">=",
        ),
        (
            "Uplink",
            profile.uplink_mbps,
            use_case.min_uplink_mbps,
            ">=",
        ),
        (
            "One-way radio latency",
            profile.latency_ms,
            use_case.max_latency_ms,
            "<=",
        ),
        (
            "Reliability",
            profile.reliability,
            use_case.min_reliability,
            ">=",
        ),
    )

    for label, actual, required, operator in checks:
        if actual is None:
            unknowns.append(
                f"{label}: no verified value"
            )
            continue

        if operator == ">=":
            meets = actual >= required
        else:
            meets = actual <= required

        if not meets:
            failures.append(
                f"{label}: {actual} does not meet "
                f"{operator} {required}"
            )

    if failures:
        status = "fail"
    elif unknowns:
        status = "inconclusive"
    else:
        status = "pass"

    return ComparisonResult(
        network=profile.name,
        status=status,
        failures=tuple(failures),
        unknowns=tuple(unknowns),
        is_projection=profile.is_projection,
        evidence_type=profile.evidence_type,
        source=profile.source,
        notes=profile.notes,
    )


def compare_all(
    profiles: tuple[ProfileEvidence, ...],
    use_case: UseCase,
) -> tuple[ComparisonResult, ...]:
    """Compare one use case against every supplied profile."""

    return tuple(
        compare_network(profile, use_case)
        for profile in profiles
    )
