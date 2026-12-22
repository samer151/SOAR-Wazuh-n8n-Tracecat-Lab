# Integrated SOAR Lab

## Overview

A defensive Security Operations and Incident Response lab integrating Wazuh, n8n, threat-intelligence enrichment, and analyst approval.

Architecture:

Wazuh Agent → Wazuh Manager → n8n → Threat Intelligence → Analyst Approval → Audit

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
| TheHive integration | Pending |
| Tracecat deployment and real AI execution | Pending |

## Workflows

### WF01 — Wazuh Alert Ingestion
Receives, normalizes, and classifies Wazuh alerts. Prepares incident and notification data.

### WF02 — Incident Enrichment
Uses OTX for IP enrichment and VirusTotal for file-hash report retrieval. Sends the resulting incident to WF03.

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

Three synthetic defensive scenarios are documented in [LAB-SCENARIOS.md](LAB-SCENARIOS.md):
- Account and privilege activity.
- Threat-intelligence enrichment.
- Critical incident and human approval.

Synthetic tests demonstrate workflow behavior; they do not prove detection of real malicious activity.

## Tracecat AI Workflow

The `tracecat-workflow/` directory contains the workflow contract, AI prompt, integration specification, test data, and validator.

Specification and local validation are complete. Deployment and real AI execution remain pending. AI analysis is advisory and requires analyst review.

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

- Deploy Tracecat and execute the AI workflow.
- Complete TheHive integration.
- Validate all three isolated lab scenarios.
- Add further MITRE ATT&CK mappings.
- Complete the academic report and presentation.

This is a partially completed educational SOAR implementation, not a production SOC platform.

## Disclaimer

For authorized defensive security education and isolated lab use only.
