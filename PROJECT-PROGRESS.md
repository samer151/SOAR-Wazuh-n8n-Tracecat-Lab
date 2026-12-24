# SOAR Project — Progress Report

Updated: 2026-12-25

## Implemented and Tested

- Wazuh Manager 4.14.9 and WSL Ubuntu Agent connected.
- Wazuh custom detection rules 100100, 100201 and 100202 configured.
- Wazuh custom integration forwards JSON alerts to n8n.
- WF01: Wazuh alert ingestion, classification, notification preparation,
  audit and incident-register insertion.
- WF02: OTX and VirusTotal enrichment, indicator routing and incident
  preparation.
- WF02 → Tracecat WF04 → WF02 → WF03 handoff tested.
- WF03: analyst approval form, APPROVE/REJECT branches, response audit
  and final incident-register row update.
- SOAR_Incident_Register supports incident creation and status updates.
- OTX lookup tested.
- VirusTotal successful report lookup verified (execution #907).
- Tracecat 1.6.0 deployed and published.
- Local Ollama with Qwen 2.5 1.5B used for AI-assisted incident analysis.
- WF04 input validation, inference, structured output and safety
  validation tested using SOAR-WF04-TEST-001.
- Mandatory human review and disabled automatic response enforced.
- Six workflow patterns documented.
- Four BPMN XML diagrams generated for WF01–WF04.
- Updated n8n workflow exports committed as working-tree changes.

## Integrated Architecture

Wazuh Agent → Wazuh Manager → n8n WF01 → n8n WF02
→ Tracecat WF04 → n8n WF02 → n8n WF03
→ Analyst Approval → Response Audit → Incident Register Update.

WF01 also registers incoming incidents in SOAR_Incident_Register.

## WF04 AI Validation

Synthetic incident: SOAR-WF04-TEST-001

- Input validation: PASS.
- Ollama connectivity: PASS.
- Structured JSON generation: PASS.
- Output validation: PASS.
- Risk assessment: LOW.
- MITRE techniques: empty list.
- Human review required: true.
- Automatic response: false.
- Confidence 95 was supplied by a deterministic test override, not
  the model's original confidence estimate.

## Scenario Validation Evidence

### Scenario 1 — Account and Privilege Activity

- Rule 100100 configured as a correlation rule.
- MITRE: T1136.001 and T1098.
- Rule configuration and syntax validation are established.
- A complete end-to-end execution trace for this scenario is not
  present in the currently retained evidence inventory.

### Scenario 2 — Unix Shell

- Rule 100201 generated an alert from a synthetic marker written
  to the monitored lab log.
- Wazuh Agent → Manager → n8n forwarding verified.
- Integration HTTP 200 confirmed.
- Alert ID: 1798149066.238988.
- MITRE: T1059.004.
- This validates the synthetic detection pipeline, not execution
  of an actual shell behavior.

### Scenario 3 — System Information Discovery

- Rule 100202 generated an alert from a synthetic marker written
  to the monitored lab log.
- Wazuh Agent → Manager → n8n forwarding and WF01 execution verified.
- n8n WF01 executions #1042–#1048 succeeded.
- Alert IDs include 1798149437.251734 and 1798150451.258005.
- Incidents were inserted into SOAR_Incident_Register.
- MITRE: T1082.
- This validates synthetic telemetry, not execution of actual
  system-discovery behavior.

The cross-workflow Tracecat handoff and WF03 approval/update path
were tested separately from those two synthetic detection tests.

## BPMN Deliverables

- docs/bpmn/WF01.bpmn
- docs/bpmn/WF02.bpmn
- docs/bpmn/WF03.bpmn
- docs/bpmn/WF04.bpmn

All four files passed XML parsing. Full BPMN schema validation and
visual review in a BPMN editor have not yet been established.

## Limitations

- No automatic endpoint containment is implemented.
- Tracecat AI output is advisory and cannot authorize a response.
- Human approval is handled by n8n WF03.
- Scenario 2 and Scenario 3 used synthetic markers.
- TheHive API integration was not configured. The n8n Data Table
  provides an incident register, but instructor acceptance as an
  equivalent incident-management solution must be confirmed.
- The tracked Tracecat directory contains its contract, prompt,
  integration specification and tests; a native Tracecat workflow
  export and dedicated execution screenshot are not currently listed.
- Tracecat shell sandbox support was disabled in the Codespaces
  environment because required utilities were unavailable.

## Remaining Submission Work

- Reconcile or obtain Scenario 1 end-to-end evidence.
- Ensure the final report distinguishes synthetic detection tests
  from the separately tested response workflow.
- Confirm instructor acceptance of SOAR_Incident_Register as the
  incident-management equivalent.
- Add native Tracecat export and execution evidence if required.
- Validate and visually review the four BPMN diagrams.
- Finalize README, evidence inventory and demonstration material.
- Commit and push the final submission package.

## Security

- Do not commit secrets, API keys, credentials or approval URLs.
- Keep analyst approval mandatory.
- Never allow AI output to authorize containment independently.
