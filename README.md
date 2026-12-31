# 6G Lab

**Explore how applications might behave across 4G, 5G, and projected 6G networks — directly from AI assistants.**

6G Lab is an open-source network research and comparison engine exposed through the Model Context Protocol (MCP).

Instead of manually studying networking specifications, users can describe an application to an AI assistant and compare its network requirements against available network profiles.

The objective is to make telecommunications research more accessible, transparent, and interactive.

**Version:** V0.1.0  
**License:** MIT  
**Author:** Welvox

---

## What is 6G Lab?

6G Lab connects telecommunications research with conversational AI.

It provides structured network models that AI assistants can use to investigate questions such as:

- Could this application operate on 4G?
- Which requirements might 5G satisfy?
- What capabilities might future 6G networks provide?
- Which network requirements remain unknown?
- Why does a network profile fail a particular requirement?
- Which comparisons cannot be determined from available evidence?

Rather than treating every network generation as a single speed number, 6G Lab evaluates individual application requirements against separately modeled network characteristics.

The engine is designed around three principles:

1. **Evidence before assumptions.**
2. **Transparent comparisons before confident predictions.**
3. **Unknown results are preferable to invented answers.**

---

## How it works

```text
┌──────────────────────────┐
│          User            │
│                          │
│ Describes an application │
└─────────────┬────────────┘
              │
              ▼
┌──────────────────────────┐
│       AI Assistant       │
│                          │
│ Claude or MCP client     │
└─────────────┬────────────┘
              │
              │ MCP request
              ▼
┌──────────────────────────┐
│       6G Lab Server      │
│                          │
│ Structured MCP tools     │
└─────────────┬────────────┘
              │
              ▼
┌──────────────────────────┐
│     Comparison Engine    │
│                          │
│ Requirements and checks  │
└─────────────┬────────────┘
              │
              ▼
┌──────────────────────────┐
│     Network Profiles     │
│                          │
│ 4G · 5G · Projected 6G    │
└─────────────┬────────────┘
              │
              ▼
┌──────────────────────────┐
│     Structured Result    │
│                          │
│ PASS · FAIL ·            │
│ INCONCLUSIVE             │
└──────────────────────────┘
```

The server returns structured information that an AI assistant can explain in natural language.

---

## Example applications

### Remote surgery

Investigate the communication characteristics that might be relevant to a hypothetical remote surgery application.

The engine does not certify medical systems, establish clinical safety, or authorize real-world operation.

### Cloud gaming

Explore how bandwidth and latency requirements affect a hypothetical cloud gaming configuration.

The comparison can distinguish between different requirements rather than assuming that a fast connection guarantees a responsive gaming experience.

### Drone fleet

Explore communication requirements for hypothetical coordinated drone systems.

The engine does not provide flight authorization, operational safety certification, or validated control-system performance.

### Future applications

The architecture can support additional scenarios as their requirements and evidence become available.

---

## Comparison outcomes

6G Lab uses three possible comparison outcomes.

| Result | Meaning |
|---|---|
| `PASS` | The available modeled characteristics satisfy all evaluated requirements. |
| `FAIL` | At least one evaluated requirement is not satisfied. |
| `INCONCLUSIVE` | Missing information prevents a complete comparison and no evaluated requirement has already failed. |

### Why inconclusive matters

Telecommunications research frequently contains incomplete information.

For example, a network profile may contain a bandwidth value while lacking a comparable latency or reliability measurement.

6G Lab should not silently replace missing information with guesses.

An inconclusive result means that additional evidence is required.

### A pass is not a guarantee

A passing comparison means that the modeled requirements were satisfied.

It does **not** establish that:

- A real network deployment will perform identically.
- An application will work under every operating condition.
- A network meets production service-level agreements.
- A safety-critical application is certified.
- A future network generation has already achieved its projected capabilities.

---

## Network generations

### 4G

4G profiles provide a historical comparison point.

Real-world performance can vary according to:

- Radio conditions.
- Spectrum availability.
- Network congestion.
- Device capabilities.
- Operator configuration.
- Deployment architecture.

