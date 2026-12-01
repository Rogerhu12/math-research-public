# Run41：已自然结束派生观测的完整生成链、原结论与逐字历史恢复

本说明只对应实际 Run41 的一份派生观测 JSON。依据根 README 第15条，完整原科学源、全参数、真实独立输入链、原运行及输出全身份均保留后，由主线程通过普通 git commit/push 退出这份可再生数值输出。本稿不是新科学求解，也没有把科学内容移到题外作为替代输入。是否已经退出须看另行产生的真实行政收据及实际 main；本说明本身不冒称发布已完成。

## 1. 唯一退出范围与完整历史

原路径为 `topics/visible-flex-larger-amplitude/notes/run41-bent-end-fan-46151180968-1.json`。当前固定依据 main `1793f2389b7c70e628805c6d0a029f7014687ad5`，原科学源提交为 `99b21d94acad01b4f3101fda9afde7acd3f74bdb`。两份独立完整历史对象如下，均在各自固定 commit 的同一路径，已整件读取、核字节数与 whole SHA256；二者完整 scientific_summary 对象相等。

|表示|固定 commit|bytes|Git blob|whole SHA256|
|---|---|---:|---|---|
|退出前当前全文|1793f2389b7c70e628805c6d0a029f7014687ad5|74308|395c7b267309e41d4c90ff265683d88349f0feed|e40ebd381088427e0dfcbff4203cce2527ba3c95b3d1a20daa9182a659c97a1d|
|原先完整公开全文|f541c9d735e0cfa71f28754e157d27d521acc2e9|85279|9d5052a00e53f5604d998a0f7c6a44df875dec11|a6e5e3daf5746f17eb5609ad6951f14bd5dcf3be7da56d4b173a5ea5b72a9f99|

退出的是当前 74308 B 一件。早先格式表示的节省不重复计；上表原先较长全文的字节数不当作本次收益。任何其它 report、NPZ、父件、状态、科学源码或数学正文均不在此删除列表。

## 2. 真实终态及原科学结论

