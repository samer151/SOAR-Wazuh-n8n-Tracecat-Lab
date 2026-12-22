# SOAR Lab — Security Scenarios

Date: 2026-12-22

## Scenario 1 — Account and Privilege Activity

Objective:
Validate detection and classification of account-related security events.

Components:
- Wazuh Agent
- Wazuh Manager
- Local rule 100100
- n8n WF01

MITRE ATT&CK:
- T1136.001 — Local Account
- T1098 — Account Manipulation

Expected flow:
1. Wazuh collects authorized lab telemetry.
2. Wazuh evaluates the configured detection rule.
3. A matching alert is forwarded to WF01.
4. WF01 normalizes and classifies the alert.
5. The incident is recorded for review.

Validation status:
Existing synthetic alert integration tested.
Full scenario evidence checklist pending.

## Scenario 2 — Threat Intelligence Enrichment

Objective:
Enrich an incident using external threat-intelligence services.

Components:
- n8n WF02
- AlienVault OTX
- VirusTotal API

Expected flow:
1. WF02 receives an incident.
2. The workflow extracts available indicators.
3. It queries the corresponding enrichment provider.
4. It normalizes the returned information.
5. It records enrichment status and uncertainty.

Validation status:
OTX lookup tested with 8.8.8.8.
VirusTotal synthetic hash returned 404.
Successful VirusTotal report retrieval pending.

Important:
A successful lookup does not prove that an indicator is malicious.

## Scenario 3 — Critical Incident and Human Approval

Objective:
Validate analyst review before any response decision.

Components:
- Wazuh
- n8n WF01
- n8n WF02
- n8n WF03

Expected flow:
1. A critical synthetic alert enters WF01.
2. The incident is classified and enriched by WF02.
3. WF02 sends the incident to WF03.
4. WF03 requests analyst approval.
5. The analyst selects APPROVE or REJECT.
6. The workflow records the decision.

Validation status:
WF02-to-WF03 handoff tested.
APPROVE and REJECT paths tested.
Response remains simulated; no real endpoint containment.

## Outstanding Work

- Collect and organize evidence for all three scenarios.
- Complete successful VirusTotal report testing.
- Add additional MITRE ATT&CK mappings where evidence supports them.
- Complete BPMN pattern documentation.
- Deploy and execute Tracecat AI workflow.
- Integrate TheHive.