A modeled profile must not be interpreted as a universal 4G experience.

### 5G

5G introduces a different set of network capabilities and standardized performance objectives.

However, standardized objectives are not necessarily equivalent to ordinary consumer measurements.

The engine should distinguish between:

- Standardized targets.
- Research measurements.
- Deployment measurements.
- Application requirements.

### 6G

Within this project, 6G represents **future-oriented research and projections**.

It is not a measurement of an operational 6G consumer network.

All modeled 6G characteristics must be interpreted as projections unless their evidence classification and research context explicitly establish otherwise.

6G Lab does not claim to measure actual 6G network speed.

---

## Evidence policy

The credibility of 6G Lab depends on how its network values are sourced and interpreted.

The project distinguishes between the following evidence categories.

| Category | Description |
|---|---|
| Measured | Values reported from an identified measurement context. |
| Standardized target | Performance objectives defined by standards or requirements documents. |
| Application requirement | A requirement associated with a particular application configuration. |
| Projection | A future-oriented research estimate or objective. |
| Unknown | Information that is not currently available or sufficiently supported. |

The project's evidence documentation is located at:

```text
docs/sources.md
```

### Evidence rules

- Network values must have traceable sources.
- Sources must support the specific metric being represented.
- Different latency definitions must not be treated as interchangeable.
- Application requirements must not be represented as network measurements.
- Future projections must not be presented as achieved performance.
- Missing values should remain unknown.
- Evidence limitations should remain visible to users.

### Current evidence status

V0.1.0 establishes the comparison architecture and evidence policy.

The existing numerical network profiles and scenario requirements still require a dedicated source-by-source verification audit before they should be treated as validated research data.

Until that audit is completed, use the project as an experimental comparison framework rather than an authoritative telecommunications dataset.

---

## MCP integration

6G Lab uses the Model Context Protocol to expose its comparison functionality to compatible AI clients.

The current server provides the `compare_networks` tool.

### Tool: `compare_networks`

The tool accepts either a supported preset scenario or a custom application requirements object.

Available preset scenario identifiers include:

```text
remote_surgery
cloud_gaming
drone_fleet
```

Custom application requirements can be supplied through the structured tool interface supported by the server.

### Example conversation

A user might ask their connected AI assistant:

> Use 6G Lab to compare the network requirements of a hypothetical cloud gaming application across the available network profiles. Explain which comparisons pass, fail, or remain inconclusive, and identify any missing evidence.

The AI assistant can use the MCP tool to retrieve structured comparison results.

The assistant should explain the results without expanding the evidence beyond what the tool provides.

### MCP endpoint

The server exposes its streamable HTTP MCP endpoint at:

```text
/mcp
```

For a local server using the default port:

```text
http://localhost:8000/mcp
```

For a deployed server:

```text
https://YOUR-SERVICE-URL/mcp
```

Replace `YOUR-SERVICE-URL` with the actual hostname assigned to your deployment.

MCP connection configuration varies by client. Use the client's documentation for connecting to a remote streamable HTTP MCP server.

The core comparison engine does not require an AI provider API key.

---

## Project architecture

6G Lab separates application requirements, network evidence, comparison logic, and server integration.

```text
Application scenarios
        │
        ▼
Requirements validation
        │
        ▼
Comparison engine ◄──── Network profiles
        │
        ▼
Structured results
        │
        ▼
MCP tool interface
        │
        ▼
AI assistant
```

### Design principles

**Separation of concerns**

Network profiles, scenario definitions, comparison logic, and transport integration are maintained separately.

**Explicit uncertainty**

Unknown evidence should remain unknown rather than being converted into artificial defaults.

**Transparent calculations**

Latency calculations and requirement checks are kept in dedicated Python modules.

**Minimal dependencies**

The project avoids unnecessary external dependencies and does not require external AI APIs to perform its core comparisons.

**Extensibility**

New scenarios, network profiles, and MCP tools can be introduced without redesigning the entire comparison engine.

---

## Repository structure

