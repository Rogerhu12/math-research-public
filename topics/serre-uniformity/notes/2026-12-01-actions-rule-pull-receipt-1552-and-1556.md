# 2026-12-01 15:52 与15:56 两次实际pull及规则差异回执

请求提交937aa0618491fd49b83071c8abb2000359692e81，请求号Astra-serre-24b8836b-20261126-202612011550。15:40计划因GitHub API速率限制延后，15:49恢复后立即准备/提交；主与ubuntu24备用均15:51:52入队。

| 实际运行 | job | 成功UTC | 实际HEAD |
| --- | --- | --- | --- |
| [主run46684208943](https://github.com/Rogerhu12/math-research-public/actions/runs/46684208943) | 142773550180 | 15:52:29 | d6d6df3978a5f05a3065361f2c9b8d1272f667fb |
| [备用run46684208900](https://github.com/Rogerhu12/math-research-public/actions/runs/46684208900) | 142773552365 | 15:56:17 | ee879686a1cb1fb5b901d55d8c137773f69bc849 |

两个run均在独立sparse/partial clone后真实执行git pull --rebase origin main。两份实际输出及README差异分别已读。前次真实15:19:43至本主运行相隔32分46秒，主至备用3分48秒，均未超过一小时。

两个头均相对已读ec6207d8212ab76be6290568d10817dfa7806946比较，根和课题README差异都为空。根blob7995ed481ede27c17bd5bc67b80604612403a328，课题blob6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7。没有重复通读未改变的部分。

主topic树9c8e12c2b269f5a4f890c5c06c7882a551e9d3e7，13183 blobs/112063436B；备用树a9d3c729920c773e11b3366513abc9e410da357b，13185 blobs/112067248B。两头均无≥100000B的Markdown，低于200MB。两次均contents只读、无数学执行。

最近真实pull更新为15:56:17，下次最迟16:56:17，约16:20提前请求。原共享环境15:41仍不可用；后续继续按根8/17固定父头小文本及纸推，不把API比较冒称原生pull。