[原公开 run](https://github.com/Rogerhu12/math-research-public/actions/runs/46151180968) 为 attempt 1，原 job `140997950457`。官方状态 `completed/success`；原科学 PID 2553，实际开始 2026-11-28T13:45:38Z、返回 2026-11-28T16:43:42Z，exit 0，原 phase `scientific-return`、terminal true。原完整 summary 70324 B / SHA256 `15582d867a43205f75b9d0afb5934aee79c0d40895a8c3d6d3bf6ece842b167c`，状态 `completed_full_finite_time_and_fixed_metric_refinements`，包含 8 个完成阶段。

The completed eight-stage search did not establish the required 1e-6 same-g tolerance, continuous embedding or reach. The three independent fixed-refinement Gram peaks were 0.4772011994707992, 0.48152122682469634 and 0.4934703035155432; the final curvature peak was 266.49926933484886. Both unchanged launch and actual-refinement Markdown files retain the complete original conclusion, all displayed tables and all full field/point/time identities.

Actions 的 success 只表示自然返回，不支付原数学目标。下列整件历史说明和原来源目录仍在题内逐字保留，原科学解释、失败范围与全部现有数学段落未更改：

|保留完整文件|bytes|Git blob|whole SHA256|
|---|---:|---|---|
| topics/visible-flex-larger-amplitude/notes/2026-11-28-run41-delayed-hard-end-complete-launch.md | 32546 | `22a9bce4f3ec1d55b5760f2847c4a9b25e89b700` | `9923df1e1d568ac64947eee0dbc3b7e5809819df16f892f4a6aeb6759e529ec0` |
| topics/visible-flex-larger-amplitude/notes/2026-11-28-run41-actual-refinements-and-closed-geometry.md | 17402 | `d0709d9ce4ce8505f0f95ca4916b1768317445d0` | `0280a9bd72f8c17324f6442b8458dfd4739761aaf1d71ba087ce96a891169cbb` |
| topics/visible-flex-larger-amplitude/computations/run41-complete-bent-end-fan-source-and-launch-delivery.json | 14103 | `f79f13d6d9909fd8024f1f920aa4ea64841a1492` | `22c18e2fde8446b90f852fe67bc995d37a4cdbb5f3e8e6c16e72646f3de99189` |

## 3. 原完整输入闭包与不变预算

[完整生成与历史清单](2026-12-01-run41-completed-reproducible-output-manifest.json) 绑定 21 个完整来源角色在当前 main 与原科学提交的同路径全身份；其中包括完整科学源、完整参数、完整请求、原 observer/workflow/git 辅助源，以及仅作环境来源说明、不会执行为科学输入的旧环境模板。清单使用两个共同 commit 绑定每件完整文件一次；它没有改动任何原源体或科学值。

All five original coarse designs with two positive time knots, followed by the original 4/8/16-knot fixed-target refinements, all original 52/60/68/76 nfev and 85/95/105/125 inner budgets, complete hard/end/roll dictionaries, 65-time final checks and seven whole image/moment phases: eight completed stages. The full R752/R753 initial metric and every original parameter remain unchanged.

原 Python 3.12.14、numpy 2.3.5、scipy 1.17.0、原 Python/hash 设置及所有 BLAS 单线程环境均由完整原 request/parameters 固定。完整输入冻结规则是原 `freeze_source`：新建 detached no-checkout worktree，只从原触发提交写入 `request.scientific_inputs` 的每件完整内容，逐项验证 bytes/Git/SHA。原 observer 从该冻结目录启动，并给出一个新的输出目录。控制器和环境模板不是额外科学父输入。

The complete delayed-turn main builds a new fixed R752/R753 analytical initial metric, starts the five original designs from zeros, and promotes only its own current-run field through the original 4/8/16 refinements. The imported Run40 module supplies functions and analytical fields; it does not call Run40 main or read the selected Run40 observation.

没有任何外部科学输入文件、待恢复 artifact、唯一未知状态或本次被退报告参与该原生成链。全原科学文件仍原位保存，不只剩 hash；今后真正复算应另开真实获准的公共 Actions 原预算任务，并记新的实际 run/attempt/PID/UTC，不能伪装旧运行。

原科学入口和完整参数路径保持为：

```sh
python -u topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_hard_end_phase.py --params topics/visible-flex-larger-amplitude/computations/bent-hard-end-phase-design-v1.json --geometry-source topics/visible-flex-larger-amplitude/scripts/resume_20261126/r753_rectifying_cylinder_and_cap_fans.py --out "$RUNNER_TEMP/run41-field"
```

这条命令是原任务复现责任的说明，本次资格审阅与退出没有运行它。浮点复算不许冒称能重现旧机器时间/PID/所有浮点末位；旧原件逐字恢复由下一节独立完成。

## 4. 全件历史恢复，不依赖会过期的 artifact

完整读取器为 `topics/visible-flex-larger-amplitude/scripts/restore_run41_completed_output.py`，3342 B / Git `3bc0d714a5120f5173f48ed1b8370ed5a675b549` / SHA256 `8a176a5131f6d7a8d53f633d3df6c9ac118f08f202a9fe8a3c1a44bde8630f75`。它只使用 Python 标准库和普通 git：先核本清单全 SHA256，再解析固定路径的 Git 对象，先查元数据尺寸，随后整件读取，核 bytes、Git blob 以及 whole SHA256，写入尚不存在的新文件。所有历史原件均小于100000 B；没有切片、压缩、重新编码或科学运行。

在有本仓库及已发布读取器的独立工作目录，可先取固定历史 commit，再选择 `current` 或 `original`：

```sh
git fetch --filter=blob:none --depth=1 origin 1793f2389b7c70e628805c6d0a029f7014687ad5
git fetch --filter=blob:none --depth=1 origin f541c9d735e0cfa71f28754e157d27d521acc2e9
python topics/visible-flex-larger-amplitude/scripts/restore_run41_completed_output.py --manifest topics/visible-flex-larger-amplitude/notes/2026-12-01-run41-completed-reproducible-output-manifest.json --repo . --index 0 --variant current --output run41-current-complete.json
python topics/visible-flex-larger-amplitude/scripts/restore_run41_completed_output.py --manifest topics/visible-flex-larger-amplitude/notes/2026-12-01-run41-completed-reproducible-output-manifest.json --repo . --index 0 --variant original --output run41-original-complete.json
```

两个输出是两件完整旧原文，不是抽取数值的摘要。保留 Markdown 中对该报告的历史引用，以及 Run40/41 的阶段前缀与 omit-later-fields 显示规则，均可据完整 `current` 对象按其原来声明的精确指针解释；所有这些 Markdown 原字节不变。这些是已结束结果的文档展示，不能冒称另一条科学输入链。恢复到一个独立新工作副本后，也可在相同相对路径使用整个恢复对象。独立 Git 历史本来就保存完整原件；本次没有把科学原文新搬到控制目录。

## 5. 有界真实消费者审阅与明确排除

完整有界审阅为 `.github/publication/visible-larger/run38-run40-run41-ended-output-consumer-review.json`，70434 B / Git `952f8f12e8186292f5851c143f95160c20391dcd` / SHA256 `864fc91b32b599953715136aa2fb221e52a13a5648a3652faaf65ef1b6207e59`。它列明263件独立完整小文本及每件全身份，总5400313 B：105件当前后继请求、完整 prepared154/155/157、active156/157-A2/158/159、原连续证书、已存在真实恢复链、三组完整源闭包以及新160/161/162科学和行政来源。

逐件全文比较本组三个目标的完整路径、basename、当前及原先 whole Git/SHA、实际 run 号与输出前缀。没有命中后继实际科学输入。六次前缀命中仅在三组各自原 request/workflow 的输出命名，完整身份命中为零。原运行的独立文件 I/O 边界已按完整源核查，未用“没搜到名字”代替父链含义。此结论只对明确列出的范围，不声称全仓库所有未来消费者均已排除。

Run39 原报告明确被 Run39b 的 `scientific_inputs.original_observation`、`--parent-observation` 及 `original_full_parent` 实际要求，所以 Run39 完整原位保留。36/37/43/46/48/49/旧R48/RET63/75、prepared154/155、原157真实状态与恢复父、活158/159/160、161/162原输入、所有未知或未返状态同样不变。此前已经消费的任何容量不重计。

## 6. 普通发布边界与实际计账

主线程只用既有 root15 complete-generation-chain hook 的新增显式 Run41 白名单。它真实 pull 后立即核双 README，整核唯一删除目标、全部当前和固定来源、完整参数及保留结论，再校验两份固定历史对象。只安装本说明、完整清单、完整历史读取器，删除本节唯一完整派生输出，并写真实 run/attempt/control/main/UTC 收据。无科学重演、模拟、AST、fixture 或新增科学准入条件。

最终净收益必须以 74308 B 减去这三件新文件的真实字节数，再减真实行政收据及导航增长；收据上限预留10000 B。任何来源身份变化都停止该 item，不换输入、不缩参数、不假造终态。本代理只准备 detached 小文本，refs/main/QUEUE 由主线程独占。
