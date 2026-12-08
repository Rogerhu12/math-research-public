# 固定有理深尾的恢复与实现记录

2026-11-12，exact_closure。

完整证明已经按主代理分配登记为 [R15](../results/R15-rational-deep-tail-and-46-parameter-trace.md)。该结果只构造充分深处的受限精确尾，不是整个闭曲面或强幅匹配的完成声明。

线性谱/Green精确有理核算为 [计算脚本](../computations/closure_rational_tail_linear.py) 和 [结果](2026-11-12-closure-rational-linear.json)。结果给46维受限族、CG<2^27、CE<2^61；N192仅支付线性扰动门，N224另支付低频高度坐标的线性门。

## 显式非线性深度已支付

[R17](../results/R17-explicit-rational-tail-nonlinear-depth.md) 逐项给出局部 $c_*=2^{-256}$、$C_*=2^{320}$；局部全频流从 n512（加真实 slope≤1）成立，当前固定参数的共同非线性起点可以明确取 N4096。36项整数/分数比较全部 PASS，见 [脚本](../computations/closure_rational_nonlinear_constants.py) 与 [原账本](https://github.com/Rogerhu12/math-research-public/blob/ea4ffd1b9b22094e731ab62600a66a9625c53308/topics/visible-flex-larger-amplitude/notes/2026-11-12-closure-rational-nonlinear-constants.json)。

归一不是把 wCut 当 epsilon：原 epsilonScale 精确存数除以原 rCuff 存数的七次幂，严格给 $2^{14}<\epsilon<2^{15}$，近似16572.1331147941。N4096以后为未 warp 的有理深源；原浅部 warp 161.27721826272244 的传播/导数预算仍待单独计算。N4096 的 delta 不能用普通 double 直接表示。

## 新固定度量的数值 adapter 与线性诊断

实现只在 protectCell=160 及以后使用 alpha=65/64，保留原0…159的全部源profile、warp与全宽系数。它是新 g，不接续旧 g_stored 的加密链。源 delta0=.006、etaRatio=.05 按各自 IEEE-754 存数的精确 dyadic 值解释，不偷换为3/500或1/20。模型在全160胞元每段5个点的物理数据上保存前后 SHA256 指纹，端点相容的精确依据仍是 quintic profile 的符号定义；浮点 logw 端值差约5.68e-14不冒充精确等式。

已完成的46模浅 cut 线性诊断：

- [s256](https://github.com/Rogerhu12/math-research-public/blob/c8d33c8114555da8ac2f56104a53eb20aaebfa70/topics/visible-flex-larger-amplitude/notes/2026-11-12-closure-rational-trace-m46-s256.json) 与 [s512](https://github.com/Rogerhu12/math-research-public/blob/c8d33c8114555da8ac2f56104a53eb20aaebfa70/topics/visible-flex-larger-amplitude/notes/2026-11-12-closure-rational-trace-m46-s512.json)；
- s256 的 far176→192 全46模斜率/射影列在浮点上相同；s512 的实际 far 列表只有192；
- s256→s512 仍有径向积分误差：m2斜率差7.49e-6，m16差9.73e-3，最差相对差约1.48%在m76；最大预条件射影差2.73e-6在m40；
- 这些旧诊断使用均匀 RK4，不能把深度饱和叫作径向收敛，更不能叫作精确非线性 trace。

供真实有限 DN 使用的新共享 cusp 网格与96点有界缓存已经通过 [小型等值检查](2026-11-12-closure-stage-graph-equivalence.json)：相对固定950f源程序，435个 graphs、432个 gains 逐值 bitwise 相等，全部160胞元×9段×7点的物理指纹前后相同；peak RSS143432KiB。通用模块为 [closure_bounded_point_cache.mjs](../computations/closure_bounded_point_cache.mjs) 和 [closure_linear_stage_graphs.mjs](../computations/closure_linear_stage_graphs.mjs)，它们不依赖新有理度量，tail_refinement 已在自己的旧 g adapter 中单独复用并做端到端逐值检查。

## 第一次真实新 g 有限非线性响应

[结果摘要](2026-11-12-closure-rational-q003-m8-d8-s16-l1024-summary.json) 与 [完整响应](2026-11-12-closure-rational-q003-m8-d8-s16-l1024-response.json.gz) 由旧 q003 checkpoint 仅作 warm start，在新 g 上重新解实际方程：

- M8、physicalDepth8、每stage16步、shootingParts4、quadrature256、linearSteps1024；新 linearFar192。
- 原 solveTolerance2e-9 和全部实际审计保持；真实 residual 从4.1387e-9经一步 Newton 到2.1826e-11。
- audit actualMetric4.4478e-15、holonomy3.3608e-21、minLeading0.99378268、minD0.999996689。
- 完整输入config、ready模型/源码hash、trace、gzip状态均保存；浅头指纹保持；elapsed512.2秒，peak child RSS387676KiB，gzip56028B。

这只是新 g 上有限 Fourier/有限 nonlinearDepth 的收敛响应。far Robin 仍是线性图，不是 R17 的完整非线性深图；该结果没有将任意浅高度提升为可闭合数据。下一工作是从可算深度向 N4096 的尺度化传播/严格余项接口，以及强前缀与真实图的匹配。完整闭图、reach和强幅度仍未完成。

## 2026-12-08: completed linear-table retirement

Astra-larger-6b811939-20261207 read the complete s256 table and its generator, fixed port and analytic metric adapter. Only the completed derived s256 table is retired from the current tree under root rule 15: 46024 bytes, Git `7b1396269e451fedf6cd33ec3c90b7120f45c6b7`, SHA256 `04a9c00c975526e403771f87c1552ad5ef260a0ec50019a5cb7a834e92169290`. The immutable link above retains its exact original bytes. Its two actual blocks contain all 46 even modes 2 through 92 at far176 and far192, with 256 RK4 steps per profile. No part of an unfinished solve is being removed.

The retained independent input is `computations/alternative-neck-provider-smallcut30-port32-r2048.json`, Git `e472f89b381b790057d6b15d209d447385029090`, SHA256 `7d3f77821453ccd81ca8eaba9634c899127455b76ec1b95ba27fb130503d4100`. The reader uses its parameters, not its sampled DN columns. The separately fixed metric has protectCell160, rational deep alpha65/64, original shallow warp161.27721826272244, and unchanged physical controls in that port. The source weighted factory and root cell module still have the original hashes `740e672edee58cff7a15f89d75e181577dd439c1c62777c57d0d0ab1af32141e` and `d074799099e27401456449343c8f490ec60cdec7eb0d02758f024f541d409575`.

Numerical re-evaluation uses the retained `computations/closure_rational_cut_trace.mjs` and `closure_rational_tail_model.mjs`:

```sh
node computations/closure_rational_cut_trace.mjs --port computations/alternative-neck-provider-smallcut30-port32-r2048.json --out /tmp/rational-m46-s256.json --source-topic ../visible-flexible-closed-surface --modes 46 --steps 256 --far 176,192
```

Restore the pinned source scripts and root cells before that command; the source-origin sidecar is `{"source_revision":"869436630c99aa5a68afb55bd8877c826034d117"}`, as in the [existing source recovery recipe](2026-12-06-199e704e-full-tangent-prepare.md). The original reader SHA256 is `4b48afa045bef00e3fbcc46151869f9c95594e2673014384827849dad6da520a`; removing only the later `peakRSSKiB:process.resourceUsage().maxRSS,` report line from the current reader reproduces that hash exactly. The old s256 adapter identity is `bd95d50be51fa302993bf2e45dd372b74d465ee9762e74b73d6cc8a1eff93eb8`; current bounded-cache and source-constant metadata have separate identities. Thus a current re-evaluation is not relabelled as the old execution or claimed to reproduce its whole metadata bytes. No repeat numerical run was required for this retirement.

For exact historical output, use `git show c8d33c8114555da8ac2f56104a53eb20aaebfa70:topics/visible-flex-larger-amplitude/notes/2026-11-12-closure-rational-trace-m46-s256.json > /tmp/rational-original-s256.json` and check the original count/hash. The completed s512 output is separately retired below, with its true R17 input constants retained. All proofs, original scientific parameters and nonlinear warm-start states remain; the completed R17 ledger is retired with the separate receipt below. This storage change pays no new tail matching or closed-surface condition.

### Completed s512 output and unchanged R17 inputs

The full s512 report was read. Its one completed block has all46 even modes2…92 at far192 with512 RK4 steps per profile. Its finite/radial-error scope is unchanged. Current compact bytes:22589 including LF, Git `89e6fe61a8ded83cfc13aef24c3decc6e99ff226`, SHA256 `d4fba43cb2cdf51a6df70801c7001f03d393ad8f81f15c63491a22ba9d8093f6`. The original R17 ledger hashed the same parsed report with two-space indentation:36919B/LF, SHA256 `a0a1382c42773fce3f38517b1d139369d3843006a518c2aeb984068022b493c7`. Direct reserialization verifies that exact identity; these two byte forms must not be conflated.

The retained [fixed input](../computations/closure-rational-r17-source-input.json),784B, SHA256 `bf40cdba90b6296b7618fb20b9fc3e2016a982cbca08e908d2831f45c2f81c93`, contains precisely the original definition, start160, epsilonScale, rCuff and frozenWarpAlpha consumed by the unchanged R17 kernel. All numeric fields compare bit for bit to the report. No sampled mode rows, endpoint diagnostics or generated grids were copied. All36 comparisons therefore have the same mathematical inputs; this storage change is not a new numerical run.

Re-evaluate the completed linear report with the same port/source recipe above, replacing the budget by `--steps 512 --far 192` and using a temporary output path. Its original adapter SHA256 is `426901f780fbdbf5c24046c97f29aeea3ef38bf11f9166545cf62ac3428c14bc`, Git `0b56a731b670c0fcd44668418c822889cbc875f7` at math-research commit `c776c7a60accca37fb75761c726b80a6f81e9256`; original reader/source hashes and all independent port parameters are preserved above. Exact compact output is recovered from the immutable s512 link, or git-show the same c8d33 commit and original topic path. Parsed JSON with indent2 and LF recovers the historical pretty bytes. No incomplete nonlinear state or true model parameter is retired.

### Completed R17 constant ledger

The entire derived R17 ledger and its unchanged6148B Python kernel were read: all36 exact integer/fraction comparisons completed PASS. Only this3145B/LF output is retired, Git `60e54ff243810155df35a6b6eeb82e622ec88329`, SHA256 `870fd921e11b268b3afc3a719dabfb367a75d838e0d7541eb81f4c0cd3b7081c`. The immutable ledger link above or git-show of that commit and original path recovers its exact compact bytes. The retained kernel SHA256 remains `8d5afd42d549a16c3d64182b8a6036234c9f61714fb4621624554254d6354dbc`; its original physical input and full proof/constants remain above and in R17. Replay R17's documented command using the784B independent fixed input and temporary output. All mathematical comparisons/values are unchanged; the source filename/hash metadata differs from the historical36919B report, so whole-output byte identity is not claimed for that replay. No numerical solve was repeated. The original ledger explicitly leaves the scaled far192/256-to-N4096 bridge, shallow matching, complete body and reach unpaid; those obligations remain.
