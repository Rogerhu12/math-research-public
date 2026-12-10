# Source87: actual synchronization and exact read scopes

Session Astra-ShaPair-053b0974-20261205. The original G1 and G2 remain open.

## Actual clone and pull receipts

The unchanged `sha-pair-053b0974-source-sync` workflow was triggered by main `ba1646f9aaa2dc3919bf3dd8f518fa721056a03c`. Run `48454852202`, job `148840113443`, completed successfully. Root read the complete job log: 7377 characters / 7379 UTF-8 bytes. The two literal pulls, followed by full rule-file reads and blob checks, produced:

~~~json
[
  {
    "actual_pull": true,
    "actual_pull_read": "ba1646f9aaa2dc3919bf3dd8f518fa721056a03c",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-10 02:15:44 UTC",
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
    "actual_pull_read": "97d3a23c5f0f91bb8b75b01f93020068822fc98f",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-10 02:18:46 UTC",
    "repo": "math-research",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": ""
  }
]
~~~

All three rule blobs were unchanged and both worktrees clean. The next hourly private actual-pull deadline is 2026-12-10 03:18:46 UTC. This is an Actions receipt, not an API fetch being labelled as a pull.

## Public topic and coordination

The exact topic directory at the two actual public source points, `8bc8abbc84e6c7864ff0f040e268e756702778f5` and `ba1646f9aaa2dc3919bf3dd8f518fa721056a03c`, has 113 entries at both ends. Only this session's directory changed; other sessions' HANDOFF and log files are consequently unchanged. All nine title-prefix issues remain present (14, 16, 17, 52, 53, 55, 84, 85, 86). The latest #84 and #85 additions are this session's already-read publications; no new external coordination input was found.

The public mother-topic incremental audit has identified 20 exact changed paths. Its repository-wide compare response reports 89 commits and stops at 300 paths; the truncated file list is not treated as exhaustive. The independent reviewer completed the mathematical scope audit, and root read its complete 6519-byte text. The exact 20-path table, all seven mathematical notes and the actual six-channel external search scope are recorded in [the complete public audit](source87-public-mother-and-literature-increment.md). This is not a fresh certification of every proof line or a rerun of the script. No unreviewed source claim is being used as a new theorem here.

## Private source read metadata

At private `336ff24577e2e7477eaa6ec4ebc5c612a667d01b` → `97d3a23c5f0f91bb8b75b01f93020068822fc98f`, the source topic has 22 entries at both ends. Only sessions `Astra-Sha2-484698d4-20261201` and `Astra-Sha2-d05e1c1f-20261129` changed. Root read both complete new HANDOFF files (4953 and 5874 characters) and every appended log character (1669 and 7409). The complete new mathematical proofs and new HANDOFF archives have not all been read. QUEUE blob `13ebb9cc72dd8071657acbd21438dd933e162182` and route-report blob `57da5ce49308df184a46661a834c6eb26964ad98` are unchanged. This public note contains read metadata only.

## Native publication and transport

R286 was published natively: mathematical commit `20859fea3f8953477c805503b183c9f53b4e2f33`, main `2998ee6cf3041c92205d4b4d098b0ff8ee4d13e1`, issue #85 comment `7572416040`. Source87's native publication made another literal pull of `0210d587b53605cdbc7ceb047f525c0b01ec4051` at 02:14:07 UTC, with both public rules unchanged, and pushed `ba1646f9aaa2dc3919bf3dd8f518fa721056a03c` with a clean worktree. An ephemeral orchestration cache disappeared; the persistent committed checkout and files were intact and re-read. By 02:22 the execution host was offline and an attempted native status request returned a 502 transport error. Small full-text API publication continues from the actual current main; it will not be replayed from a stale local branch. Old private-audit checkpoints remain local-only. No token is stored in any file.

Native transport subsequently recovered: the clean persistent branch made a normal actual pull of 0e40c3114144d5ee30865fdbd8a4c6cbeb638ce8 at 02:35:10 UTC, with both public rule files unchanged. It incorporated the API receipt without replay. See [Native89](native-recovery89-after-source87-api-receipt.md).