```text
6g-lab/
│
├── engine/
│   ├── __init__.py
│   ├── models.py
│   ├── profiles.py
│   ├── latency.py
│   └── compare.py
│
├── scenarios/
│   ├── remote_surgery.json
│   ├── cloud_gaming.json
│   └── drone_fleet.json
│
├── tools/
│   ├── __init__.py
│   └── compare_networks.py
│
├── tests/
│   └── test_compare.py
│
├── docs/
│   └── sources.md
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── server.py
├── requirements.txt
├── render.yaml
├── .gitignore
├── LICENSE
└── README.md
```

---

## Core modules

### `engine/models.py`

Defines the project's core data models and validation rules.

Responsibilities include:

- Representing network profiles.
- Representing application use cases.
- Representing individual comparison checks.
- Validating numeric characteristics.
- Preventing invalid reliability values.
- Preserving evidence information.

### `engine/profiles.py`

Defines the available network evidence profiles and profile lookup functionality.

The current architecture includes:

- 4G evidence.
- 5G evidence.
- Projected 6G evidence.

### `engine/latency.py`

Contains latency composition helpers.

The module distinguishes between one-way latency components and round-trip calculations.

It does not assume that the outbound and return paths are necessarily identical.

### `engine/compare.py`

Evaluates application requirements against network profiles.

The comparison engine is responsible for:

- Individual requirement checks.
- Pass and fail outcomes.
- Inconclusive outcomes.
- Missing information.
- Comparisons across available profiles.

### `scenarios/`

Contains JSON-based application scenarios.

Each scenario can describe its purpose, requirements, evidence, and research limitations.

### `tools/compare_networks.py`

Provides the structured interface between scenario inputs and the comparison engine.

### `server.py`

Exposes the implemented tools through the MCP server using streamable HTTP.

### `tests/test_compare.py`

Contains automated unit tests for network comparison behavior, profile validation, and latency calculations.

### `docs/sources.md`

Documents the project's evidence classifications, sourcing expectations, research limitations, and metric interpretation policy.

---

## Run locally

Local execution is optional.

Users connecting to an already deployed compatible MCP endpoint do not need to run the server locally.

Developers who want to execute the project on a Python-capable environment can follow these instructions.

### Requirements

- Python 3.10 or newer.
- Dependencies listed in `requirements.txt`.

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Start the server

```bash
python server.py
```

The default local endpoint is:

```text
http://localhost:8000/mcp
```

The server uses the `PORT` environment variable when it is provided by the hosting environment.

### Environment variables

| Variable | Required | Purpose |
|---|---|---|
| `PORT` | No | Overrides the default server port. |

No external AI API key is required for the current comparison engine.

---

## Deploy with Render

The repository includes a `render.yaml` Blueprint for deploying the MCP server.

### Deployment steps

1. Sign in to Render.
2. Create a new Blueprint.
3. Connect your GitHub account.
4. Select the `6g-lab` repository.
5. Review the detected service configuration.
6. Confirm the deployment.
7. Wait for the build and deployment to finish.
8. Copy the generated service URL.
9. Append `/mcp` to the service URL.
10. Configure a compatible MCP client to connect to the endpoint.

### Deployment configuration

The included Blueprint configures:

- A Python web service.
- Dependency installation from `requirements.txt`.
- Server startup through `python server.py`.
- Python runtime selection.
- Automatic deployment configuration.

Hosting availability, pricing, sleep behavior, resource limits, and public accessibility depend on the hosting provider and selected plan.

### Security notice

V0.1.0 does not implement authentication, authorization, rate limiting, or production access controls.

Do not deploy the current server as an unrestricted production service.

Before exposing the endpoint to untrusted public traffic, implement and verify appropriate protections, including:

- Authentication.
- Authorization.
- Rate limiting.
- Request size limits.
- Abuse monitoring.
- Deployment-specific access controls.
- Appropriate network and origin protections.

Do not submit confidential, regulated, or safety-critical operational information to an unsecured instance.

---

## Testing

6G Lab includes automated tests using Python's standard `unittest` framework.

### Run all tests

```bash
python -m unittest discover -s tests
```

### Check Python syntax

