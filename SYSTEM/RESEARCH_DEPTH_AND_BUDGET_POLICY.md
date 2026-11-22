# Hermes Research Lab — Research Depth & Resource Budget Policy

**Document Version**: 2.0.0 (RLAB-SYS-001)  
**Author**: Research Director (@research-head)  
**Canonical Reference**: `C:/Users/win 10/HermesResearchLab/SYSTEM/RESEARCH_DEPTH_AND_BUDGET_POLICY.md`  

---

## 1. Purpose & Core Principles

Autonomous research agents risk two catastrophic operational failure modes:
1. **Superficiality**: Terminating after one search round and producing a shallow summary.
2. **Uncontrolled Sprawl**: Entering unbounded recursive delegation loops, exhausting API tokens, and running up infrastructure costs.

This Policy establishes mathematically grounded resource bounds, operational ceilings, and dynamic depth tiers to ensure every project achieves exhaustive scientific depth within strict governance limits.

---

## 2. Four-Tier Complexity & Resource Allocation Matrix

| Dimension | Tier 1: Focused | Tier 2: Standard | Tier 3: Deep / Heterogeneous | Tier 4: Enterprise Benchmark |
| :--- | :--- | :--- | :--- | :--- |
| **Typical Scope** | Single technical question, code audit, discrete claim check | Multi-faceted study across 2–3 orthogonal domains | Cross-platform systems evaluation, architecture sizing | Full comparative bake-off, multi-system empirical audit |
| **Active Workers** | 1–2 (1 researcher + 1 reviewer) | 3–4 (2–3 specialists + 1 reviewer) | 5–8 (in 3 staged waves) | 8–10 (system limit 10, strictly partitioned) |
| **Staged Waves** | 1 wave (Flat) | 1–2 waves | 3 waves (Intake $\to$ Deep Dives $\to$ Audit) | 3–4 waves |
| **Primary Sources** | 10–25 sources | 25–60 sources | 60–150 sources | 150+ sources |
| **Peer Review** | 1 standard review pass | 1 adversarial review pass | 2 review passes (Specialist + Chief Reviewer) | 2–3 multi-agent review passes |
| **Max Revision Cycles** | 1 cycle | 2 cycles | 3 cycles (Hard ceiling) | 3 cycles (Hard ceiling) |
| **Token Budget Ceiling** | 150k tokens | 400k tokens | 1.0M tokens | 2.5M tokens |
| **Max Elapsed Time** | 15 minutes | 45 minutes | 2 hours | 4 hours |

---

## 3. Dynamic Escalation & De-Escalation Triggers

- **Automatic Escalation (Tier $N \to N+1$)**:
  - Discovery of severe empirical contradictions between top-tier sources (requires dedicated specialist workstream).
  - Expansion of scope approved by the Lab Owner.
  - Failure of preliminary evidence to achieve mathematical saturation ($M_u \ge 0.10$ after initial search batches).
- **Automatic De-Escalation (Tier $N \to N-1$)**:
  - Consensus achieved early with $\ge 85\%$ citation circularity and 100% concept matrix closure.
  - Narrowing of scope due to explicit boundaries established during Stage 0 intake.

---

## 4. Hard System Anti-Loop & Governance Ceilings

To guarantee containment, the following platform parameters are strictly enforced across all Lab runs:

1. **Spawn Depth Floor**: Ephemeral subagents operate at `delegation.max_spawn_depth = 1`. Subagents cannot spawn sub-subagents.
2. **Turn Iteration Cap**: Subagents are bounded by `delegation.max_iterations = 50`. Runaway reasoning loops are terminated automatically.
3. **Bot Hop Bound**: Inter-agent messaging (`message_agent`) is capped at `gateway.bot_loop_guard.max_hops = 4`. Reciprocal acknowledgment loops are automatically silenced with `[no reply needed]` and `[SILENT]`.
4. **Three-Strike Revision Ceiling**: A project may undergo at most three formal review/revision cycles. If a draft fails Quality Gate 7 on the third attempt, the project must NOT enter a fourth revision. Instead, it must be flagged for Lab Owner mediation with a complete audit log of unresolved defects.
5. **Tool Permissions**: Ephemeral workers are strictly stripped of `memory`, `clarify`, `cronjob_manage`, and `terminal(pty=True)` tools.