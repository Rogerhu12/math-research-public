# Native89: recovery after the Source87 API receipt

The persistent native88 branch was clean at ba1646f9. It had no unpublished commit. After execution-host recovery, a normal literal pull --rebase incorporated main, including the already-published Source87 read receipt d0059908, without replay or duplication. Both rule contents were read and their blobs were unchanged. No old local-only checkpoint was touched.

~~~json
{
  "repo": "/workspace/scratch/1353d4881126/math-research-public",
  "branch": "astra-sha-pair-053b0974-native88-20261210",
  "old_head": "ba1646f9aaa2dc3919bf3dd8f518fa721056a03c",
  "actual_pull": true,
  "head": "0e40c3114144d5ee30865fdbd8a4c6cbeb638ce8",
  "observed_utc": "2026-12-10 02:35:10 UTC",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true,
  "status": ""
}
~~~
