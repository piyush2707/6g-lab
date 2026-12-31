"""Evidence-aware network profiles for 6G Lab.

Values represent scoped research evidence, not guaranteed
deployment performance or end-to-end service levels.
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

EVIDENCE_TYPES = (
    "unknown",
    "historical_measurement",
    "standard_target",
    "research_projection",
)

METRIC_FIELDS = (
    "downlink_mbps",
    "uplink_mbps",
    "latency_ms",
    "reliability",
)


@dataclass(frozen=True)
class MetricEvidence:
    """Evidence associated with one specific network metric."""

    metric: str
    classification: str
    source: str
    scope: str

    def __post_init__(self):
        if self.metric not in METRIC_FIELDS:
            raise ValueError(
                f"Unsupported metric: {self.metric}"
            )

        if self.classification not in EVIDENCE_TYPES:
            raise ValueError(
                f"Unsupported evidence: "
                f"{self.classification}"
            )

        for field in ("source", "scope"):
            value = getattr(self, field)

            if (
                not isinstance(value, str)
                or not value.strip()
            ):
                raise ValueError(
                    f"{field} is required"
                )


@dataclass(frozen=True)
class ProfileEvidence:
    """Network profile containing possibly unknown metrics.

    Numerical values are scoped evidence examples.
    They are not necessarily simultaneous or achieved.
    """

    name: str
    downlink_mbps: Optional[float]
    uplink_mbps: Optional[float]
    latency_ms: Optional[float]
    reliability: Optional[float]
    is_projection: bool
    source: str
    evidence_type: str
    notes: str
    metric_evidence: tuple[MetricEvidence, ...] = ()

    def __post_init__(self):
        for field in (
            "name",
            "source",
            "evidence_type",
            "notes",
        ):
            value = getattr(self, field)

            if (
                not isinstance(value, str)
                or not value.strip()
            ):
                raise ValueError(
                    f"{field} is required"
                )

        if self.evidence_type not in EVIDENCE_TYPES:
            raise ValueError(
                "Invalid profile evidence type"
            )

        for field in METRIC_FIELDS:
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

            if (
                self.evidence_type
                != "research_projection"
            ):
                raise ValueError(
                    "6G evidence must be projected"
                )

        if not isinstance(
            self.metric_evidence, tuple
        ):
            raise ValueError(
                "metric_evidence must be a tuple"
            )

        seen = set()

        for evidence in self.metric_evidence:
            if not isinstance(
                evidence, MetricEvidence
            ):
                raise ValueError(
                    "Invalid metric evidence"
                )

            if evidence.metric in seen:
                raise ValueError(
                    f"Duplicate evidence: "
                    f"{evidence.metric}"
                )

            seen.add(evidence.metric)

            value = getattr(
                self, evidence.metric
            )

            if (
                value is None
                and evidence.classification
                != "unknown"
            ):
                raise ValueError(
                    "Missing values must be unknown"
                )

            if (
                value is not None
                and evidence.classification
                == "unknown"
            ):
                raise ValueError(
                    "Known values need evidence"
                )

        if self.metric_evidence:
            if seen != set(METRIC_FIELDS):
                raise ValueError(
                    "Evidence must cover all metrics"
                )

    @property
    def missing_metrics(self) -> tuple[str, ...]:
        """Return metrics without usable values."""
        return tuple(
            field
            for field in METRIC_FIELDS
            if getattr(self, field) is None
        )

    @property
    def is_complete(self) -> bool:
        """Whether all four metrics are available.

        Completeness does not establish real-world
        feasibility or compatible test conditions.
        """
        return not self.missing_metrics

    def get_metric_evidence(
        self, metric: str
    ) -> Optional[MetricEvidence]:
        """Return the evidence for one metric."""
        if metric not in METRIC_FIELDS:
            raise ValueError(
                f"Unsupported metric: {metric}"
            )

        for evidence in self.metric_evidence:
            if evidence.metric == metric:
                return evidence

        return None

    def to_network_profile(self) -> NetworkProfile:
        """Convert complete evidence for comparison.

        The conversion preserves the existing engine
        interface. Evidence limitations must still be
        considered when interpreting results.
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


# 4G / LTE
#
# No measurement dataset is accepted in this profile
# until its metric definitions and sampling context
# have been independently verified.
#
# Unknown values prevent unsupported comparisons.

FOUR_G = ProfileEvidence(
    name="4G",
    downlink_mbps=None,
    uplink_mbps=None,
    latency_ms=None,
    reliability=None,
    is_projection=False,
    source="Evidence verification pending",
    evidence_type="unknown",
    notes=(
        "No globally representative LTE measurement "
        "profile is established here. Throughput, "
        "one-way latency and packet reliability "
        "remain unknown pending verification."
    ),
    metric_evidence=(
        MetricEvidence(
            metric="downlink_mbps",
            classification="unknown",
            source="Verification pending",
            scope=(
                "No accepted comparable "
                "measurement dataset."
            ),
        ),
        MetricEvidence(
            metric="uplink_mbps",
            classification="unknown",
            source="Verification pending",
            scope=(
                "No accepted comparable "
                "measurement dataset."
            ),
        ),
        MetricEvidence(
            metric="latency_ms",
            classification="unknown",
            source="Verification pending",
            scope=(
                "Compatible one-way latency "
                "measurement unavailable."
            ),
        ),
        MetricEvidence(
            metric="reliability",
            classification="unknown",
            source="Verification pending",
            scope=(
                "Compatible packet delivery "
                "reliability unavailable."
            ),
        ),
    ),
)


