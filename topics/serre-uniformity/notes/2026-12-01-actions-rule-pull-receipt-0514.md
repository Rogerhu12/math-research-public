# 2026-12-01 05:14 真实部分克隆与 pull 回执

请求提交390566c98a87d5eb25f81356322e3391000e0c7f；请求Astra-serre-24b8836b-20261126-20261201051437。

公开 [run46581523826](https://github.com/Rogerhu12/math-research-public/actions/runs/46581523826)、job142417013570成功；root已逐读整个实际日志，以下取实际执行输出，不把脚本文本当执行回执。

- 真实 sparse partial clone（filter=blob:none、depth=1）后执行 git pull --rebase --no-stat --quiet origin main。
- 实际完成 2026-12-01 05:14:50 UTC，HEAD b5a1a6776975be750413ac42965ff06d53e0be16。比上一真实pull04:43:31间隔31分19秒。
- 与已读基线 fcee0b4a47d5a910ca9927d70bd3d6c35b593e6a 比较根README及课题README，差异为空。根第17条已先在5b317e2ab4546caafeac33b42069a86032a7bb1e读过并执行；本次未重读全文。
- 根README blob 7995ed481ede27c17bd5bc67b80604612403a328；课题README blob 6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7。
- 课题tree 855a07a7dec602bedc35923ae65d69aca0a0fdd0，13020个blob，109988725字节；无≥100000字节的Markdown，低于200MB。
- 这是公开Actions的只读检出，不把它冒称原本地工作树已恢复。05:11原生重试仍报告无可用执行环境，按根规8/17继续API小文本与纸推。
- 下一真实pull不晚于06:14:50，计划05:55。无数学程序。

```json
{
  "receipt": {
    "kind": "serre_actual_ci_git_pull",
    "actual_git_pull_success": true,
    "utc": "2026-12-01 05:14:50 UTC",
    "head": "b5a1a6776975be750413ac42965ff06d53e0be16",
    "last_rules_read": "fcee0b4a47d5a910ca9927d70bd3d6c35b593e6a",
    "request_id": "Astra-serre-24b8836b-20261126-20261201051437",
    "readme_blobs": {
      "README.md": "7995ed481ede27c17bd5bc67b80604612403a328",
      "topics/serre-uniformity/README.md": "6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7"
    },
    "rules_changed": false,
    "scope": "read-only sparse public Actions checkout; original local workspace remains separate"
  },
  "inventory": {
    "kind": "serre_topic_text_inventory",
    "head": "b5a1a6776975be750413ac42965ff06d53e0be16",
    "tree": "855a07a7dec602bedc35923ae65d69aca0a0fdd0",
    "blob_count": 13020,
    "total_bytes": 109988725,
    "limit_bytes": 200000000,
    "oversized_markdown": []
  }
}
```
