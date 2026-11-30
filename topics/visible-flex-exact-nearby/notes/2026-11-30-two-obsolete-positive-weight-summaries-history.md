# 两份旧 positive-weight 探针摘要的不可变历史身份

2026-11-30 09:51 UTC，Astra-exact-e4c2051d-20261130。

根规则要求 topic 小于 200000000 B，并禁止把可重算数值输出当新交付。2026-11-30 09:48 UTC 对提交 8fd8b644ca11335ceb40757bd2c7ff9ad96fa473 的完整树元数据增量核算为 199949788 B；继后的只读接收源还占少量空间。本次仅以普通新提交移除下面两个旧生成摘要（共119066 B），不改历史、源、输入 manifest、证明、实际原始权重或正在消费的计算输入。

原文件全文在本次删除的父提交 `469c10dfbc6a3195a64ac2f69fe36f3ac824b530` 的同一路径，也可用表中 Git blob 读取；恢复/查看全文不需重跑科学目标。准确文件名搜索无当前直接消费者，宽搜索确认两份只是旧探针输出；producer 的输出分支也逐项核过。

| 原 notes 路径 | 字节 | Git blob | 全文 SHA256 |
| --- | ---: | --- | --- |
| 2026-11-13-Codazzi-positive-weights-r02-n256-s3.json | 59584 | e5b996f3dd706289559ea46901d0cb2aa684099e | c47afa524b8d0c317edf963465821f9788971bb6a54e37ad2336476306977335 |
| 2026-11-13-Codazzi-positive-weights-r02-n512-s3.json | 59482 | 974b5eecfdabb0578e57653330fba7d86552bcec | 76bcdf11efee2d3a09d8025a0dae595b115d177886678784c664e3b91c8c4302 |

两份原始状态均为 `complete=true, failure=null, certified=false, candidate_positivity_certified=false, weight_inequalities_certified=false, continuation_certified=false`。n256 的浮点诊断最小值 −1.0194855271848065；n512 的诊断最小值 1.001772877210753。后者也没有连续正性或闭合认证，不将浮点样本改成证明。原全部诊断、时间节点、失败栏、依赖、运行参数都留在上述完整历史。

共同 producer 为 `scripts/fourfold_codazzi_positive_weights_probe.py`，SHA256 d8f140be6bf07e221f0e83d789ffc42e0db495d3c71a2127e4786e89fa038383；此源在本次核查的 main 上仍逐字相同。原 target SHA256 91040c2271fa32c42e79d2af1ee706d4362683ecbc18f1000de2521b8c136848，candidate manifest 715b139505c8b7a34ca06e0cbadbd109e777205ede11f6cf7a2f753861fa1316，原 candidate da1dcc9e5dbeff97998023db376c9e0c3fcfae48639cc1639dba57c7494c91a3。两次均 smoothing=3、grid=2048、475 pieces、6266 RHS calls、rtol=2e−8、atol=2e−10、max_step=.0005、requested right=1/5；它们不是当前 ac1 修补真支结论。

原权重包本身本次不动：n256 的1375869 B包 SHA256 93d0a4f808b05a1faca82b47839cb3e3bea86918d6577325d3ef1c8fc52c07c4；n512 的2830191 B包 SHA256 b18e9c67bd4f4b18fe21c047bca89a24be4e3418b6229bc7355b3b48b37781db。历史 scratch 路径及原数据的当下可取得性仍以全文记录为准；不宣称旧 scratch 包仍在线。