# 5G / IMT-2020
#
# ITU-R M.2410 technical evaluation requirements.
#
# Throughput:
# Dense Urban enhanced mobile broadband.
#
# Latency:
# URLLC user-plane radio-interface evaluation.
#
# Reliability:
# Specified packet transmission under URLLC
# evaluation conditions.
#
# These characteristics come from different
# evaluation contexts.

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
        "IMT-2020 technical evaluation targets. "
        "Downlink and uplink use Dense Urban eMBB. "
        "Latency and reliability use URLLC evaluation "
        "conditions. Reliability is scoped packet "
        "delivery probability, not network uptime. "
        "This composite is not a measured deployment "
        "or an end-to-end service guarantee."
    ),
    metric_evidence=(
        MetricEvidence(
            metric="downlink_mbps",
            classification="standard_target",
            source=ITU_2020,
            scope=(
                "Section 4.3. Dense Urban eMBB "
                "user-experienced downlink rate."
            ),
        ),
        MetricEvidence(
            metric="uplink_mbps",
            classification="standard_target",
            source=ITU_2020,
            scope=(
                "Section 4.3. Dense Urban eMBB "
                "user-experienced uplink rate."
            ),
        ),
        MetricEvidence(
            metric="latency_ms",
            classification="standard_target",
            source=ITU_2020,
            scope=(
                "Section 4.9. URLLC user-plane "
                "radio-interface latency target. "
                "Not application end-to-end "
                "or round-trip latency."
            ),
        ),
        MetricEvidence(
            metric="reliability",
            classification="standard_target",
            source=ITU_2020,
            scope=(
                "Section 4.10. Probability of "
                "successful delivery of a "
                "32-byte layer-2 PDU within "
                "1 ms at coverage edge under "
                "specified Urban Macro URLLC "
                "evaluation conditions."
            ),
        ),
    ),
)


# 6G / IMT-2030
#
# ITU-R M.2160-0 framework research objectives.
#
# The selected downlink value is an example
# user-experienced data-rate objective.
#
# The selected latency and reliability values
# are radio-interface research objectives.
#
# Uplink is deliberately not inferred.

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
        "Selected IMT-2030 framework research "
        "examples: 300 Mbps user-experienced "
        "downlink, 1 ms over-the-air latency "
        "and 99.999% radio-interface reliability. "
        "These are research objectives, not "
        "achieved or guaranteed performance. "
        "Uplink remains unknown. The selected "
        "examples do not establish simultaneous "
        "achievement or application feasibility."
    ),
    metric_evidence=(
        MetricEvidence(
            metric="downlink_mbps",
            classification="research_projection",
            source=ITU_2030,
            scope=(
                "Section 4.2, capability 2. "
                "300 Mbps selected from example "
                "user-experienced data-rate "
                "research objectives."
            ),
        ),
        MetricEvidence(
            metric="uplink_mbps",
            classification="unknown",
            source=ITU_2030,
            scope=(
                "No compatible directional uplink "
                "value selected from the framework. "
                "Not inferred from downlink."
            ),
        ),
        MetricEvidence(
            metric="latency_ms",
            classification="research_projection",
            source=ITU_2030,
            scope=(
                "Section 4.2, capability 7. "
                "1 ms selected from the published "
                "0.1 to 1 ms over-the-air "
                "research target range. Not "
                "end-to-end application latency."
            ),
        ),
        MetricEvidence(
            metric="reliability",
            classification="research_projection",
            source=ITU_2030,
            scope=(
                "Section 4.2, capability 8. "
                "99.999% selected from the "
                "radio-interface reliability "
                "research objective range. "
                "Not general service uptime."
            ),
        ),
    ),
)


NETWORK_PROFILES = (
    FOUR_G,
    FIVE_G,
    SIX_G,
)


def get_profile(name: str) -> ProfileEvidence:
    """Look up a network by generation name."""

    if not isinstance(name, str):
        raise ValueError(
            "Network name must be a string"
        )

    normalized = name.strip().upper()

    for profile in NETWORK_PROFILES:
        if profile.name.upper() == normalized:
            return profile

    raise ValueError(
        f"Unknown network: {name}. "
        "Supported networks: 4G, 5G, 6G"
    )


def list_profiles() -> tuple[ProfileEvidence, ...]:
    """Return all available network evidence."""

    return NETWORK_PROFILES
