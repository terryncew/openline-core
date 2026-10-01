# OpenLine Core (OLP)

**Receiver-owned authorization: the system receiving an agent's request decides what the agent may do, not the agent's vendor.**

Tiny server for auditable “frames” of reasoning.  
Send a frame → get back a compact **digest** + **telemetry** JSON.  
Designed to pair with COLE (which turns receipts into a simple dashboard).

> Research reference for the OpenLine Protocol. For the current stack, see [openline-wallet](https://github.com/terryncew/openline-wallet).

---

## Quickstart (≈60–90s)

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

## Next step: pair with COLE

Repo: https://github.com/terryncew/COLE-Coherence-Layer-Engine-/  
COLE consumes `docs/receipt.latest.json` and renders a clean dashboard.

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

