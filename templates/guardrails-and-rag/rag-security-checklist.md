# RAG security checklist
**Book chapters:** 6 · **Status:** 🟡 Draft

## Purpose
Secure a retrieval-augmented generation (RAG) system: its knowledge sources, retrieval permissions and outputs.

## How to use it
Complete for every RAG assistant before launch and at each content-source change. Mandatory items are marked ★.

---

## Knowledge sources
- [ ] ★ Every source is listed in the AI-BOM with an owner
- [ ] ★ Write access to each source is restricted and logged
- [ ] Sources that anyone can edit (wikis, shared drives, tickets) are risk-assessed or excluded
- [ ] Secrets, credentials and highly sensitive records are excluded
- [ ] External or public content is separated from curated internal content
- [ ] Content is reviewed and expired on a schedule

## Retrieval and permissions
- [ ] ★ Retrieval enforces the requesting user's permissions (no "index everything" store)
- [ ] ★ Tested: a user cannot retrieve documents they are not entitled to see
- [ ] Permission changes in source systems are reflected promptly in the index

## Injection defenses
- [ ] Retrieved content is scanned for instructions and hidden text
- [ ] Prompts clearly separate system instructions from retrieved content
- [ ] The assistant's tools are limited to what the task needs while reading retrieved content
- [ ] Responses cannot embed arbitrary external links or images

## Output and transparency
- [ ] Output checked for PII, secrets and confidential data
- [ ] Answers show the sources they used
- [ ] Users can report wrong or suspicious answers

## Monitoring
- [ ] ★ Each response is logged with the documents retrieved
- [ ] Alerts on unusual retrieval volume or access to sensitive sources
- [ ] Indirect injection scenarios included in red-team testing

| Reviewer | Date | Result |
|---|---|---|
| | | |
