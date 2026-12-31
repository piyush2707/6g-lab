<div align="center">

# 📡 6G Lab

### Ask your AI assistant if your app idea needs 6G.

An open-source MCP server that checks app requirements against 4G, 5G and projected 6G, and says so when the evidence isn't there.

![6G Lab comparing one app's needs across 4G, 5G and 6G](docs/6g-lab-hero.svg)

[![Tests](https://github.com/piyush2707/6g-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/piyush2707/6g-lab/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-streamable%20HTTP-6E56CF)
![Version](https://img.shields.io/badge/version-0.1.0-orange)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

[Try it](#-quick-start) · [What you get](#-what-you-get-back) · [The numbers](#-the-numbers-behind-it) · [Roadmap](#-roadmap)

</div>

---

## 💡 Why this exists

Most "4G vs 5G vs 6G" charts compare one big speed number. Real apps care about more than speed: upload, delay and reliability can each break an idea on their own.

6G Lab checks those one by one. You describe what your app needs, and your assistant gets a clear answer for each network.

> **6G is not live.** Every 6G value here is a research objective, not a measurement.

## 💬 Try asking

> *"My app needs 200 Mbps down, 10 Mbps up, 5 ms radio delay and 99.9% reliability. Check it with 6G Lab."*

## 🎯 What you get back

For the question above:

| Network | Result | Why |
|:---:|:---:|---|
| 4G | ❔ `inconclusive` | No verified values yet |
| 5G | ❌ `fail` | The 100 Mbps downlink target is below 200 |
| 6G | ❔ `inconclusive` | No uplink value has been selected |

| Result | Meaning |
|---|---|
| ✅ `pass` | All four requirements are given and met |
| ❌ `fail` | At least one known requirement is not met |
| ❔ `inconclusive` | Something is missing, and nothing has failed |

Missing data is never filled with a guess.

## ⚙️ How it works

```mermaid
flowchart LR
    A[You] --> B[AI assistant]
    B -->|MCP| C[compare_networks]
    C --> D[Comparison engine]
    E[(4G / 5G / 6G profiles)] --> D
    F[Scenarios or your requirements] --> D
    D --> G[pass / fail / inconclusive]
    G --> B
```

No AI API key is needed. The engine is plain Python.

## 🚀 Quick start

```bash
git clone https://github.com/piyush2707/6g-lab.git
cd 6g-lab
pip install -r requirements.txt
python server.py
```

Your MCP endpoint is `http://localhost:8000/mcp`. Set `PORT` to change the port.

<details>
<summary><b>☁️ Deploy on Render (works from a phone)</b></summary>

<br>

1. In Render, create a new **Blueprint**.
2. Connect GitHub and pick `6g-lab`.
3. Confirm and wait for the build.
4. Add `/mcp` to your service URL.
5. Add that URL to your MCP client as a remote server.

> ⚠️ There is no authentication or rate limiting yet. Treat a public deployment as a demo and don't send it private data.

</details>

## 🧰 The tool

`compare_networks` takes **either** a `scenario` **or** `requirements`.

| Field | Meaning |
|---|---|
| `min_downlink_mbps` | Lowest download speed your app can accept |
| `min_uplink_mbps` | Lowest upload speed |
| `max_latency_ms` | Highest one-way radio delay |
| `min_reliability` | Delivery probability, from 0 to 1 |

### Preset scenarios

| Scenario | What is known today |
|---|---|
| 🏥 `remote_surgery` | No universal numbers, so all values are open |
| 🎮 `cloud_gaming` | 25 Mbps downlink (GeForce NOW, 1080p60) |
| 🚁 `drone_fleet` | Application-level evidence only, not radio-level |

All three currently return `inconclusive`. That is the honest answer with the evidence collected so far.

## 📊 The numbers behind it

| Metric | 4G | 5G target | 6G objective |
|---|:---:|:---:|:---:|
| Downlink | unknown | 100 Mbps | 300 Mbps |
| Uplink | unknown | 50 Mbps | unknown |
| One-way radio delay | unknown | 1 ms | 1 ms |
| Reliability | unknown | 99.999% | 99.999% |

- **5G:** [ITU-R M.2410](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-M.2410-2017-PDF-E.pdf) technical targets, taken from different test conditions.
- **6G:** selected examples from [ITU-R M.2160](https://www.itu.int/dms_pubrec/itu-r/rec/m/R-REC-M.2160-0-202311-I!!PDF-E.pdf).
- These are not the speeds you will see on your phone.

Full policy: [`docs/sources.md`](docs/sources.md)

## 🗂️ Project layout

```text
6g-lab/
├── server.py        MCP server
├── engine/          models, profiles, latency, comparison
├── tools/           compare_networks
├── scenarios/       preset use cases (JSON)
├── tests/           unit tests
└── docs/            sources and evidence rules
```

```bash
python -m unittest discover -s tests
```

## 🗺️ Roadmap

| Version | Focus | Status |
|---|---|---|
| 0.1 | `compare_networks` | ✅ Current |
| 0.2 | `simulate_app` | Planned |
| 0.3 | `find_bottleneck` | Planned |
| 0.4 | `design_for_6g` | Planned |
| 0.5 | Web view and `run_challenge` | Planned |

## ⚠️ Limits

This is a screening tool for research and learning. It does not measure your network, and a `pass` does not certify anything, especially not medical or flight systems.

## 🤝 Contributing

The most useful help right now is **verified sources**, starting with 4G values and 6G uplink. Please link the source, say what exactly it measures, and leave a value unknown if you're not sure.

---

<div align="center">

**MIT License · Built by Piyush · Welvox**

*If it's unknown, we say unknown.*

</div>
