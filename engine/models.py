"""Immutable, validated data models for 6G Lab."""

from dataclasses import dataclass
from math import isfinite
from numbers import Real


def _text(value, field):
    """Require a non-empty string."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(
            f"{field} must be a non-empty string"
        )


def _number(value, field, maximum=None):
    """Require a finite, non-negative real number."""
    if isinstance(value, bool) or not isinstance(value, Real):
        raise ValueError(
            f"{field} must be a finite number"
        )

    if not isfinite(value) or value < 0:
        raise ValueError(
            f"{field} must be finite and non-negative"
        )

    if maximum is not None and value > maximum:
        raise ValueError(
            f"{field} must be at most {maximum}"
        )


@dataclass(frozen=True)
class NetworkProfile:
    """A sourced network profile used for estimation.

    Speeds are in Mbps.
    Latency is one-way radio delay in milliseconds.
    Reliability is a fraction between 0 and 1.
    """

    name: str
    downlink_mbps: float
    uplink_mbps: float
    latency_ms: float
    reliability: float
    is_projection: bool
    source: str

    def __post_init__(self):
        _text(self.name, "name")
        _text(self.source, "source")

        _number(
            self.downlink_mbps, "downlink_mbps"
        )
        _number(
            self.uplink_mbps, "uplink_mbps"
        )
        _number(
            self.latency_ms, "latency_ms"
        )
        _number(
            self.reliability, "reliability", 1
        )

        if type(self.is_projection) is not bool:
            raise ValueError(
                "is_projection must be a boolean"
            )

        if (
            self.name.strip().upper() == "6G"
            and not self.is_projection
        ):
            raise ValueError(
                "6G profiles must be marked as projections"
            )


@dataclass(frozen=True)
class UseCase:
    """Application requirements to compare against a network.

    Speeds are in Mbps.
    Latency is the maximum acceptable one-way radio
    delay in milliseconds.
    Reliability is a minimum fraction between 0 and 1.
    """

    name: str
    min_downlink_mbps: float
    min_uplink_mbps: float
    max_latency_ms: float
    min_reliability: float
    description: str

    def __post_init__(self):
        _text(self.name, "name")
        _text(self.description, "description")

        _number(
            self.min_downlink_mbps,
            "min_downlink_mbps",
        )
        _number(
            self.min_uplink_mbps,
            "min_uplink_mbps",
        )
        _number(
            self.max_latency_ms,
            "max_latency_ms",
        )
        _number(
            self.min_reliability,
            "min_reliability",
            1,
        )


@dataclass(frozen=True)
class CheckResult:
    """Estimated outcome of comparing a use case and network.

    Passing means the selected profile meets the modeled
    requirements. It does not guarantee real-world operation.
    """

    network: str
    passed: bool
    failures: tuple[str, ...]
    is_projection: bool

    def __post_init__(self):
        _text(self.network, "network")

        if type(self.passed) is not bool:
            raise ValueError(
                "passed must be a boolean"
            )

        if type(self.is_projection) is not bool:
            raise ValueError(
                "is_projection must be a boolean"
            )

        if not isinstance(self.failures, tuple):
            raise ValueError(
                "failures must be a tuple"
            )

        for failure in self.failures:
            _text(failure, "failure")

        if self.passed != (len(self.failures) == 0):
            raise ValueError(
                "passed must be true exactly "
                "when failures is empty"
            )

        if (
            self.network.strip().upper() == "6G"
            and not self.is_projection
        ):
            raise ValueError(
                "6G results must be marked as projections"
            )
