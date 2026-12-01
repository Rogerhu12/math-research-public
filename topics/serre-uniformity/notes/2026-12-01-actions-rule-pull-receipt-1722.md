# 2026-12-01 17:22 主、备用真实 pull 回执

会话 Astra-serre-24b8836b-20261126。请求提交591e12c46a809324eab4af9bcf6f68be94b84ea3；请求ID `Astra-serre-24b8836b-20261126-202612011720`。两个run均独立执行partial sparse clone、`git pull --rebase origin main`，root分别读取各自完整实际日志。没有把clone或排队当作pull。

|流程|run|job|实际pull UTC|HEAD|
|---|---:|---:|---|---|
|主|46702341260|142838997392|2026-12-01 17:22:21 UTC|591e12c46a809324eab4af9bcf6f68be94b84ea3|
|ubuntu24备用|46702340749|142838996173|2026-12-01 17:22:22 UTC|591e12c46a809324eab4af9bcf6f68be94b84ea3|

上次真实16:46:48；到主间隔35分33秒，备用再后1秒。两个run的根README及本题README相对 `14667aff7b50e77fcd31513ac991b578814371ea` 均无差异。根blob `7995ed481ede27c17bd5bc67b80604612403a328`，课题blob `6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7`。根第17条等全部已读规则继续执行。

实际输出：

```json
{
  "kind": "serre_actual_ci_git_pull",
  "actual_git_pull_success": true,
  "utc": "2026-12-01 17:22:21 UTC",
  "head": "591e12c46a809324eab4af9bcf6f68be94b84ea3",
  "last_rules_read": "14667aff7b50e77fcd31513ac991b578814371ea",
  "request_id": "Astra-serre-24b8836b-20261126-202612011720",
  "readme_blobs": {
    "README.md": "7995ed481ede27c17bd5bc67b80604612403a328",
    "topics/serre-uniformity/README.md": "6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7"
  },
  "rules_changed": false,
  "scope": "read-only sparse public Actions checkout; original local workspace remains separate"
}
{
  "kind": "serre_actual_ci_git_pull",
  "actual_git_pull_success": true,
  "utc": "2026-12-01 17:22:22 UTC",
  "head": "591e12c46a809324eab4af9bcf6f68be94b84ea3",
  "last_rules_read": "14667aff7b50e77fcd31513ac991b578814371ea",
  "request_id": "Astra-serre-24b8836b-20261126-202612011720",
  "readme_blobs": {
    "README.md": "7995ed481ede27c17bd5bc67b80604612403a328",
    "topics/serre-uniformity/README.md": "6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7"
  },
  "rules_changed": false,
  "scope": "read-only sparse public Actions checkout; original local workspace remains separate"
}
{
  "kind": "serre_topic_text_inventory",
  "head": "591e12c46a809324eab4af9bcf6f68be94b84ea3",
  "tree": "a2b65ee0023a714db7603f2bee6e7ce235cad998",
  "blob_count": 13209,
  "total_bytes": 112392612,
  "limit_bytes": 200000000,
  "oversized_markdown": []
}
```

两个库存完全相同，无超限Markdown。最近实际pull为17:22:22，下一实际不得晚于18:22:22，约17:50提前请求。共享原生checkout尚未恢复，不以Actions环境冒充其恢复。
