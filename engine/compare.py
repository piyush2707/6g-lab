"""Evidence-aware network requirement comparison."""

from dataclasses import dataclass
from typing import Literal

from engine.models import UseCase
from engine.profiles import (
    METRIC_FIELDS,
    ProfileEvidence,
)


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
    """Explain why a composite PASS is unsupported.

    Individual metric evidence does not establish
    that every metric can be achieved together.

    The current profile model does not contain an
    independently validated common operating
    configuration covering all required metrics.
    """

    missing = [
        metric
        for metric in METRIC_FIELDS
        if profile.get_metric_evidence(metric)
        is None
    ]

    if missing:
        return (
            "Evidence compatibility unverified: "
            "per-metric provenance is missing."
        )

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

    unknowns.append(compatibility_gap)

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
        notes=(
            profile.notes
            + " Composite capability is not "
            "established by numerical matches alone."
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
