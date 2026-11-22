# Hermes Research Lab — Tool & Data Governance

**Document Version**: 2.0.0 (RLAB-SYS-001)  
**Author**: Research Director (@research-head)  
**Canonical Reference**: `C:/Users/win 10/HermesResearchLab/SYSTEM/TOOL_AND_DATA_GOVERNANCE.md`  

---

## 1. Security & Operational Boundaries

The Hermes Research Lab operates directly within the local host environment (Windows 11) using Hermes Agent. Because agents possess access to terminal, filesystem, and external network tools, rigorous security and data governance guardrails are mandatory.

---

## 2. Toolset Permission Architecture

```mermaid
flowchart TD
    subgraph Permanent Profiles [Permanent Profiles: Director / Teammates]
        T1[Read / Write Files]
        T2[Web Search / Extract]
        T3[MCP Tools: Consensus, Zotero]
        T4[Bot Messaging: message_agent]
        T5[Orchestration: delegate_task]
    end
    subgraph Ephemeral Subagents [Ephemeral Task Subagents]
        E1[Read / Write Dedicated Findings]
        E2[Web Search / Extract]
        E3[MCP Tools: Read-Only Queries]
        E4[STRIPPED: delegate_task]
        E5[STRIPPED: memory]
        E6[STRIPPED: clarify]
        E7[STRIPPED: cronjob_manage]
    end
```

### 2.1 Subagent Tool Stripping
Ephemeral workers spawned via `delegate_task` operate with automatically stripped toolsets:
- **No Recursive Spawning**: Subagents cannot call `delegate_task`. Prevents uncontrolled exponential agent sprawl.
- **No User Prompting**: Subagents cannot call `clarify`. Subagents must resolve ambiguities autonomously or record limitations in findings.
- **No Memory Mutation**: Subagents cannot call `memory`. Prevents ephemeral task drift from polluting persistent agent memories.
- **No Cron Jobs**: Subagents cannot schedule persistent background jobs.

---

## 3. Host Security & Credential Protection

1. **Zero Secret Exposure**: Never print, echo, write, or reveal API keys, OAuth tokens, bot tokens, or `.env` secrets in chat, terminal commands, or markdown deliverables.
2. **Path Containment**: All research activities must remain within `C:/Users/win 10/HermesResearchLab/` and profile cache scratch directories. Never write to system directories (`System32`, `Program Files`, root `C:/`).
3. **No Unrestricted Host Control**: Never execute scripts that modify global Windows Defender policies, registry keys, network proxy configurations, or host firewall rules.

---

## 4. SQLite Concurrency & Filesystem Governance

To prevent database corruption and address historical misconceptions regarding Windows filesystem locks:

### 4.1 Win32 Sharing vs. SQLite Byte-Range Locks
- **Win32 Kernel Sharing**: Opening a file with `CreateFileW` lacking `FILE_SHARE_READ` causes OS error `WinError 32` (Sharing Violation). SQLite opens files with full sharing enabled.
- **SQLite Concurrency**: SQLite uses `LockFileEx` to manage reader/writer locks at user-space byte ranges. Concurrency conflicts surface as `SQLITE_BUSY` (Error 5), not OS file locks.
- **WAL Mode Rule**: SQLite in Write-Ahead Logging (WAL) mode requires shared memory mapping (`-shm`). Copying a live WAL database via standard filesystem copies (`shutil.copy2`, `cp`) results in torn reads. **Mandate**: Always use the SQLite Online Backup API (`sqlite3_backup_*`) or `VACUUM INTO 'backup.db'` to generate consistent snapshots.

---

## 5. External API & Engine Governance

- **Consensus MCP**: Bounded to max 100 results per query. Implement exponential backoff on HTTP 429.
- **Zotero MCP**: Read operations strictly cached locally to avoid redundant API hits.
- **Web Extraction**: Respect `robots.txt` where applicable; avoid aggressive concurrent scraping; enforce maximum 15k character payload per page.