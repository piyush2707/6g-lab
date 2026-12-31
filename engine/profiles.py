"""Source-backed network assumptions for 6G Lab.

These profiles describe different evidence types.
They must not be interpreted as equivalent measurements
or guaranteed real-world performance.
"""

from dataclasses import dataclass
from math import isfinite
from numbers import Real
from typing import Optional

from engine.models import NetworkProfile


ITU_2020 = (
    "https://www.itu.int/dms_pub/itu-r/opb/rep/"
    "R-REP-M.2410-2017-PDF-E.pdf"
)

ITU_2030 = (
    "https://www.itu.int/dms_pubrec/itu-r/rec/m/"
    "R-REC-M.2160-0-202311-I!!PDF-E.pdf"
)

LTE_STUDY = (
    "https://www-users.cse.umn.edu/~fengqian/"
    "paper/lte_mobisys12.pdf"
)


@dataclass(frozen=True)
class ProfileEvidence:
    """Network evidence, including unavailable metrics."""

    name: str
    downlink_mbps: Optional[float]
    uplink_mbps: Optional[float]
    latency_ms: Optional[float]
    reliability: Optional[float]
    is_projection: bool
    source: str
    evidence_type: str
    notes: str

    def __post_init__(self):
        for field in (
            "name", "source", "evidence_type", "notes"
        ):
            value = getattr(self, field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field} is required")

        for field in (
            "downlink_mbps",
            "uplink_mbps",
            "latency_ms",
            "reliability",
        ):
            value = getattr(self, field)

            if value is None:
                continue

            if (
                isinstance(value, bool)
                or not isinstance(value, Real)
                or not isfinite(value)
                or value < 0
            ):
                raise ValueError(
                    f"Invalid metric: {field}"
                )

        if (
            self.reliability is not None
            and self.reliability > 1
        ):
            raise ValueError(
                "Reliability cannot exceed 1"
            )

        if type(self.is_projection) is not bool:
            raise ValueError(
                "is_projection must be a boolean"
            )

        if self.name.upper() == "6G":
            if not self.is_projection:
                raise ValueError(
                    "6G must be marked as projected"
                )

    @property
    def missing_metrics(self) -> tuple[str, ...]:
        """Return metrics without verified values."""
        fields = (
            "downlink_mbps",
            "uplink_mbps",
            "latency_ms",
            "reliability",
        )

        return tuple(
            field for field in fields
            if getattr(self, field) is None
        )

    @property
    def is_complete(self) -> bool:
        """Whether all four metrics are available."""
        return not self.missing_metrics

    def to_network_profile(self) -> NetworkProfile:
        """Convert only complete evidence to a profile.

        Completeness does not imply that the metrics
        share identical evaluation conditions.
        """
        if not self.is_complete:
            raise ValueError(
                f"{self.name} has missing metrics: "
                + ", ".join(self.missing_metrics)
            )

        return NetworkProfile(
            name=self.name,
            downlink_mbps=self.downlink_mbps,
            uplink_mbps=self.uplink_mbps,
            latency_ms=self.latency_ms,
            reliability=self.reliability,
            is_projection=self.is_projection,
            source=self.source,
        )


# Historical commercial LTE measurements.
# Median throughput reported in the published study.
# This is not a current global 4G benchmark.

FOUR_G = ProfileEvidence(
    name="4G",
    downlink_mbps=13.0,
    uplink_mbps=6.0,
    latency_ms=None,
    reliability=None,
    is_projection=False,
    source=LTE_STUDY,
    evidence_type="historical_measurement",
    notes=(
        "Published commercial LTE median throughput. "
        "Compatible one-way radio latency and packet "
        "reliability are not established here."
    ),
)


# IMT-2020 technical evaluation requirements.
# Throughput: dense urban eMBB.
# Latency and reliability: URLLC.
# These are scenario-specific standard targets,
# not measured everyday user performance.

FIVE_G = ProfileEvidence(
    name="5G",
    downlink_mbps=100.0,
    uplink_mbps=50.0,
    latency_ms=1.0,
    reliability=1 - 10 ** -5,
    is_projection=False,
    source=ITU_2020,
    evidence_type="standard_target",
    notes=(
        "Composite IMT-2020 evaluation targets. "
        "Throughput uses dense urban eMBB; latency "
        "and reliability use URLLC. Reliability "
        "applies to a specified small packet and "
        "delivery deadline, not general uptime."
    ),
)


# IMT-2030 framework research examples.
# Conservative selected examples from published
# ranges. These are not final deployment values.

SIX_G = ProfileEvidence(
    name="6G",
    downlink_mbps=300.0,
    uplink_mbps=None,
    latency_ms=1.0,
    reliability=1 - 10 ** -5,
    is_projection=True,
    source=ITU_2030,
    evidence_type="research_projection",
    notes=(
        "Selected IMT-2030 research examples: "
        "300 Mbps user-experienced downlink, "
        "1 ms radio latency and 0.99999 reliability. "
        "These are research targets, not guaranteed "
        "performance. Uplink is left unknown rather "
        "than inferred from downlink."
    ),
)


NETWORK_PROFILES = (
    FOUR_G,
    FIVE_G,
    SIX_G,
)


def get_profile(name: str) -> ProfileEvidence:
    """Look up a network by its exact generation name."""

    if not isinstance(name, str):
        raise ValueError("Network name must be a string")

    normalized = name.strip().upper()

    for profile in NETWORK_PROFILES:
        if profile.name.upper() == normalized:
            return profile

    raise ValueError(
        f"Unknown network: {name}. "
        "Supported networks: 4G, 5G, 6G"
    )


def list_profiles() -> tuple[ProfileEvidence, ...]:
    """Return all available evidence profiles."""

    return NETWORK_PROFILES
