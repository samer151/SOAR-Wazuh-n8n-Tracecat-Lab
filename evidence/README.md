# SOAR Project — Evidence Inventory

This directory contains screenshots and exported n8n workflow definitions.

## Screenshots

- `screenshots/Wazuh-agent-connected.png`
- `screenshots/WF01-workflow-overview.png`
- `screenshots/WF01-successful-execution.png`
- `screenshots/WF02-workflow-overview.png`
- `screenshots/WF02-OTX-execution.png`
- `screenshots/WF02-VirusTotal-Execution-907.png`
- `screenshots/WF03-workflow-overview.png`
- `screenshots/WF03-APPROVE-execution.png`
- `screenshots/WF03-REJECT-execution.png`

## n8n Workflow Exports

- `workflow-exports/WF01-Wazuh-Alert-Ingestion.json`
- `workflow-exports/WF02-Incident-Enrichment.json`
- `workflow-exports/WF03-Incident-Response-Approval.json`

These are the refreshed exports containing the incident-register
nodes and the WF02-to-Tracecat-to-WF03 integration.

## Execution Evidence Recorded During Lab Validation

### Wazuh / WF01

- Scenario 2: rule 100201, alert ID 1798149066.238988.
- Scenario 3: rule 100202, alert IDs include 1798149437.251734
  and 1798150451.258005.
- WF01 executions #1042–#1048 succeeded.
- The incident register received records for the tested alerts.

### WF02 / Threat Intelligence

- OTX lookup tested.
- VirusTotal successful report lookup: execution #907.

### WF03 / Human Approval

- APPROVE and REJECT paths tested.
- Earlier approval workflow executions include #972 and #990.
- Final incident-row update operation succeeded in execution #1040.

### Tracecat WF04

Tracked design and validation files are in `../tracecat-workflow/`:
- workflow contract;
- integration specification;
- AI prompt;
- test input and output;
- output validation script.

A native Tracecat workflow export and dedicated Tracecat execution
screenshot are not currently listed in this evidence inventory.
Add them if required by the course deliverables.

## Evidence Limitations

- Scenario 2 and Scenario 3 used synthetic log markers.
- Their evidence demonstrates detection, forwarding and WF01
  incident registration, not actual execution of the mapped behavior.
- The cross-workflow WF02 → WF04 → WF03 approval and update tests
  were performed separately.
- Scenario 1's complete end-to-end execution evidence still needs
  reconciliation.
- The n8n incident register is implemented; instructor acceptance
  as an equivalent to TheHive should be confirmed.

## Security

Never commit API keys, tokens, passwords, private keys, `.env` files
or active analyst approval URLs.
