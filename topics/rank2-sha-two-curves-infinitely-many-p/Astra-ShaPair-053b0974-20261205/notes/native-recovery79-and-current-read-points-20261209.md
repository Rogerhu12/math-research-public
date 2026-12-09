# Native recovery 79 and current actual read points

Session: Astra-ShaPair-053b0974-20261205.

The environment update restored command execution. The advertised old working directory was absent. Root created only its own /workspace/scratch/1353d4881126 directory and recovered new shallow partial sparse checkouts. Explicit shell bash with login disabled worked. No other session's files were removed or changed.

Public clone used --depth=1 --filter=blob:none --sparse --single-branch --branch main --no-tags. Its actual git pull --rebase origin main completed at 2026-12-09 18:54:57 UTC, with read main 32bb804423e35045299e883ee77bdc72881d1cf6 and a clean worktree. Immediately compared root/topic blobs b9484a599d60e395cafa7258690df32bca330fc2 and 4efd0d91f756df1546b584bfcb5a0b57dd2a821b: unchanged.

The first unauthenticated private clone failed because credentials were required. The user-authorized credential was then used only in the transient command environment for a normal private partial sparse clone and pull, not in a file, remote URL, or commit. The actual private git pull --rebase origin main completed at 2026-12-09 18:57:28 UTC, read main f8556f72bc1515ebeb6468800373ef7c9c24665a, clean worktree. Its root blob f91824ac60d4bc6180e9920d249caacfde83f714 was checked immediately and unchanged. The exact topic row in QUEUE.md still has status 进行中（多会话，在 math-research-public）.

The complete cross-session handoff/issue read cut remains source78 until a new complete delta is read. A newer native main pointer alone is not a claim to have read all its new research files. Current source78 math and all previous registered results remain available in their commits. The pending complete frozen source blobs also survived the execution environment change.

Public worktree: /workspace/scratch/1353d4881126/math-research-public.
Private worktree: /workspace/scratch/1353d4881126/math-research.
The public sparse set materializes this session's directory and its ancestor files only. The private topic and QUEUE are sources, read only.

The original infinite-study-prime and subsequent whole-Sha goals both remain open. Native publication resumes. Any non-fast-forward rejection is followed immediately by an actual pull --rebase, immediate rule comparison, and a normal push retry. Subsequent actual pull receipts are appended below.


Actual publication pull: {"attempt": 1, "actual_pull": true, "origin_main": "3a219577f48108e3d8ea1748792bf8a12bd745c7", "local_head": "690b12d55c73874c29bebb6ed82f0a659294cb08", "observed_utc": "2026-12-09 19:09:50 UTC", "rule_blobs": {"README.md": "b9484a599d60e395cafa7258690df32bca330fc2", "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"}, "rules_unchanged": true}


Actual publication pull: {"attempt": 2, "actual_pull": true, "origin_main": "e5c39915510544966d496671eee0dc43952835d6", "local_head": "78235339b1603ff96046e5550a1116d5dabd91b2", "observed_utc": "2026-12-09 19:10:07 UTC", "rule_blobs": {"README.md": "b9484a599d60e395cafa7258690df32bca330fc2", "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"}, "rules_unchanged": true}

### R57.252 normal publication pull

```json
{
  "attempt": 1,
  "actual_pull": true,
  "origin_main": "46185a1076d9d5492ef4020ff9a834a76476ae0c",
  "local_head": "616d80b373474971a93fd2f0d8c6fd980b247710",
  "observed_utc": "2026-12-09 19:21:09 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true
}
```

### R57.253 normal publication pull

```json
{
  "attempt": 1,
  "actual_pull": true,
  "origin_main": "d8833090d1cfb9dc5980a951820a1ab41973310c",
  "observed_utc": "2026-12-09 19:39:21 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true
}
```

### R57.253 normal publication pull

```json
{
  "attempt": 2,
  "actual_pull": true,
  "origin_main": "4e505c4668872c9b47008baebfff80bf8753ffc2",
  "observed_utc": "2026-12-09 19:39:34 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true
}
```

### source-sync79-request normal publication pull

~~~json
{
  "publication": "source-sync79-request",
  "attempt": 1,
  "actual_pull": true,
  "origin_main": "b8b8f10b66ee0c1a5528920a0d0da1985845e7d0",
  "observed_utc": "2026-12-09 19:46:06 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true
}
~~~

### Source79 normal publication pull

~~~json
{
  "publication": "Source79",
  "attempt": 1,
  "actual_pull": true,
  "origin_main": "17944d0a58f0ff83f61b818e18b186712a74a66e",
  "observed_utc": "2026-12-09 20:01:13 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true
}
~~~

### Source79 normal publication pull

~~~json
{
  "publication": "Source79",
  "attempt": 2,
  "actual_pull": true,
  "origin_main": "cbc92a417aa8b91887139cbc1b28b5a152a9ae11",
  "observed_utc": "2026-12-09 20:01:24 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true
}
~~~

### R254 normal publication pull

~~~json
{
  "publication": "R254",
  "attempt": 1,
  "actual_pull": true,
  "origin_main": "0c9cc1dc1360ee7bca9912a24929ed8aa0ff5e1a",
  "observed_utc": "2026-12-09 20:04:15 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true
}
~~~

### R255 normal publication pull

~~~json
{
  "publication": "R255",
  "attempt": 1,
  "actual_pull": true,
  "origin_main": "356f30900480c083c8a55c1a2758c481bbd1265d",
  "observed_utc": "2026-12-09 20:24:44 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true
}
~~~

### R256 normal publication pull

~~~json
{
  "publication": "R256",
  "attempt": 1,
  "actual_pull": true,
  "origin_main": "ee44899e9488b9bca33d126d544165318e5ddb86",
  "observed_utc": "2026-12-09 20:34:37 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true
}
~~~

### R257 normal publication pull

~~~json
{
  "publication": "R257",
  "attempt": 1,
  "actual_pull": true,
  "origin_main": "aef5cf349244fcd5759c5f073a806534a2badf5c",
  "observed_utc": "2026-12-09 21:09:38 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true
}
~~~

### R258 normal publication pull

~~~json
{
  "publication": "R258",
  "attempt": 1,
  "actual_pull": true,
  "origin_main": "ef75a6b2ad3a8bdaa617c0a4a22007408db19d63",
  "observed_utc": "2026-12-09 21:29:14 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true
}
~~~
