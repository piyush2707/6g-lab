"""Evidence-aware network requirement comparison."""

from dataclasses import dataclass
from typing import Literal

from engine.models import UseCase
from engine.profiles import ProfileEvidence


@dataclass(frozen=True)
class ComparisonResult:
    """Research screening outcome, not a guarantee."""

    network: str
    status: Literal[
        "pass",
        "fail",
        "inconclusive",
    ]
    failures: tuple[str, ...]
    unknowns: tuple[str, ...]
    is_projection: bool
    evidence_type: str
    source: str
    notes: str

    @property
    def passed(self) -> bool:
        """True only for a supported passing result."""

        return self.status == "pass"


def _compatibility_gap(
    profile: ProfileEvidence,
) -> str:
    """Explain the current evidence limitation."""

    return (
        "Evidence compatibility unverified: "
        "individual metric values do not establish "
        "simultaneous achievement under a common "
        "operating configuration."
    )


def compare_network(
    profile: ProfileEvidence,
    use_case: UseCase,
) -> ComparisonResult:
    """Screen application requirements against evidence.

    Numerical failures take precedence.

    A numerical match alone cannot establish PASS.
    The current evidence model does not certify
    simultaneous metric compatibility.

    Latency is one-way radio access latency only.
    This function does not evaluate application
    end-to-end latency or operational safety.
    """

    if not isinstance(profile, ProfileEvidence):
        raise TypeError(
            "profile must be ProfileEvidence"
        )

    if not isinstance(use_case, UseCase):
        raise TypeError(
            "use_case must be UseCase"
        )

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
                f"{label}: {actual} does not "
                f"meet {operator} {required}"
            )

    compatibility_gap = _compatibility_gap(
        profile
    )

    if failures:
        status = "fail"
    else:
        # Current profiles do not establish
        # simultaneous metric compatibility.
        status = "inconclusive"

    return ComparisonResult(
        network=profile.name,
        status=status,
        failures=tuple(failures),
        unknowns=tuple(unknowns),
        is_projection=profile.is_projection,
        evidence_type=profile.evidence_type,
        source=profile.source,
        notes=(
            profile.notes
            + " "
            + compatibility_gap
        ),
    )


def compare_all(
    profiles: tuple[ProfileEvidence, ...],
    use_case: UseCase,
) -> tuple[ComparisonResult, ...]:
    """Screen every supplied network profile."""

    return tuple(
        compare_network(profile, use_case)
        for profile in profiles
    )
