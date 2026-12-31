"""Remote MCP server for 6G Lab."""

import os

from mcp.server.fastmcp import FastMCP

from tools.compare_networks import (
    compare_networks as run_comparison,
)


mcp = FastMCP(
    "6G Lab",
    stateless_http=True,
    json_response=True,
)


@mcp.tool()
def compare_networks(
    scenario: str | None = None,
    requirements: dict | None = None,
) -> dict:
    """Estimate whether an application meets network requirements.

    Compare 4G, 5G and projected 6G profiles.

    Provide exactly one input mode:

    1. A preset scenario:
       - remote_surgery
       - cloud_gaming
       - drone_fleet

    2. Custom requirements extracted from the user's idea.

    Custom requirement fields:

    - min_downlink_mbps: minimum downlink speed.
    - min_uplink_mbps: minimum uplink speed.
    - max_latency_ms: maximum one-way radio delay.
    - min_reliability: minimum delivery probability,
      expressed from 0 to 1.

    Omit unknown requirements or set them to null.
    Do not invent application requirements.

    Results may be pass, fail or inconclusive.

    Every result is a screening estimate.
    6G is projected, not measured.
    Standard targets are not typical user speeds.
    Radio delay is not end-to-end application delay.
    Never interpret a pass as a safety guarantee.
    """

    try:
        return run_comparison(
            scenario=scenario,
            requirements=requirements,
        )

    except ValueError as error:
        return {
            "error": str(error),
            "results": [],
            "disclaimer": (
                "No comparison was completed. "
                "Provide a valid scenario or valid "
                "custom requirements."
            ),
        }


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))

    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=port,
    )
