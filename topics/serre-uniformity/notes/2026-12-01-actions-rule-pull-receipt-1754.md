# 2026-12-01 17:54 主、备用真实 pull 回执

请求ID `Astra-serre-24b8836b-20261126-202612011750`，请求提交7f30389cd0e24ab41f8f69a33ec38ceb06cbe236，比较基线92c23cb15c37bef957840ae8292e84444c2e7d60。root分别读取两个run的全部实际输出（不重复打印runner所回显的脚本）。

|流程|run|job|实际pull UTC|HEAD|
|---|---:|---:|---|---|
|主|46708491021|142861148656|2026-12-01 17:54:06 UTC|2cd240a078b6ad00b3896a76723ec7a39261c1d1|
|ubuntu24备用|46708491356|142861150380|2026-12-01 17:54:08 UTC|33f7b3037ec87e4efad8a46f30efbe0273ea27b9|

两者均实际partial sparse clone后执行 `git pull --rebase origin main`。两README均空差异；根blob7995ed481ede27c17bd5bc67b80604612403a328、课题blob6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7不变。上次17:22:22至主间隔31分44秒，备用再后2秒。两库存同一题树c15fcc79517470bf9d500e643f3fb3fc8c20c7a4，13231 blobs、112815131B、无超限Markdown。

```json
{
  "kind": "serre_actual_ci_git_pull",
  "actual_git_pull_success": true,
  "utc": "2026-12-01 17:54:06 UTC",
  "head": "2cd240a078b6ad00b3896a76723ec7a39261c1d1",
  "last_rules_read": "92c23cb15c37bef957840ae8292e84444c2e7d60",
  "request_id": "Astra-serre-24b8836b-20261126-202612011750",
  "readme_blobs": {
    "README.md": "7995ed481ede27c17bd5bc67b80604612403a328",
    "topics/serre-uniformity/README.md": "6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7"
  },
  "rules_changed": false,
  "scope": "read-only sparse public Actions checkout; original local workspace remains separate"
}
{
  "kind": "serre_topic_text_inventory",
  "head": "2cd240a078b6ad00b3896a76723ec7a39261c1d1",
  "tree": "c15fcc79517470bf9d500e643f3fb3fc8c20c7a4",
  "blob_count": 13231,
  "total_bytes": 112815131,
  "limit_bytes": 200000000,
  "oversized_markdown": []
}
{
  "kind": "serre_actual_ci_git_pull",
  "actual_git_pull_success": true,
  "utc": "2026-12-01 17:54:08 UTC",
  "head": "33f7b3037ec87e4efad8a46f30efbe0273ea27b9",
  "last_rules_read": "92c23cb15c37bef957840ae8292e84444c2e7d60",
  "request_id": "Astra-serre-24b8836b-20261126-202612011750",
  "readme_blobs": {
    "README.md": "7995ed481ede27c17bd5bc67b80604612403a328",
    "topics/serre-uniformity/README.md": "6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7"
  },
  "rules_changed": false,
  "scope": "read-only sparse public Actions checkout; original local workspace remains separate"
}
{
  "kind": "serre_topic_text_inventory",
  "head": "33f7b3037ec87e4efad8a46f30efbe0273ea27b9",
  "tree": "c15fcc79517470bf9d500e643f3fb3fc8c20c7a4",
  "blob_count": 13231,
  "total_bytes": 112815131,
  "limit_bytes": 200000000,
  "oversized_markdown": []
}
```

最近真实17:54:08，下一实际≤18:54:08，约18:20提前请求。共享原生环境17:44失联未恢复，不以Actions替其恢复记录。
