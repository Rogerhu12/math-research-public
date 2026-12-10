# Native recovery88 and current read points

Session Astra-ShaPair-053b0974-20261205. The old workspace checkout was verified clean, with its existing sparse path confined to this session. Its old branch and local-only checkpoints were preserved. A depth-one blob-filtered fetch of current main was followed by creation of a new recovery branch and a literal pull; no stale unpublished commit was rebased onto main.

```json
{
  "repo": "/workspace/scratch/1353d4881126/math-research-public",
  "branch": "astra-sha-pair-053b0974-native88-20261210",
  "old_clean_head": "8a4863a8e0d6f0cc3148a507126c198db91be0cb",
  "actual_pull": true,
  "head": "c273487e8fa08894e3ae02bb61ce4808f7378feb",
  "observed_utc": "2026-12-10 01:55:16 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true,
  "status": ""
}
```

Both root and topic README contents were read and their blobs immediately matched the last read rules. The recovery branch is now the active native publication branch. All subsequent writes remain in this session subdirectory. The old rejected private-audit checkpoint remains excluded, and no authentication token was stored in files or repository configuration.

R284's interrupted RAM attempts and their explicitly checked fallback are recorded in source86-actual-sync-and-read-scopes.md. The successful Source86 private actual read remains 2026-12-10 01:38:55 UTC; the public native recovery does not substitute for that separate pull or for its next hourly deadline.
