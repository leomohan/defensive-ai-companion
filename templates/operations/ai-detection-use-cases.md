# AI detection use cases
**Book chapters:** 10 · **Status:** 🟡 Draft

## Purpose
A starter set of detection ideas for attacks on and misuse of AI systems, to feed into your SIEM or monitoring platform.

## How to use it
Pick the use cases that fit your AI systems and telemetry. Translate each into rules for your own platform. Tune thresholds with real traffic before alerting.

---

| ID | Use case | Telemetry needed | Signal | Suggested response |
|---|---|---|---|---|
| DET-01 | Suspected prompt injection | Prompts, retrieved content, guardrail verdicts | Guardrail flags instructions in retrieved content or user input | Triage; review response and actions taken |
| DET-02 | Jailbreak attempts | Prompts, guardrail verdicts | Repeated blocked prompts from one user or session | Rate-limit; review account |
| DET-03 | Sensitive data in responses | Responses, DLP verdicts | Secrets, PII or classified data in output | Block; investigate source |
| DET-04 | Exfiltration via links | Responses, proxy logs | Responses containing external URLs with encoded data; requests to unknown domains | Block domain; investigate |
| DET-05 | Unusual agent tool use | Agent action logs | Tool never used before by this agent, or outside normal hours | Pause agent; review |
| DET-06 | Agent privilege anomaly | Agent and identity logs | Access attempts beyond agent's normal scope; permission denied spikes | Revoke credentials; investigate |
| DET-07 | Approval anomalies | Approval logs | Approvals in rapid succession; many small actions avoiding a gate | Review approver and agent |
| DET-08 | Model extraction | API logs | High query volume; systematic probing patterns | Rate-limit; block |
| DET-09 | Denial of wallet | Usage and billing | Sudden cost or token spike per user, key or agent | Throttle; rotate keys |
| DET-10 | Compromised API key | API and identity logs | Key used from new location, volume or model | Revoke key |
| DET-11 | Shadow AI | Proxy, DNS, CASB, browser telemetry | Traffic to unapproved AI services | Notify user; offer approved tool |
| DET-12 | Knowledge-base tampering | Source system audit logs | Bulk or unusual edits to RAG sources | Review changes; quarantine content |
| DET-13 | Memory poisoning | Agent memory store | New persistent instructions in agent memory | Purge; investigate origin |
| DET-14 | Defensive AI manipulation | Security AI verdicts, raw alerts | AI closes or downgrades alerts containing instruction-like text | Re-open; human review |
