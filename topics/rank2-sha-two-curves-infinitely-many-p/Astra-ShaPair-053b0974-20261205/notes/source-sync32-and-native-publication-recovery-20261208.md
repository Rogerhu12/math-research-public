# source-sync32 与终端恢复回执

root 已完整读该次 decoded log。下列两次确为部分克隆后的 literal pull；三README pins逐比未变，工作树均clean。日志仅记run与摘要，不存可重算输出。

```json
{
  "run_id": 48019880277,
  "job_id": 147318055724,
  "decoded_log_bytes": 7381,
  "decoded_log_sha256": "c5024217091c35689ace2ba1d5cabe99023462162fccb3f36fb4d0e9ebfd37ce",
  "receipts": [
    {
      "actual_pull": true,
      "actual_pull_read": "194625eee06d24eb8847582379230f3e960f1c49",
      "executor": "GitHub Actions",
      "observed_utc": "2026-12-08 08:29:07 UTC",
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
      "actual_pull_read": "ded164f99e7a0a47ac654b1e0956259a73a6f3ca",
      "executor": "GitHub Actions",
      "observed_utc": "2026-12-08 08:30:39 UTC",
      "repo": "math-research",
      "rule_blobs": {
        "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
      },
      "rules_unchanged": true,
      "status": ""
    }
  ],
  "root_read_full_log": true
}
```

第51及第52–55已native git推送。第56在非FF或remote ref并发锁变更后立即literal pull --rebase；随后终端断连，保留完整候选。只读检查远端未有该篇后继续恢复native推送，不force，不把失败算成功。第56草稿附录的显示数学分隔符在发布前修为双美元号；数学内容未变。第57继续原40类单点隔离，第58的native普通CM校准以Kassaei6.1–6.3、Brasca§1和Finis1.1(i)原文范围为准。
