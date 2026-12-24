# BPMN 2.0 Diagrams — SOAR Project

These diagrams describe the implemented workflows and are based on
the n8n workflow exports and the Tracecat WF04 design.

## Diagram inventory

| Diagram | Workflow | Main purpose |
|---|---|---|
| WF01.bpmn | Wazuh Alert Ingestion | Normalize, classify and register alerts |
| WF02.bpmn | Incident Enrichment | Enrich indicators and hand off to Tracecat |
| WF03.bpmn | Incident Response Approval | Analyst decision, audit and incident update |
| WF04.bpmn | Tracecat AI Incident Triage | AI-assisted analysis and output validation |

## BPMN patterns

### 1. Sequence Flow
Connects activities and events in their execution order.

Used throughout WF01, WF02, WF03 and WF04.

### 2. Exclusive Gateway (XOR)
Routes an incident down one conditional path.

Examples:
- WF01: High Severity? and Critical Incident?
- WF02: Indicator Available?, IP Available?, Hash Available?,
  Threat Indicators Found?
- WF03: Human Approval Required? and Approval Decision?

### 3. Conditional Multi-Branch Routing
Uses multiple conditional decisions to select the appropriate
incident-processing route.

WF02 distinguishes IP indicators, file-hash indicators and the
no-indicator path. These routes determine the applicable enrichment.

### 4. Merge Pattern
Consolidates branch results into a common processing path.

Alternative branches are represented with exclusive gateways:
- WF01: Merge Classified Alerts; Merge Notification Results.
- WF02: Merge Enrichment Results; Merge Incident Outcomes.
- WF03: Merge Approval Outcomes.

Inputs that combine incident context with a returned enrichment or
AI result are represented with parallel gateways:
- WF02: Restore Incident Context.
- WF02: Restore VT Incident Context.
- WF02: Merge Incident + AI Assessment.

The n8n Merge node's original configuration remains authoritative
for execution behavior. BPMN gateways describe the corresponding
control-flow semantics.

### 5. User Task
Represents a human analyst's interaction and decision.

WF03 exposes the approval form and waits for the analyst to submit
APPROVE or REJECT. The BPMN User Task represents this human activity;
it is implemented by the WF03 form and wait/resume mechanism.

### 6. Event-Based Wait
Represents a workflow waiting for an external event before continuing.

WF03 uses the n8n Wait node after exposing the approval form. The
workflow resumes when the analyst submits the form.

## Human oversight

Tracecat WF04 provides an advisory AI assessment. It does not
authorize an automatic response. WF03 is the human decision point.
The analyst's decision is audited and the incident register is updated.

## Implementation references

- n8n exports: `../../evidence/workflow-exports/`
- Tracecat workflow design: `../../tracecat-workflow/`
- Scenario documentation: `../../LAB-SCENARIOS.md`
- Pattern summary: `../../BPMN-PATTERNS.md`

The BPMN files are documentation of the implemented workflow
structure; they do not deploy or execute the workflows.
