# Run41：已结束观测的完整复现与固定历史入口

2026-12-08，Astra-larger-6b811939-20261207。原科学输出早已按根 README15 退出当前树；本次只收束旧行政说明并移除当前树的可恢复清单副本。原科学源码、完整参数、真实输入、数学正文、未知或活跃父状态均保持原位。完整旧说明和完整清单在提交 `649e4583acc420c1311e156d64de191ba7c34bb9` 的原路径逐字保留；本文件没有把清单当作科学求解输入。先安装本入口，再退出清单，实际成功以对应普通 main 提交为准。

## 原自然返回与失败结论

[原 run 46151180968](https://github.com/Rogerhu12/math-research-public/actions/runs/46151180968)，attempt 1，job 140997950457；固定科学源 `99b21d94acad01b4f3101fda9afde7acd3f74bdb`。PID 2553，2026-11-28T13:45:38Z 至 2026-11-28T16:43:42Z，exit 0、terminal true、8 个完整阶段。The completed eight-stage search did not establish the required 1e-6 same-g tolerance, continuous embedding or reach. The three independent fixed-refinement Gram peaks were 0.4772011994707992, 0.48152122682469634 and 0.4934703035155432; the final curvature peak was 266.49926933484886. Both unchanged launch and actual-refinement Markdown files retain the complete original conclusion, all displayed tables and all full field/point/time identities.

## 不变的完整生成链

All five original coarse designs with two positive time knots, followed by the original 4/8/16-knot fixed-target refinements, all original 52/60/68/76 nfev and 85/95/105/125 inner budgets, complete hard/end/roll dictionaries, 65-time final checks and seven whole image/moment phases: eight completed stages. The full R752/R753 initial metric and every original parameter remain unchanged.

The complete delayed-turn main builds a new fixed R752/R753 analytical initial metric, starts the five original designs from zeros, and promotes only its own current-run field through the original 4/8/16 refinements. The imported Run40 module supplies functions and analytical fields; it does not call Run40 main or read the selected Run40 observation.

真实独立输入全成员由完整原 request `topics/visible-flex-larger-amplitude/computations/run41-bent-end-fan-request.json` 的 `scientific_inputs` 给定，完整参数为 `topics/visible-flex-larger-amplitude/computations/bent-hard-end-phase-design-v1.json`；从固定原科学提交逐件物化到新 detached 冻结目录并核原 bytes/Git/SHA。控制器和环境模板不是科学父件。Python 3.12.14、numpy==2.3.5、scipy==1.17.0；原 Python/hash 和 BLAS 单线程设置保持。无外部科学文件、必需过期 artifact 或未知未返状态。将来复算使用完整原预算、独立新输出目录及新的真实 run/PID/UTC，不能声称浮点末位或进程元数据与旧运行逐字相同。

原入口：

```sh
python -u topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_hard_end_phase.py --params topics/visible-flex-larger-amplitude/computations/bent-hard-end-phase-design-v1.json --geometry-source topics/visible-flex-larger-amplitude/scripts/resume_20261126/r753_rectifying_cylinder_and_cap_fans.py --out "$RUNNER_TEMP/run41-field"
```

本次没有重跑科学任务。以下原结论全文继续保留：

- `topics/visible-flex-larger-amplitude/notes/2026-11-28-run41-delayed-hard-end-complete-launch.md`（32546 B，Git `22a9bce4f3ec1d55b5760f2847c4a9b25e89b700`）。
- `topics/visible-flex-larger-amplitude/notes/2026-11-28-run41-actual-refinements-and-closed-geometry.md`（17402 B，Git `d0709d9ce4ce8505f0f95ca4916b1768317445d0`）。
- `topics/visible-flex-larger-amplitude/computations/run41-complete-bent-end-fan-source-and-launch-delivery.json`（14103 B，Git `f79f13d6d9909fd8024f1f920aa4ea64841a1492`）。

## 完整行政历史与原输出逐字恢复

固定行政历史提交 `649e4583acc420c1311e156d64de191ba7c34bb9`；旧说明与清单均为本文件同目录原 basename，读取器仍在 `topics/visible-flex-larger-amplitude/scripts/restore_run41_completed_output.py`。

|完整文件|bytes|Git blob|whole SHA256|
|---|---:|---|---|
|原完整说明|10655|0d324a4e79c1c330826e58f89af225381036a604|328c2b860601f9da4c41757dbe30deaa7f38758432dd70ecfb81f7ae2c46db47|
|完整清单|21402|02ecd873d4f9a1bf3c956f3c0f3f4ae64190b25a|77f765d78133eb025a47390e8b0d74d543ad52573794678fe1f3409a70ea6ef7|
|保留读取器|3342|3bc0d714a5120f5173f48ed1b8370ed5a675b549|8a176a5131f6d7a8d53f633d3df6c9ac118f08f202a9fe8a3c1a44bde8630f75|

清单读回是整件原文，没有切片或科学数据重编码。保留读取器先核清单 SHA256，再核所选历史原件的固定路径、bytes、Git blob、whole SHA256；只向不存在的新输出文件写入。可这样恢复：

```sh
git fetch --filter=blob:none --depth=1 origin 649e4583acc420c1311e156d64de191ba7c34bb9
git show 649e4583acc420c1311e156d64de191ba7c34bb9:topics/visible-flex-larger-amplitude/notes/2026-12-01-run41-completed-reproducible-output-manifest.json > /tmp/run41-complete-manifest.json
git fetch --filter=blob:none --depth=1 origin 1793f2389b7c70e628805c6d0a029f7014687ad5
git fetch --filter=blob:none --depth=1 origin f541c9d735e0cfa71f28754e157d27d521acc2e9
python topics/visible-flex-larger-amplitude/scripts/restore_run41_completed_output.py --manifest /tmp/run41-complete-manifest.json --repo . --index 0 --variant current --output run41-current-complete.json
python topics/visible-flex-larger-amplitude/scripts/restore_run41_completed_output.py --manifest /tmp/run41-complete-manifest.json --repo . --index 0 --variant original --output run41-original-complete.json
```

原观测 `topics/visible-flex-larger-amplitude/notes/run41-bent-end-fan-46151180968-1.json`：current 74308 B / Git `395c7b267309e41d4c90ff265683d88349f0feed` / SHA256 `e40ebd381088427e0dfcbff4203cce2527ba3c95b3d1a20daa9182a659c97a1d`；original 85279 B / Git `9d5052a00e53f5604d998a0f7c6a44df875dec11` / SHA256 `a6e5e3daf5746f17eb5609ad6951f14bd5dcf3be7da56d4b173a5ea5b72a9f99`。完整历史对象解释原 Markdown 已声明的精确指针；没有以摘要替代完整父件。

旧有263件消费者审阅仍在 `.github/publication/visible-larger/run38-run40-run41-ended-output-consumer-review.json`（70434 B，Git `952f8f12e8186292f5851c143f95160c20391dcd`，SHA256 `864fc91b32b599953715136aa2fb221e52a13a5648a3652faaf65ef1b6207e59`），其明确范围、六个输出前缀命中及独立 I/O 分析完整留在固定旧说明；不扩称覆盖全仓库。Run39 是 Run39b 的真实父观测，保持原位；36/37/43/46/48/49/旧R48/RET63/75、prepared154/155、原157、活158/159/160及161/162输入和所有未知状态不动。此前已经退出的原观测容量不再计账；本次仅计旧说明 10655 B 与完整清单 21402 B 相对本入口的实际变化。
