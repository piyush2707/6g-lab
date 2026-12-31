# 6G Lab — Sources and Evidence

6G Lab is an open-source educational and research
project for screening application connectivity
requirements against network evidence and
future telecommunications capabilities.

It is not a network certification system,
clinical validation platform, aviation safety
system, or commercial performance guarantee.

## 1. Evidence classification

Every numerical value must be traceable to a
publicly identifiable source.

### Measured

Values obtained through documented experiments,
field measurements, trials or published datasets.

Measured performance depends on:

- Location
- Device
- Operator
- Spectrum
- Network load
- Measurement methodology
- Environmental conditions

A measurement must not be generalized into
universal network performance.

### Standardized target

A technical performance objective or requirement
published by a recognized standards organization.

A standardized target is not a guarantee of
commercial performance.

Different targets may apply to different usage
scenarios and test environments.

### Application requirement

A connectivity requirement documented by an
application provider, manufacturer, researcher
or standards organization.

Application requirements may depend on:

- Workload
- Resolution
- Frame rate
- Control mode
- Architecture
- Measurement methodology
- Operating environment

Application requirements must not automatically
be interpreted as radio-interface requirements.

### Research projection

A future capability, proposed objective, research
target or forward-looking assumption.

All 6G network profiles in this project must
remain explicitly identified as projected
capabilities.

Research projections are not commercial
performance guarantees.

### Unknown

A metric for which sufficient compatible
evidence has not been established.

Unknown values must remain null.

Unknown does not mean:

- Zero
- Failure
- Unlimited performance
- Satisfied requirement
- Missing requirement satisfied

## 2. Core telecommunications sources

### ITU — IMT-2020 framework

Organization: International Telecommunication Union

Document: Recommendation ITU-R M.2083-0

Title: IMT Vision — Framework and overall
objectives of the future development of IMT
for 2020 and beyond.

URL:

https://www.itu.int/rec/R-REC-M.2083-0-201509-I/en

Classification: Framework and standardized
objectives.

Potential relevance:

- IMT-2020 development objectives
- Usage scenarios
- Performance capabilities
- Technology-independent vision

### ITU — IMT-2020 technical requirements

Organization: International Telecommunication Union

Document: Report ITU-R M.2410-0

Title: Minimum requirements related to
technical performance for IMT-2020
radio interface(s).

URL:

https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-M.2410-2017-PDF-E.pdf

Classification: Standardized technical
requirements.

The following values are relevant reference
requirements, not measurements of every
commercial 5G deployment.

| Metric | Reference value |
|---|---:|
| User-experienced downlink | 100 Mbps |
| User-experienced uplink | 50 Mbps |
| eMBB user-plane latency | 4 ms |
| URLLC user-plane latency | 1 ms |
| URLLC reliability | 99.999% |

The user-experienced data rate requirements
and latency/reliability requirements apply
under their respective documented evaluation
conditions.

The user-plane latency definition is one-way
radio-interface delivery under specified
conditions.

Do not assume that the best value from every
usage scenario is simultaneously achievable
in one deployment.

### ITU — IMT-2030 framework

Organization: International Telecommunication Union

Document: Recommendation ITU-R M.2160-0

Title: Framework and overall objectives of
the future development of IMT for 2030
and beyond.

URL:

https://www.itu.int/dms_pubrec/itu-r/rec/m/R-REC-M.2160-0-202311-I%21%21PDF-E.pdf

Classification: Future framework and
research projections.

Relevant capability ranges:

| Metric | Research target |
|---|---:|
| User-experienced data rate | 300–500 Mbps |
| Radio latency | 0.1–1 ms |
| Reliability | 99.999–99.99999% |
| Peak data rate | 50–200 Gbps |

These are future capability ranges.

They are not:

- Measured commercial 6G performance
- Guaranteed device performance
- Universal simultaneous operating conditions
- Final minimum technical requirements

The direction of a data-rate value must
not be invented when the selected source
does not establish it.

### ITU — IMT-2030 capability overview

Organization: International Telecommunication Union

URL:

https://www.itu.int/imt-2030/

Classification: Official framework summary.

Potential relevance:

- Enhanced capabilities
- New capabilities
- Research objectives
- Future usage scenarios
- IMT-2030 development direction

The detailed recommendation remains the
preferred source for numerical evidence.

### 3GPP

Organization: 3rd Generation Partnership Project

URL:

https://www.3gpp.org/

Potential relevance:

- LTE specifications
- 5G system specifications
- Technical reports
- Application-specific connectivity
- UAV communication requirements

Classification depends on the individual
document.

Every numerical entry must identify the
specific report, version, section or table.

