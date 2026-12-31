"""Latency calculations for 6G Lab.

All delays are expressed in milliseconds (ms).

Radio delay is only one component of end-to-end
latency. Additional components must be supplied
explicitly when they are known.
"""

from math import isfinite
from numbers import Real


def _delay(value, field):
    """Validate a delay in milliseconds."""

    if (
        isinstance(value, bool)
        or not isinstance(value, Real)
    ):
        raise ValueError(
            f"{field} must be a finite, "
            "non-negative number"
        )

    if not isfinite(value) or value < 0:
        raise ValueError(
            f"{field} must be finite and non-negative"
        )

    return value


def one_way_latency(
    radio_ms,
    transport_ms=0.0,
    processing_ms=0.0,
    queueing_ms=0.0,
):
    """Calculate modeled one-way end-to-end latency.

    Components:
        radio_ms:
            One-way radio access delay.

        transport_ms:
            One-way delay through the remaining
            transport network.

        processing_ms:
            Relevant processing delay along
            this direction.

        queueing_ms:
            Additional modeled queueing delay.

    Returns:
        Total one-way latency in milliseconds.

    Note:
        Default zero values mean that no additional
        delay has been modeled. They do not mean
        real networks have zero additional delay.
    """

    return sum((
        _delay(radio_ms, "radio_ms"),
        _delay(transport_ms, "transport_ms"),
        _delay(processing_ms, "processing_ms"),
        _delay(queueing_ms, "queueing_ms"),
    ))


def round_trip_latency(
    outbound_ms,
    return_ms,
):
    """Calculate modeled round-trip latency.

    Arguments:
        outbound_ms:
            Complete one-way delay in the
            outbound direction.

        return_ms:
            Complete one-way delay in the
            return direction.

    Returns:
        Combined round-trip latency in milliseconds.

    Note:
        The two directions are supplied separately
        because their delays need not be identical.
    """

    return (
        _delay(outbound_ms, "outbound_ms")
        + _delay(return_ms, "return_ms")
    )