```bash
python -m compileall -q engine tools tests server.py
```

### Continuous integration

GitHub Actions automatically runs the configured checks when changes are pushed or submitted through pull requests.

The workflow covers:

- Python 3.10.
- Python 3.11.
- Python 3.12.
- Dependency installation.
- Syntax compilation.
- Unit test execution.

Workflow definition:

```text
.github/workflows/tests.yml
```

Passing automated tests confirms that the tested software behavior works as expected under those test conditions.

It does not independently validate the scientific accuracy of every network evidence value.

---

## Roadmap

### V0.1.0 — Foundation

**Implemented scope**

- Python network comparison engine.
- Structured network models.
- Network evidence profiles.
- Application scenario definitions.
- Latency calculation helpers.
- Pass, fail, and inconclusive outcomes.
- `compare_networks` MCP tool.
- Streamable HTTP MCP server.
- Automated tests.
- GitHub Actions continuous integration.
- Render deployment configuration.
- MIT license.
- Evidence policy documentation.

### V0.2.0 — Application simulation

**Planned, not implemented**

Potential capabilities:

- `simulate_app`
- More detailed application workload descriptions.
- Additional scenario modeling.
- Explicit separation of simulation assumptions from sourced evidence.
- More informative comparison explanations.

Any future simulation must clearly identify its assumptions and must not present synthetic output as measured network performance.

### V0.3.0 — Bottleneck analysis

**Planned, not implemented**

Potential capabilities:

- `find_bottleneck`
- Identification of limiting modeled requirements.
- Missing-evidence explanations.
- More detailed requirement-level diagnostics.
- Structured recommendations for additional research.

### V0.4.0 — Future network design exploration

**Planned, not implemented**

Potential capabilities:

- `design_for_6g`
- Exploration of hypothetical network capability requirements.
- Comparison of alternative application designs.
- Explicit projection and assumption labeling.
- Research-oriented design explanations.

### V0.5.0 — Interactive research experience

**Planned, not implemented**

Potential capabilities:

- A mobile-friendly website.
- Interactive comparison visualization.
- Educational challenges.
- `run_challenge`
- Scenario-based research exercises.
- More accessible explanations for non-specialists.

Challenge evaluation logic and any future ranking tests should remain private when their publication would compromise the intended challenge evaluation.

### Future direction

The roadmap is exploratory.

Features, version numbering, implementation details, and release order may change as the project develops.

---

## Scientific limitations

6G Lab is an experimental software project.

It is not:

- A physical network measurement system.
- A telecommunications certification platform.
- A network deployment benchmark.
- A guaranteed performance predictor.
- A clinical validation system.
- A flight safety or authorization system.
- An authoritative source of achieved 6G performance.

The quality of its results depends on:

- The accuracy of the underlying evidence.
- The applicability of the evidence to the scenario.
- The completeness of application requirements.
- The comparability of metric definitions.
- The correctness of the implementation.

Real-world network behavior may differ substantially from modeled results.

---

## Contributing

Contributions that improve technical correctness and evidence quality are particularly valuable.

Useful areas include:

- Source verification.
- Telecommunications standards interpretation.
- Latency metric definitions.
- Network evidence classification.
- Python validation.
- Unit testing.
- MCP integration.
- Documentation.
- Accessibility.
- Mobile-friendly research interfaces.

### Contribution principles

1. Prefer primary or authoritative sources when possible.
2. Explain why a source supports a specific metric.
3. Distinguish requirements from measured results.
4. Preserve unknown values when evidence is unavailable.
5. Add or update tests when changing comparison behavior.
6. Avoid presenting future projections as achieved capabilities.
7. Document assumptions and limitations clearly.

---

## License

6G Lab is released under the MIT License.

See [LICENSE](LICENSE) for the complete license text.

---

## Project status

**V0.1.0 — Experimental foundation**

The project establishes a working software architecture for evidence-aware network comparison through MCP.

Further evidence verification, security hardening, and research validation are necessary before authoritative or production use.

---

**Built by Piyush.**

*Explore possibilities. Preserve uncertainty. Let evidence lead.*
