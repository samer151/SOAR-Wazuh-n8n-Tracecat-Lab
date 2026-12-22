# SOAR Project — Progress Report
Date: 2026-12-20

## Completed
- Wazuh manager and WSL agent operational.
- n8n operational.
- WF01: Wazuh alert ingestion.
- WF02: Automated incident enrichment.
- WF03: Human approval and response audit.
- WF02 to WF03 handoff tested.
- WF04: Tracecat AI triage specification prepared.
- WF04 JSON contracts and test files validated.
- WF04 output validator tested with a controlled sample.

## Pending
- Tracecat deployment and real AI workflow execution.
- TheHive integration.
- Successful VirusTotal hash lookup test.
- Formal validation of three isolated lab scenarios.
- Additional MITRE ATT&CK mappings.
- BPMN pattern documentation.
- Final GitHub repository and project report.

## Important Limitations
- WF04 has not yet run in Tracecat.
- WF04 AI output has only been simulated.
- No real endpoint containment is performed.
- OTX lookup success does not prove an indicator is malicious.
- VirusTotal successful report retrieval remains unverified.

## Security
- Keep API keys out of Git.
- Rotate any previously exposed API keys before publication.
- Keep analyst approval mandatory.