### GSMA

Organization: GSMA

URL:

https://www.gsma.com/

Potential relevance:

- Mobile industry research
- Deployment information
- Connectivity studies
- Network adoption

Classification depends on the publication.

### IEEE

Organization: Institute of Electrical and
Electronics Engineers.

URL:

https://www.ieee.org/

Potential relevance:

- Peer-reviewed research
- Wireless communications
- Future architectures
- Experimental performance

Classification depends on the publication.

## 3. Application evidence sources

### Cloud gaming

Source: NVIDIA GeForce NOW system requirements.

URL:

https://www.nvidia.com/en-us/geforce-now/system-reqs/

Classification: Application requirements.

Relevant dimensions:

- Streaming configuration
- Resolution
- Frame rate
- Internet bandwidth
- Service-specific guidance

These requirements apply to the documented
service and configuration.

They do not establish universal requirements
for every cloud gaming platform.

Data-center latency must not be silently
reclassified as one-way radio latency.

### Remote surgery

Potential evidence sources:

- Peer-reviewed clinical research
- Medical robotics studies
- Telecommunications research
- Published experimental results

Classification depends on the individual study.

The current project does not establish a
universal remote surgery connectivity
requirement.

A network profile passing a numerical
screening does not establish:

- Clinical safety
- Regulatory approval
- Surgical suitability
- Patient safety
- Operational reliability

6G Lab must not be used to make
clinical decisions.

### Drone fleet connectivity

Source: 3GPP TS 22.125, Release 17.

Version: 17.7.0.

Title: Unmanned Aerial System support in 3GPP.

URL:

https://www.etsi.org/deliver/etsi_ts/122100_122199/122125/17.07.00_60/ts_122125v170700p.pdf

Section: 7.2.

Table: 7.2-1.

Control mode: Direct stick steering.

Classification: Application-layer
technical requirements.

| Metric | Reference value |
|---|---:|
| Typical message interval | 40 ms |
| End-to-end latency | 40 ms |
| Application reliability | 99.9% |
| Maximum UAV ground speed | 60 km/h |

These values describe the specified
command-and-control scenario.

They do not directly establish:

- One-way radio access latency
- Standalone radio-link reliability
- Sustained directional throughput
- Aggregate fleet capacity
- Universal UAV requirements

6G Lab must not be used for flight
authorization, aircraft operation,
navigation or safety certification.

## 4. Metric definitions

### Downlink throughput

Unit: Mbps.

Direction: Network to device.

Distinguish between:

- Peak data rate
- User-experienced data rate
- Sustained application throughput
- Measured throughput
- Aggregate capacity

These are not interchangeable.

### Uplink throughput

Unit: Mbps.

Direction: Device to network.

Uplink requirements must be evaluated
independently from downlink requirements.

Do not infer uplink performance from
downlink performance.

### Latency

Unit: milliseconds (ms).

Possible definitions:

- One-way latency
- Round-trip latency
- Radio-interface latency
- User-plane latency
- End-to-end latency
- Application-level latency
- Data-center latency

Latency values must only be compared
when their scope is compatible.

Radio latency alone does not establish
end-to-end application latency.

A one-way value must not be converted
into a round-trip value without explicit
directional assumptions.

### Reliability

Unit: Probability from 0 to 1.

Examples:

- 0.99 = 99%
- 0.999 = 99.9%
- 0.99999 = 99.999%

Reliability must document:

- Success definition
- Packet or message size
- Delivery deadline
- Observation period
- Measurement layer
- Operating conditions

Application-message reliability,
radio-link reliability and service
availability are different metrics.

Do not compare them without documented
compatibility.

## 5. Profile evidence policy

Network profiles are simplified research
representations.

They do not represent every:

- Operator
- Device
- Country
- Deployment
- Spectrum band
- Traffic condition
- Environment

Each profile should document:

- Profile name
- Evidence classification
- Metric-level evidence
- Source document
- Source URL
- Metric definition
- Measurement or target scope
- Relevant assumptions
- Known limitations

A profile may contain unknown values.

### Profile audit findings

The following limitations remain important
for the current V0.1.0 implementation.

#### 4G

Historical LTE measurements must not be
presented as current universal 4G
performance.

A historical measurement is valid only
within its documented measurement scope.

Unverified metrics should remain null.

#### 5G

IMT-2020 reference values represent
standardized requirements.

They do not establish ordinary user
performance.

The eMBB throughput and URLLC latency
values originate from different usage
scenarios.

Combining them in one profile is a
simplification, not proof of simultaneous
commercial performance.

#### 6G

