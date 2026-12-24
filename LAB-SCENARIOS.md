# SOAR Lab — Security Scenarios

Updated: 2026-12-25

## Scenario 1 — Account Creation and Privilege Modification

**Objective:** Detect account creation followed by privilege-related
modification on the same host.

**Components:** Wazuh Agent, Wazuh Manager, custom rule 100100, n8n WF01.

**Detection rule:** 100100 — correlation over a 300-second window.

**MITRE ATT&CK:**
- T1136.001 — Create Account: Local Account; tactic Persistence.
- T1098 — Account Manipulation; tactics Persistence and
  Privilege Escalation.

References:
- https://attack.mitre.org/techniques/T1136/001/
- https://attack.mitre.org/techniques/T1098/

**Expected workflow:** Wazuh collects account-related telemetry,
evaluates the correlation rule, forwards a matching alert to WF01,
and registers the resulting incident.

**Validation status:** The custom rule is configured and its syntax
was validated. A complete scenario-specific Wazuh-to-n8n execution
trace is not present in the currently retained evidence inventory.
Do not claim full end-to-end validation until that evidence is located.

## Scenario 2 — Unix Shell Detection

**Objective:** Validate detection and forwarding of a Unix Shell-related
security event.

**Components:** Wazuh Agent, Wazuh Manager, rule 100201, n8n WF01,
SOAR_Incident_Register.

**MITRE ATT&CK:**
- T1059.004 — Command and Scripting Interpreter: Unix Shell.
- Tactic: Execution.
- https://attack.mitre.org/techniques/T1059/004/

**Validation performed:**
1. A controlled synthetic marker was written to the monitored lab log.
2. Wazuh Agent collected the event.
3. Wazuh Manager generated an alert matching rule 100201.
4. The custom-n8n integration forwarded the alert (HTTP 200).
5. WF01 processed the alert and registered the incident.

Evidence:
- Alert ID: 1798149066.238988.
- Rule: 100201.
- Integration HTTP response: 200.

**Status:** Synthetic telemetry detection and forwarding verified.
This test did not execute an actual Unix shell behavior.

## Scenario 3 — System Information Discovery Detection

**Objective:** Validate detection and forwarding of a
System Information Discovery-related security event.

**Components:** Wazuh Agent, Wazuh Manager, rule 100202, n8n WF01,
SOAR_Incident_Register.

**MITRE ATT&CK:**
- T1082 — System Information Discovery.
- Tactic: Discovery.
- https://attack.mitre.org/techniques/T1082/

**Validation performed:**
1. A controlled synthetic marker was written to the monitored lab log.
2. Wazuh Agent collected the event.
3. Wazuh Manager generated an alert matching rule 100202.
4. The custom-n8n integration forwarded the alert.
5. WF01 executed successfully and inserted incidents into the register.

Evidence:
- Alert IDs include 1798149437.251734 and 1798150451.258005.
- WF01 executions #1042–#1048 succeeded.
- Integration HTTP 200 was confirmed for earlier scenario runs.

**Status:** Synthetic telemetry detection and forwarding verified.
This test did not execute actual system-discovery behavior.

## Shared Enrichment, AI Analysis and Response Validation

### Threat Intelligence

- WF02 integrates AlienVault OTX and VirusTotal.
- OTX lookup tested.
- Successful VirusTotal report retrieval verified in execution #907.
- Enrichment is contextual evidence, not proof that an indicator
  is malicious.

### Tracecat AI Analysis

- WF04 uses Tracecat with local Ollama and Qwen 2.5 1.5B.
- Input validation and structured AI output validation passed.
- Human review is required.
- Automatic response is disabled.

### Human Approval and Incident Tracking

The integrated WF02 → Tracecat WF04 → WF02 → WF03 handoff was tested.
WF03 APPROVE and REJECT paths were tested. The response audit and
final Update row(s) operation update SOAR_Incident_Register.

The response remains simulated; no actual endpoint containment
is performed.

These cross-workflow tests establish the orchestration and approval
capabilities. They should not be represented as proof that every
synthetic detection scenario individually traversed the entire
detection-to-response chain.

## Remaining Validation

- Reconcile or obtain complete Scenario 1 execution evidence.
- Organize the existing alert IDs, n8n execution records and screenshots.
- Record the distinction between synthetic telemetry and actual
  endpoint behavior in the final report.
