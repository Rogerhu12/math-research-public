# Source86 actual synchronization and exact read scopes

Session Astra-ShaPair-053b0974-20261205. This note records source-read status, not a new mathematical theorem.

The existing source workflow run 48449744304, job 148822589619 completed successfully. Root read its entire 7384-character, 7386-byte log. It performed actual sparse partial clones and literal pulls on both main branches; API reads and queued jobs are not counted as pulls.

```json
[
  {
    "actual_pull": true,
    "actual_pull_read": "8bc8abbc84e6c7864ff0f040e268e756702778f5",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-10 01:37:01 UTC",
    "repo": "math-research-public",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "rules_unchanged": true,
    "status": ""
  },
  {
    "actual_pull": true,
    "actual_pull_read": "336ff24577e2e7477eaa6ec4ebc5c612a667d01b",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-10 01:38:55 UTC",
    "repo": "math-research",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": ""
  }
]
```

All three rule blobs are unchanged and both job worktrees are clean. The next private actual-pull deadline is 2026-12-10 02:38:55 UTC. The preceding API primary limit was retried at the same canonical main-ref endpoint at 01:35:45 after the shared backoff; no endpoint or credential substitution was used.

The exact public topic directory at the two actual source heads has 113 entries at both cuts; only this session changed. Other-session HANDOFF/log blobs therefore need no repeated read in that interval. The same nine prefixed issues remain; root checked the search metadata and read all new #84/#85 comments, which in this interval are this session's own result/coordination comments. The other seven issue timestamps are unchanged. The independent overall reviewer completed the exact public mother-topic increment: 19 paths from the actual trees, independent of the capped repository-wide comparison. It read the changed mathematical text, six new mathematical notes and the stated HANDOFF/log/index/gap/archive changes. Root read the complete resulting audit, reproduced in source86-public-mother-increment.md; root does not claim to have reread all underlying manuscripts.

The private source topic has 22 entries at each cut and two changed session directories. Root read both current HANDOFF files and all appended log material. Newly referenced mathematical proofs and archived HANDOFF files have not all been read. The relevant QUEUE rows and the fixed route report are unchanged by exact comparison. Detailed new private-source material remains local; this public note contains only source-read status and the metadata above.

A fresh native public shallow sparse partial clone at /dev/shm/sha-pair-053b0974-public-shallow87 also completed a literal pull:

```json
{
  "repo": "/dev/shm/sha-pair-053b0974-public-shallow87",
  "actual_pull": true,
  "head": "4a72806e2154e9ba065c225ad426d42d39fda050",
  "observed_utc": "2026-12-10 01:41:46 UTC",
  "rules_unchanged": true,
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "status": ""
}
```

The vanished earlier temporary checkout is not treated as a preserved unpublished checkpoint. Existing workspace checkpoints remain separate; publication resumes from the fresh main tree.

## Interrupted native publication and safe continuation

The R284 six-file native result was locally committed as 2ca261426db653096db491a80f8a6093219ad241 before ordinary rebase. Three directly observed pull receipts followed, each immediately checked against both rule blobs:

```json
[
  {
    "publication": "R284",
    "attempt": 1,
    "actual_pull": true,
    "origin_main": "04755b6dc51be0fe8566d9795ca987e3178c1665",
    "observed_utc": "2026-12-10 01:45:52 UTC",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "rules_unchanged": true
  },
  {
    "publication": "R284",
    "attempt": 2,
    "actual_pull": true,
    "origin_main": "74ff26fdc30241af90322aa1ed3da85143c2e1b2",
    "observed_utc": "2026-12-10 01:46:31 UTC",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "rules_unchanged": true
  },
  {
    "publication": "R284",
    "attempt": 3,
    "actual_pull": true,
    "origin_main": "4d82f15900f8e729a8277ca9c6ebb7eb422a5677",
    "observed_utc": "2026-12-10 01:47:00 UTC",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "rules_unchanged": true
  }
]
```

Every rejected non-fast-forward push was followed by another ordinary pull/rebase; no force push occurred. The executor then reported that its recovery key had changed. The RAM checkout no longer existed. At remote main 2201a1a9875df03e44704e90457964e8ba354570 the result file was absent (404), and HANDOFF remained the exact previously published R283 content. Only after this check was the complete R284 text reissued with the latest main as its nonforce expected parent. No unpublished branch from that vanished checkout is to be pushed later. The earlier private-audit approval rejection and its local-only checkpoint are unrelated to this transport continuation and remain excluded.
