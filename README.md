# OpenLine Core (OLP)

**The original OpenLine research reference: make structured reasoning frames inspectable by software.**

The 2025 prototype defines a JSON schema, graph digests, telemetry and a
local server demonstration. It is the starting point for the later
OpenLine receipt and authorization ecosystem, not the current receiver
authorization implementation. See the demo instructions below and the [research foundation](#research-foundation).

For current receiver-owned authorization, use [OpenLine Wallet](https://github.com/terryncew/openline-wallet)
and [Receipt Gate](https://github.com/terryncew/openline-receipt-gate);
the receiver decides what the agent may do, not its vendor. For the current
portable receipt contract, see [OLP Wire Canon](https://github.com/terryncew/olp-wire-canon).

---

## Quickstart (≈60–90s)

Historical demo instructions retained for reference. This checkout contains
both a frame/digest bus and a separate FastAPI logging shim; their response
formats differ. The example is not a present-day authorization or security test.

```bash
# clone
git clone https://github.com/terryncew/openline-core.git
cd openline-core

# install & run the server
pip install uv
uv sync --extra server
uv run olp-server --port 8088
# server listens on http://127.0.0.1:8088

# in another terminal: send a demo frame
cd openline-core
uv run examples/quickstart.py
# expected: {"ok": true, "digest": {...}, "telem": {...}}
```

**If port 8088 is busy:** start with `--port 8090` and re-run the client.

---

## What you get

- **`digest`** — 5-number graph summary (stable, machine-readable)  
- **`telem`** — simple semantics/topology signals (for downstream guards)  
- **Schema-first** — Pydantic models; easy to validate in CI

Use OLP alone for receipts, or plug its JSON into **COLE** to visualize κ / Δhol
and guard outcomes.

---

## Troubleshooting

- `uv: command not found` → `pip install uv`  
- Client can’t connect → confirm `olp-server` is running on the same port  
- Want raw curl? See `examples/hello_curl.md` (or POST to `/frame` with JSON)

---

## Next step: the current stack

COLE is no longer public. For the current OpenLine stack, start with [openline-wallet](https://github.com/terryncew/openline-wallet).

AISP (Trust-First): Curiosity is free; settlement is gated.
See: openline-hub → /aisp/

---

## Research Foundation

This implementation is based on the **Coherence Dynamics Framework**:
- 📄 Paper: [Coherence Dynamics v1.2](https://doi.org/10.5281/zenodo.17476985)
- 📊 See `/docs/PAPER.md` for technical overview
- ✅ Falsifiable early warning system for complex systems

---

## License & citation

- License: MIT  
- Cite: White, T. (2025). *OpenLine Core (OLP) — auditable frames for AI runs*. GitHub. https://github.com/terryncew/openline-core
- Paper: White, T. (2026). *Receiver-Owned Authority for AI Agents: Portable Mandates, Receiver Enforcement, and Verifiable Receipts*. Paper I v1.0. https://doi.org/10.5281/zenodo.23219814

---


## The rest of OpenLine

Wallet is one part of a larger public stack. These are shipped in separate repositories, not bundled into this package:

- **[OpenLine Lite](https://github.com/terryncew/openline-lite)** — the front door: receiver-owned verification, model handoffs, evidence-impact analysis, and a GitHub Action.
- **[OpenLine Receipt Gate](https://github.com/terryncew/openline-receipt-gate)** — receiver-owned authorization for consequential Python and LangGraph tool calls, including the `@authorize` function guard.
- **[OpenLine Airlock](https://github.com/terryncew/openline-airlock)** — lets coding agents search for changes while keeping acceptance rules outside the agents.
- **[openline-otel](https://github.com/terryncew/openline-otel)** — Python OpenTelemetry receipt capture and Evidence Gateway.
- **[openline-otel-js](https://github.com/terryncew/openline-otel-js)** — JavaScript OpenTelemetry receipt capture with reciprocal Python/Node conformance.
- **[OpenLine Claim Graph](https://github.com/terryncew/openline-claim-graph)** — traces which accepted claims and decisions need reconsideration when upstream evidence changes.
- **[OLP Wire Canon](https://github.com/terryncew/olp-wire-canon)** — the portable byte-level receipt contract shared by producers and verifiers.

If you are new to OpenLine, start with the **[OpenLine Lite Start Here guide](https://github.com/terryncew/openline-lite/blob/main/START_HERE.md)**. You do not need to install the whole stack.


## Related terms

OpenLine uses its own vocabulary for these ideas. This section maps it to the standard authorization vocabulary so readers coming from that literature can find this work. The mappings are bridges, not claims that OpenLine implements those standards.

- **Receiver-owned authorization** — the system receiving an agent's request decides what the agent may do, not the agent's vendor. In XACML 3.0 terms, the receiver acts as the policy enforcement point (PEP) and policy decision point (PDP) in front of the protected resource; in OAuth 2.0 (RFC 6749) terms, it acts as the resource server that enforces access to its own resources. The owner who grants authority and the receiver who enforces it are distinct parties.

- **Signed action receipts** — this repository produces signed, schema-validated JSON receipts recording what was checked. A signed receipt proves who attested to what and whether the record was altered; it does not by itself prove the recorded event was true, and OpenLine receipts are not W3C Verifiable Credentials.

- **Agent accountability and non-repudiation** — signed receipts are evidence that could support an accountability process, or serve as candidate non-repudiation evidence (ISO/IEC 13888). A record alone is neither: accountability also needs a forum that can question, judge, and impose consequences, and non-repudiation needs the full evidence lifecycle (policy, maintenance, retrieval, verification). Neither is claimed here.

Full treatment: White, Terrynce, "Receiver-Owned Authority for AI Agents: Portable Mandates, Receiver Enforcement, and Verifiable Receipts", Paper I v1.0, 2026-10-07. https://doi.org/10.5281/zenodo.23219814