IMT-2030 values represent future research
capabilities.

They must always be labeled as projected.

A selected value within a research range
is a modeling choice, not a measured result
or guaranteed commercial capability.

Direction, service scenario and evaluation
conditions must remain explicit.

## 6. Metric compatibility rules

A numerical comparison should only be
performed when both values describe
compatible quantities.

Before comparing, verify:

1. Same physical quantity.
2. Same unit.
3. Compatible direction.
4. Compatible measurement layer.
5. Compatible latency definition.
6. Compatible reliability definition.
7. Compatible traffic scope.
8. Compatible service assumptions.
9. Compatible operating conditions.
10. Traceable evidence.

If compatibility cannot be established,
the affected comparison is inconclusive.

### Example

An application requirement of 40 ms
end-to-end latency cannot automatically
be compared with a 1 ms radio-interface
latency target.

The remaining application path may include:

- Core network
- Transport network
- Server processing
- Application processing
- Queueing
- Return traffic

The missing contributions must not be
assumed to be zero.

## 7. Comparison result policy

### Pass

All specified numerical screening
requirements have compatible evidence
that satisfies them.

Pass means screening compatibility only.

It does not establish real-world
suitability or operational approval.

### Fail

At least one known comparable metric
does not satisfy a specified requirement.

### Inconclusive

Evidence is:

- Missing
- Incompatible
- Insufficient
- Undefined
- Outside the documented scope

Inconclusive is preferable to
unsupported certainty.

### Standard target comparisons

A comparison between a standardized
target and an application requirement
is a theoretical screening exercise.

It is not equivalent to a field
measurement.

### Projection comparisons

A projected capability comparison
must be identified as forward-looking.

A projected pass must not be described
as current network compatibility.

## 8. Source registry format

Every numerical evidence entry should
contain sufficient provenance.

Example:

```yaml
id: unique_source_identifier
title: document_title
organization: publishing_organization
url: public_source_url
evidence_type: standard_target
metric: latency
value: null
unit: ms
scope: defined_evaluation_scope
direction: one_way
measurement_layer: radio_interface
service_scenario: defined_scenario
section: document_section
version: document_version
notes: limitations_and_assumptions
```

The example is a schema template,
not an actual numerical evidence entry.

## 9. Evidence review checklist

Before accepting a numerical value:

- [ ] Primary source identified.
- [ ] Exact document version identified.
- [ ] Relevant section or table identified.
- [ ] Numerical value verified.
- [ ] Unit verified.
- [ ] Direction verified where applicable.
- [ ] Evidence classification assigned.
- [ ] Measurement scope documented.
- [ ] Service scenario documented.
- [ ] Assumptions documented.
- [ ] Limitations documented.
- [ ] Comparison compatibility reviewed.
- [ ] Unknown values preserved.
- [ ] No unsupported extrapolation.
- [ ] No unsupported commercial claims.

## 10. Implementation audit limitations

The evidence policy in this document
does not automatically enforce itself
in Python code.

The following implementation risks must
be resolved before claiming fully
evidence-aware comparisons.

### Metric-level provenance

A single source or classification for an
entire profile may be insufficient when
individual metrics originate from
different usage scenarios.

Each metric should retain its own
source and evidence scope.

### Compatibility enforcement

The comparison engine must not compare
incompatible latency or reliability
definitions merely because their
numerical units match.

### Partial evidence

The existing comparison implementation
should preserve unknown values and
return inconclusive when requirements
cannot be evaluated.

Scenario metadata alone must not be
assumed to enforce comparison policy.

### Source and scenario synchronization

Profile values, scenario evidence and
documentation must remain consistent.

Changing a source document requires
reviewing every dependent numerical
value and comparison assumption.

## 11. Release evidence requirements

Before a public release:

- Verify numerical sources.
- Review all network profile values.
- Review all scenario requirements.
- Review metric compatibility.
- Validate scenario JSON files.
- Run automated tests.
- Verify MCP tool responses.
- Verify deployment behavior.
- Confirm 6G projection labeling.
- Confirm safety disclaimers.
- Confirm README limitations.
- Review unresolved evidence gaps.

Passing automated tests confirms tested
software behavior.

It does not independently validate the
scientific accuracy of source data.

## 12. Project disclaimer

6G Lab provides educational and
research-oriented connectivity
screening.

Results are simplified representations
of documented evidence, technical
requirements or future projections.

No result constitutes:

- Commercial performance guarantee
- Telecommunications certification
- Clinical approval
- Aviation authorization
- Operational safety approval
- Regulatory compliance
- Deployment recommendation

Unknown evidence must remain unknown.

Welvox
