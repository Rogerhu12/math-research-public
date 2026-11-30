# 2026-11-30 23:10 UTC：真实只读 pull 与规则回执

公开运行 [46534166365](https://github.com/Rogerhu12/math-research-public/actions/runs/46534166365)，job `142255587159` 成功。该工作流实际部分/sparse clone 后执行 `git pull --rebase --no-stat --quiet origin main`；它不修复仍不可用的原本地副本，也不是数学运行。

```json
{
  "kind": "serre_actual_ci_git_pull",
  "actual_git_pull_success": true,
  "utc": "2026-11-30 23:10:36 UTC",
  "head": "33f64a846d1c5846794d0b83b6a1924df0d7aa0f",
  "last_rules_read": "d193f24ae61309831dafc736172a104c5523de68",
  "request_id": "Astra-serre-24b8836b-20261126-20261130231019",
  "readme_blobs": {
    "README.md": "99c5ad8d06e939e6cfbbab1afdeffa5463f15f18",
    "topics/serre-uniformity/README.md": "6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7"
  },
  "rules_changed": false,
  "scope": "read-only sparse public Actions checkout; original local workspace remains separate",
  "run_id": 46534166365,
  "job_id": 142255587159
}
```

已读完整日志：对已读父头 `d193f24ae61309831dafc736172a104c5523de68` 的根README及本课题README差异均为空，两个blob保持原值。实际pull时间23:10:36与上次22:31:32间隔小于一小时。此后按每小时至少一次继续实际pull并读规则差异。

完整topic递归清单（未截断）：

```json
{
  "kind": "serre_topic_text_inventory",
  "head": "33f64a846d1c5846794d0b83b6a1924df0d7aa0f",
  "tree": "bc7cd939b24ad4518af5cdab5854cb3d66d98317",
  "blob_count": 12897,
  "total_bytes": 108474224,
  "limit_bytes": 200000000,
  "oversized_markdown": []
}
```

没有MD达到100000字节；总目录仍小于200000000字节。日常发布另检查H<10000、open<30000和每个MD<100000。PAT未进入工作流；读取清单只用Actions内置只读令牌。
