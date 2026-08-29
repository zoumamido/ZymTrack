# Decision & Trial Log

Every meaningful decision, research trial, experiment, and the reasoning behind the final choice goes here, in chronological order, so the story reads top-to-bottom from project start to current state.

## Entry format
```
### [Phase N] Decision: <title>
Date:
Question: what needed to be decided
Options considered:
Research/topics studied:
Trial(s) run (if applicable): setup, data, results, numbers
Decision:
Reasoning:
```

---

## Log

### [Phase 0] Decision: Project scope & architecture
**Date:** 2026-08-29
**Question:** How should this rebuild differ from the original notebook project, and what should the end deliverable look like?
**Options considered:** (a) polished portfolio piece, (b) research/experimentation platform, (c) practical real-use tool, (d) quick prototype — crossed with per-frame vs tracked identity, hardcoded vs automatic team colors, and notebook vs package+CLI.
**Decision:** Research/experimentation platform; persistent tracking (ByteTrack/BoT-SORT); automatic team-color clustering; installable Python package + CLI; no data/models reused from the original.
**Reasoning:** Primary motivation is deepening AI/CV engineering skill (stated goal), so the design favors modularity, swappable components, and measurable accuracy over speed of delivery. Full table of decisions in `SESSION_STATE.md`.

---
