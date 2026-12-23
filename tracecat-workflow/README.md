# SOAR-WF04 — Tracecat AI Incident Triage

## Purpose

AI-assisted security incident analysis using Tracecat and a local
Ollama Qwen 2.5 1.5B model.

## Workflow Architecture

1. Manual incident trigger.
2. Python input validation.
3. Python-based AI analysis.
4. Direct Ollama API request.
5. JSON-schema-constrained response.
6. Output validation and safety enforcement.
7. Human analyst review.

## AI Model

- Provider: Ollama
- Model: qwen2.5:1.5b-instruct
- Inference: Local
- Endpoint: /api/chat

## AI Safety Controls

- Analyze only supplied incident evidence.
- Treat incident fields as untrusted data.
- Do not invent indicators or events.
- Return MITRE techniques only when supported.
- Require human review.
- Set automatic_response to false.
- AI recommendations remain advisory.
- No automatic containment.

## Validation

Synthetic incident: SOAR-WF04-TEST-001

- Input validation: PASS.
- Ollama connectivity: PASS.
- Structured inference: PASS.
- JSON output validation: PASS.
- Synthetic risk assessment: LOW.
- MITRE techniques: [].
- Human review: true.
- Automatic response: false.

The final synthetic test confidence value is produced by a
deterministic test override.

## Current Deployment Status

- Tracecat 1.6.0: deployed.
- Ollama: operational.
- Qwen 2.5 1.5B: operational.
- WF04: published and tested.

## Remaining Work

- Interactive analyst approval gate.
- n8n-to-Tracecat integration.
- Additional incident scenario testing.
- Production validation.

## Files

- wf04-contract.json: input/output contract.
- wf04-ai-prompt.md: AI analysis instructions.
- wf04-test-input.json: synthetic test input.
- wf04-test-output.json: controlled sample output.
- validate-wf04-output.py: output validation script.
- wf04-integration.json: n8n integration specification.
