# 2026-12-01 18:17 双真实pull与规则差异回执

本回执按两个公开 Actions 的完整实际日志逐一读取，不以请求提交代替 pull。请求为 `Astra-serre-24b8836b-20261126-202612011817`，请求提交 `2da55d228fa74ac3e2c96b9af1d0d8f7b8ee87c5`，已读规则基线 `e67a9ba35210e3e2501ecc3fa70d672f54ce5f89`。

| 执行 | run | job | 实际pull完成UTC | 实际HEAD |
|---|---|---|---|---|
| 主 ubuntu-latest | 46712929525 | 142877079957 | 2026-12-01 18:17:15 | 2da55d228fa74ac3e2c96b9af1d0d8f7b8ee87c5 |
| 备用 ubuntu-24.04 | 46712929613 | 142877080930 | 2026-12-01 18:17:15 | 2da55d228fa74ac3e2c96b9af1d0d8f7b8ee87c5 |

两次均实际执行 `git clone --filter=blob:none --sparse --depth=1 --no-checkout --branch main`、稀疏checkout，以及 `git pull --rebase --no-stat --quiet origin main`，随后fetch固定规则基线并比较两份README。两run均success，完整日志分别读取。

两README相对基线均空差异，`rules_changed=false`；无新增规矩需另读。原blob分别为：

- 根README：`7995ed481ede27c17bd5bc67b80604612403a328`。
- 本题README：`6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7`。

两个独立清单均读得topic树 `e138cb062236696c4af9712344d7247edcb3b12f`、13242个blob、113013324字节，无≥100000字节Markdown，低于200000000字节课题上限。

前次实际pull为17:54:08，至本次间隔23分7秒。下一真实pull应≤19:17:15，计划约18:45提前请求以留runner队列余量。根原生工作区没有新的成功pull：最后原生pull仍00:43:54至17b2f57a32983fedd64eb11cb7579549c7271ad1；16:40新partial clone与17:44恢复中断见原事件记录，不把公开runner冒称旧工作区恢复。数学研究继续。
