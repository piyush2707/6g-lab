# 6G Lab — Sources and Evidence

6G Lab is an open-source research and educational project
for comparing application connectivity requirements against
network evidence and projected capabilities.

It is not a telecommunications certification system,
clinical validation platform, or operational safety tool.

## 1. Evidence classification

Every numerical network or application requirement must
be traceable to a publicly identifiable source.

### Measured

Values obtained through documented measurements,
experiments, field trials, or published datasets.

Measured values must not automatically be interpreted
as universal performance.

### Standardized target

Performance objectives or requirements published by
recognized standards organizations.

A standardized target is not a guarantee that every
commercial network achieves it.

### Application requirement

A connectivity requirement documented by an application
provider, equipment manufacturer, researcher, or
standards organization.

Requirements may depend on configuration, resolution,
workload, environment, and measurement methodology.

### Projection

A future capability, research objective, proposed target,
or forward-looking performance assumption.

All 6G profiles in this project must be labeled as
projections unless the project explicitly documents
a different evidence category.

Projections are not guaranteed commercial performance.

### Unknown

A metric for which sufficient compatible evidence
has not been established.

Unknown values must remain null rather than being
replaced with invented numbers.

## 2. Core telecommunications sources

### ITU — IMT-2020

International Telecommunication Union framework
for the development of IMT for 2020 and beyond.

Organization: ITU

Document: Recommendation ITU-R M.2083-0

URL:

https://www.itu.int/rec/R-REC-M.2083-0-201509-I/en

Potential relevance:

- IMT-2020 framework
- 5G development objectives
- Usage scenarios
- Performance capabilities

Classification: Framework and standardized objectives.

### ITU — IMT-2030

International Mobile Telecommunications framework
for 2030 and beyond.

Organization: ITU

Document: Recommendation ITU-R M.2160-0

URL:

https://www.itu.int/rec/R-REC-M.2160-0-202311-I/en

Potential relevance:

- Future IMT capabilities
- Research directions
- Usage scenarios
- 6G development framework

Classification: Future framework and projections.

Important:

IMT-2030 is not proof of commercially available
6G network performance.

### 3GPP

3rd Generation Partnership Project.

URL:

https://www.3gpp.org/

Potential relevance:

- LTE specifications
- 5G system specifications
- Technical reports
- Application-specific connectivity studies

Classification depends on the individual document.

Every 3GPP numerical value must identify its
specific technical report or specification.

### GSMA

Global System for Mobile Communications Association.

URL:

https://www.gsma.com/

Potential relevance:

- Mobile industry reports
- Network deployment information
- Connectivity research

Classification depends on the publication.

### IEEE

Institute of Electrical and Electronics Engineers.

URL:

https://www.ieee.org/

Potential relevance:

- Peer-reviewed research
- Wireless communications
- Future network architectures
- Experimental performance

Classification depends on the individual publication.

## 3. Application evidence sources

### Cloud gaming

NVIDIA GeForce NOW system requirements.

URL:

https://www.nvidia.com/en-us/geforce-now/system-reqs/

Potential relevance:

- Internet bandwidth requirements
- Streaming resolution
- Frame-rate configurations
- Service-specific connectivity guidance

Classification: Application requirements.

These requirements apply to the documented service
and configuration, not all cloud gaming platforms.

### Remote surgery

Potential evidence sources include:

- Peer-reviewed clinical research
- Medical robotics research
- Telecommunications research
- Published experimental studies

Classification depends on the specific study.

Important:

A network profile passing a numerical screening
does not establish clinical safety, regulatory
approval, or suitability for remote surgery.

6G Lab must not be used to make clinical decisions.

### Drone fleet connectivity

Potential evidence sources include:

- 3GPP technical reports
- UAV communication research
- Published command-and-control requirements
- Aviation and regulatory documentation

Classification depends on the individual source.

Important:

Application-level command latency must not be
silently treated as radio-interface latency.

6G Lab is not a flight authorization or safety system.

## 4. Metric definitions

### Downlink throughput

Unit: Mbps

Direction: Network to device.

Differentiate between:

- Peak data rate
- User-experienced data rate
- Application throughput
- Measured throughput

These are not interchangeable.

### Uplink throughput

Unit: Mbps

Direction: Device to network.

Uplink requirements must be evaluated independently
from downlink requirements.

### Latency

Unit: milliseconds (ms)

Possible definitions include:

- One-way latency
- Round-trip latency
- Radio-interface latency
- End-to-end latency
- Application-level latency

Latency values must only be compared when their
measurement scope is compatible.

Radio latency alone does not establish
end-to-end application latency.

### Reliability

Reliability must include a defined interpretation,
measurement context, and evaluation scope.

Possible interpretations include:

- Successful packet delivery
- Availability
- Transmission success probability
- Application-level success probability

These must not be treated as equivalent without
documented justification.

## 5. Profile evidence policy

Network profiles are simplified research representations.

They do not represent every operator, device, region,
spectrum band, deployment, or environmental condition.

A profile should document:

- Profile name
- Evidence classification
- Source document
- Source URL
- Metric definition
- Measurement or target scope
- Relevant assumptions
- Known limitations

A profile may contain unknown values.

Unknown evidence must never be converted into a
positive compatibility result.

## 6. Comparison result policy

### Pass

The available compatible evidence satisfies all
specified numerical screening requirements.

Pass means screening compatibility only.

It does not establish real-world suitability.

### Fail

At least one known comparable metric does not
satisfy a specified requirement.

### Inconclusive

Evidence is missing, incompatible, insufficient,
or undefined for a reliable comparison.

Inconclusive is preferable to unsupported certainty.

### Important limitation

A comparison between a standardized target and
an application requirement is a theoretical
screening exercise.

It is not equivalent to a field measurement.

## 7. Source registry format

Each numerical evidence entry should contain:

```yaml
id: unique_source_identifier
title: document_title
organization: publishing_organization
url: public_source_url
evidence_type: measured
metric: latency
value: null
unit: ms
scope: clearly_defined_measurement_scope
notes: limitations_and_assumptions
