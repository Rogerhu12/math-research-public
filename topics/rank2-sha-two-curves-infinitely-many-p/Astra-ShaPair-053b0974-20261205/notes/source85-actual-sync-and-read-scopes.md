# Source85 actual sparse clones, literal pulls and rule checks

The existing workflow ran as run 48442200204, job 148796537484 and completed successfully. Root read the entire decoded job log: 7377 characters, 7379 UTF-8 bytes including its BOM. The log contains both successful partial-clone/literal-pull receipts and the immediate rule-blob checks. API reads before these receipts are not relabelled as pulls.

~~~json
[
  {
    "actual_pull": true,
    "actual_pull_read": "2e6a8e9432f760d0f59f31baefc76d4e31d92b04",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-10 00:44:29 UTC",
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
    "actual_pull_read": "83e35feff6223a0a8795d4e41c86020029e11203",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-10 00:47:28 UTC",
    "repo": "math-research",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": ""
  }
]
~~~

The last private receipt had been 2026-12-09 23:41:39 UTC. Its next-hour deadline was 00:41:39 UTC; shared API primary-limit backoff, concurrent ref movement and the offline native host delayed this actual completion until 00:47:28 UTC. The next private actual-pull deadline is 2026-12-10 01:47:28 UTC. Both root README blobs and the public topic README blob remained unchanged, so there was no rule difference to reread.

The exact public topic-directory comparison contains 111 old entries and 113 new ones, with no removal. Only this session and the new 9e41b6c2 and 21ca2545 session directories differ. Root read both new sessions' full H/log; 9e's R1 had already been read, and global review read the full 21ca R1. The latter's conditional extra Taylor digit remains a different finite angular component from the pure weight-p CM value; no original across-prime nonvanishing follows. Named mother-source increments have the narrower, explicitly stated audit scope in source85-named-public-increments.md.

The private topic-directory comparison has 22 entries at both cuts and two changed session directories. Root read their new HANDOFFs and exact log additions. The private route report blob is unchanged. Further new mathematical bodies and an intervening archived HANDOFF are not counted as fully read here. Only read status and receipt metadata are published; detailed private-source content remains outside this public batch.

Native remains offline after its brief stale-checkout recovery. On recovery, preserve all local-only checkpoints and start a new working branch from current origin/main. Do not push the old 8a4863a8 head or the rejected private-audit checkpoint.
