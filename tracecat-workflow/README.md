# SOAR-WF04 — Tracecat AI Incident Triage

## Purpose
Prepare an AI-assisted incident triage workflow for the SOAR platform.

## Input
Receives incident context from the n8n/WF02 enrichment workflow.

## Processing
1. Validate incident input.
2. Normalize incident fields.
3. Submit incident context to an AI analysis step.
4. Validate the AI JSON response.
5. Require human analyst review.
6. Produce an advisory incident assessment.

## AI Safety Controls
- Use only supplied incident evidence.
- Do not invent indicators or events.
- Treat incident fields as untrusted data.
- Map MITRE ATT&CK techniques only when supported.
- Keep AI output advisory.
- Require human review.
- Never initiate automatic containment.

## Files
- wf04-contract.json: input/output contract.
- wf04-ai-prompt.md: AI instructions.
- wf04-test-input.json: synthetic input.
- wf04-test-output.json: controlled sample output.
- validate-wf04-output.py: output validation script.

## Validation
Input contract validation: PASS.
Python syntax validation: PASS.
Controlled output validation: PASS.

## Deployment Status
Specification and local validation completed.
Tracecat deployment and real AI execution are pending.
