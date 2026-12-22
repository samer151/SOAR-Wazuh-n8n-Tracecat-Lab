# SOAR Project — Evidence Inventory

## Workflow exports
- [x] Full n8n workflow export (8 workflows)
- [x] WF01 — Wazuh Alert Ingestion
- [x] WF02 — Automated Incident Enrichment
- [x] WF03 — Incident Response and Approval

## Screenshots
- [x] WF02 VirusTotal report lookup — Execution #907
- [x] WF01 workflow overview
- [x] WF01 successful execution
- [x] WF02 workflow overview
- [x] WF02 OTX enrichment execution
- [x] WF03 workflow overview
- [x] WF03 APPROVE execution
- [x] WF03 REJECT execution
- [x] Wazuh agent connected to manager

## Execution records
- [x] WF01 test evidence (Execution #922)
- [x] WF02 OTX test evidence
- [x] WF03 approval test evidence
- [x] WF03 rejection test evidence (Execution #918)
- [x] Wazuh-to-n8n integration evidence (HTTP 200 logged twice)

## Security
- [x] JSON syntax validation
- [x] Preliminary sensitive-field-name scan
- [x] Manual review of URLs, headers, and node parameters (pattern-based review; final secret scan required before publication)
- [x] Confirm OTX API key rotation before public release

## Pending integrations
- Tracecat AI workflow execution
- TheHive incident management
- [x] Successful VirusTotal report lookup (Execution #907)

### Approval URL security
- WF03 export contains the dynamic expression `$execution.resumeFormUrl`.
- No actual execution resume URL or token is included.
- Resume URLs are private and must never be committed or shared publicly.
