# BPMN Patterns — SOAR Project

The project uses six workflow patterns across the four BPMN 2.0 diagrams
in `docs/bpmn/`. The diagrams are based on the updated n8n exports and
the documented Tracecat WF04 implementation.

## 1. Sequence Flow

**Purpose:** Connects activities and events in execution order.

**Implementation:** Used throughout WF01, WF02, WF03 and WF04.

## 2. Exclusive Gateway (XOR)

**Purpose:** Selects one outgoing route based on a condition, or merges
mutually exclusive alternative paths.

**Implementation:**
- WF01: High Severity?, Critical Incident?, and the two alternative
  branch convergence points.
- WF02: indicator availability, IP/hash routing, threat-data decision,
  AI handoff decision and alternative branch convergence.
- WF03: Human Approval Required?, Approval Decision? and approval
  outcome convergence.
- WF04: input validity and output validity decisions.

## 3. Conditional Multi-Branch Routing

**Purpose:** Routes incidents through alternative processing paths
depending on available indicator data and evaluation results.

**Implementation:** WF02 uses conditional decisions to distinguish
IP enrichment, file-hash enrichment and no-indicator processing.

These are conditional alternatives, not proof of simultaneous execution.

## 4. Merge Pattern

**Purpose:** Rejoins alternative branches or combines incident context
with enrichment and AI assessment results.

**Implementation:**
- WF01: Merge Classified Alerts and Merge Notification Results.
- WF02: Merge Enrichment Results and Merge Incident Outcomes.
- WF02 context combination: Restore Incident Context,
  Restore VT Incident Context and Merge Incident + AI Assessment.
- WF03: Merge Approval Outcomes.

The BPMN diagrams distinguish alternative branch convergence from
the three n8n Merge nodes explicitly configured with
`mode=combine` and `combineBy=combineByPosition`.

The n8n exports remain authoritative for data-combination behavior.

## 5. User Task

**Purpose:** Requires a human participant to make a decision.

**Implementation:** WF03 exposes an analyst approval form. The analyst
submits APPROVE or REJECT. The form interaction is represented as a
BPMN User Task.

## 6. Event-Based Wait

**Purpose:** Pauses processing until an external event occurs.

**Implementation:** WF03 uses an n8n Wait node after exposing the
approval form. Submission of the form resumes the workflow.

## Diagram Inventory

| Diagram | Workflow |
|---|---|
| `docs/bpmn/WF01.bpmn` | Wazuh Alert Ingestion |
| `docs/bpmn/WF02.bpmn` | Incident Enrichment and Tracecat Handoff |
| `docs/bpmn/WF03.bpmn` | Analyst Approval and Incident Update |
| `docs/bpmn/WF04.bpmn` | Tracecat AI Incident Triage |

All four diagrams passed XML parsing. Full BPMN schema validation
and visual editor review are separate final checks.
