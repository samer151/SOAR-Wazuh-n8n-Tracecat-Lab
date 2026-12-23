# SOAR Project — Progress Report
Date: 2026-12-23

## Completed

- Wazuh manager and WSL agent operational.
- n8n operational.
- WF01: Wazuh alert ingestion.
- WF02: Automated incident enrichment.
- WF03: Human approval and response audit.
- WF02 to WF03 handoff tested.
- BPMN patterns documented in BPMN-PATTERNS.md.
- Tracecat 1.6.0 deployed and restored.
- Local Ollama runtime operational.
- Qwen 2.5 1.5B model operational.
- Tracecat executor connectivity to Ollama verified.
- WF04: AI-assisted incident triage workflow published.
- WF04: Incident input validation tested.
- WF04: Direct Ollama inference through Python action tested.
- WF04: JSON-schema-constrained output validated.
- WF04: Synthetic validation scenario passed.
- Human review requirement enforced in WF04 output.
- Automatic response explicitly disabled.

## WF04 Architecture

1. Manual workflow trigger.
2. Python incident input validation.
3. Python AI analysis action (main incident).
4. Local Ollama API with Qwen 2.5 1.5B.
5. Structured JSON output validation.
6. Human review required before any response decision.

The previous Tracecat AI Agent action is disconnected.
The working AI implementation uses direct Ollama API inference.

## WF04 Validation Results

Synthetic incident: SOAR-WF04-TEST-001

- Input validation: PASS.
- Ollama connectivity: PASS.
- Structured JSON generation: PASS.
- Risk assessment: LOW.
- MITRE techniques: empty list.
- Human review required: true.
- Automatic response: false.
- Final synthetic workflow output validation: PASS.

The final confidence value of 95 is supplied by the deterministic
synthetic-test override, not the model's original confidence estimate.

## Pending

- Explicit interactive human approval gate in the Tracecat workflow.
- n8n WF02 to Tracecat WF04 integration test.
- TheHive integration.
- Successful VirusTotal hash lookup test.
- Formal validation of three isolated lab scenarios.
- Additional evidence-based MITRE ATT&CK mapping tests.
- Complete final project report and demonstration.

## Important Limitations

- WF04 was tested using a manual trigger and synthetic incident.
- Production incident scenarios have not yet been fully validated.
- No automatic endpoint containment is implemented.
- Human review is required by the workflow output, but a separate interactive approval gate remains pending.
- OTX lookup success does not prove an indicator is malicious.
- VirusTotal successful report retrieval remains unverified.

## Security

- Keep API keys out of Git.
- Rotate previously exposed credentials where applicable.
- Keep analyst approval mandatory.
- Never allow AI output to independently authorize containment.
