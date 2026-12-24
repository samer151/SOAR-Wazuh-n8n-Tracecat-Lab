# Integrated SOAR Lab

## Overview

A defensive Security Operations and Incident Response lab integrating Wazuh, n8n, threat-intelligence enrichment, and analyst approval.

Architecture:

Wazuh Agent → Wazuh Manager → n8n WF01 → n8n WF02 → Tracecat WF04 → n8n WF02 → n8n WF03 → Analyst Approval → Incident Register / Audit

## Components and Status

| Component | Status |
|---|---|
| Wazuh Agent and Manager | Operational |
| Wazuh Indexer | Operational |
| n8n | Operational |
| WF01 — Alert Ingestion | Tested |
| WF02 — Threat Intelligence Enrichment | Tested |
| WF03 — Incident Response and Approval | Tested |
| OTX integration | Tested |
| VirusTotal report lookup | Tested |
| Incident management | n8n SOAR_Incident_Register implemented; TheHive not configured; equivalence needs instructor acceptance |
| Tracecat WF04 AI analysis and integration | Implemented and tested |

## Workflows

### WF01 — Wazuh Alert Ingestion
Receives, normalizes, and classifies Wazuh alerts. Prepares incident and notification data.

### WF02 — Incident Enrichment
Uses OTX for IP enrichment and VirusTotal for file-hash report retrieval. The enriched incident is sent to Tracecat WF04; the returned assessment is passed onward to WF03.

Limitation: when both an IP and hash are supplied, the current routing processes the IP branch rather than both.

### WF03 — Incident Response and Approval
Requests analyst approval and records APPROVE or REJECT outcomes.

Response actions are simulated. No automatic endpoint containment is performed.

## BPMN Patterns

Six BPMN-related patterns are documented:
1. Sequence Flow
2. Exclusive Gateway
3. Conditional Multi-Branch Routing
4. Merge Pattern
5. User Task
6. Event-Based Wait

See [BPMN-PATTERNS.md](BPMN-PATTERNS.md).

## Lab Scenarios

Three security scenarios and their current validation status are documented in [LAB-SCENARIOS.md](LAB-SCENARIOS.md). Scenario 2 and 3 use synthetic telemetry markers.
- Account and privilege activity.
- Threat-intelligence enrichment.
- System Information Discovery detection (synthetic marker; rule 100202).

Synthetic tests demonstrate workflow behavior; they do not prove detection of real malicious activity.

## Tracecat AI Workflow

The `tracecat-workflow/` directory contains the workflow contract, AI prompt, integration specification, test data, and validator.

Tracecat is deployed and WF04 is published and tested with local Ollama/Qwen. Its automated handoff through WF02 and WF03 has been tested. AI analysis is advisory and requires analyst review.

## Evidence

See [evidence/README.md](evidence/README.md) for workflow exports, screenshots, and execution evidence.

## Setup

1. Install Docker Engine and Docker Compose.
2. Review `compose.example.yaml`.
3. Copy `.env.example` to `.env`.
4. Replace all example credentials with unique local credentials.
5. Configure OTX and VirusTotal credentials in n8n.
6. Review resource requirements before deploying services.
7. Import the n8n workflow exports.

The example Compose file is a sanitized template, not a replacement for the local operational configuration.

## Security

- Never commit `.env`, API keys, passwords, password hashes, private keys, certificates, or approval URLs.
- Keep operational configuration separate from public templates.
- Rotate credentials that may have been exposed.
- Treat threat-intelligence results as enrichment signals, not definitive verdicts.
- Require analyst approval before real response actions.

## Remaining Work

- Add the native Tracecat workflow export and dedicated execution evidence if required.
- Confirm instructor acceptance of SOAR_Incident_Register as the incident-management equivalent.
- Reconcile the complete Scenario 1 execution evidence and document scenario-specific validation boundaries.
- Add further MITRE ATT&CK mappings.
- Complete the academic report and presentation.

This is a partially completed educational SOAR implementation, not a production SOC platform.

## Disclaimer

For authorized defensive security education and isolated lab use only.
