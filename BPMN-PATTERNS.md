# BPMN Patterns — SOAR Project

## 1. Sequence Flow
Description:
Connects workflow activities in a defined order.

Implementation:
WF01 and WF02 use ordered processing nodes.

Evidence:
Workflow execution history and node connections.

## 2. Exclusive Gateway (XOR)
Description:
Selects one outgoing path based on a condition.

Implementation:
WF01 uses the high-severity decision.
WF02 uses indicator-availability and enrichment decisions.

Evidence:
IF-node conditions and branch execution results.

## 3. Conditional Multi-Branch Routing
Description:
Allows different processing branches to handle alternative data paths.

Implementation:
WF02 separates IP, hash, and no-indicator processing paths.

Note:
These are alternative conditional branches, not proof of simultaneous execution.

## 4. Merge Pattern (BPMN-equivalent)
Description:
Combines outputs from multiple branches into a common workflow path.

Implementation:
WF01 and WF02 use Merge nodes to consolidate results.

Evidence:
Merge node configuration and execution data.

## 5. User Task
Description:
Requires a human participant to make a decision.

Implementation:
WF03 requests analyst approval or rejection.

Evidence:
Approval form and completed APPROVE/REJECT executions.

## 6. Event-Based Wait (BPMN-equivalent)
Description:
Pauses a workflow until an external event occurs.

Implementation:
WF03 waits for the analyst to submit the approval form.

Evidence:
Wait node configuration and resumed execution.

## Summary
Documented patterns:
- Sequence Flow
- Exclusive Gateway
- Conditional Multi-Branch Routing
- Merge Pattern (BPMN-equivalent)
- User Task
- Event-Based Wait

Validation:
Existing WF01, WF02, and WF03 execution records provide implementation evidence.
Screenshots and exported workflow definitions must be collected for the final report.
