# 第145轮：原 warm 下的当前全576 R273 修正、完整112高度路径与原全场责任

本接口登记独立可运行源码、明确输入及一次有界实验。尚无第145轮运行号、当前场、方向、接受步或最终物理结果。全部科学执行只发生于本公开库 Actions；本次编写时终端不可用，未运行 Python AST、Node 命令、编译器或任何数值函数。已经完成的检查是完整源文本、JSON、哈希、精确 diff，以及 hook 文本去除静态模块包装后的 V8 语法解析；该解析没有调用 hook、worker 或构造器。

## 1. 实际问题与本次改动边界

R315 的实际124保留了原冷启动、原 tangent warm 和局部图修正。在真实零请求成功之后，13个已完整返回的正高度请求均在其原十个 nonlinear trial 被 D/S/A guard 拒绝；位置同为 stage0、rawCell0、rawSegment8。各正请求的当前完整 withJ 基点已经返回，因此失败不能概括为“基点没有算出”。第15号请求被规则同步发现的新 README 中断，不能补成另一个数学拒绝。

本轮保持实际124的六个设计系数、lambda=.001、原四输入、两 ready、原78来源及原 warm 路径。只把原 nonlinear loop 内唯一的局部图 correction 调用换为当前完整系统的 R273 候选。每次候选使用本次 H、本次 states、本次已经实际返回的576个 J、原 residual/cut/far/scales。不存在旧 H、旧 J、actual28/57/61/73 或124 checkpoint 的缓存复用。

这是修正策略的独立实验。原 root/RHS/flow/withJ/noJ 的 binary64 实现没有改为128；也没有把原 stage J 改称有限迭代轨迹的准确微分。R283/R305/R314 的其他微分或后验责任不在本轮自动支付。

为避免重复已见的13次缩高度拒绝，本轮保留零→正的路径，但在**第一个身份绑定的正高度原数学拒绝**后停止，不再减半高度重试。该停止规则限制本次实验的访问范围，不替换 native 内部十档试步或其接受条件。

## 2. 真实参数来源与全部输入

recipe 只保存真实来源的参数，不冒原 status、接受场或 native parent。它使用 actual119 第3批末点：

$$
(p_1,p_2,p_3,\theta_1,\theta_2,\theta_3)
=(0.41654476801167684,\ 0.23884336093393582,\ 0.5270922473095916,\
-0.13437878055563054,\ -0.005765450212224129,\ 0.4141025261683763).
$$

来源 run 43693462669，source 6fffce1f36e876f3b08a1c73198a7fde259d94d6；原 status SHA 10c31f1da398f537f1c9dfb19a162bb6aadb30e7e57fddafffebf7a9a60c08e4，原紧凑摘要73546 B / 4ec08e23ea41bc3f443f04f613270163c9e8624d8b4172ab2a35f998b75acf5a。仅采用其 literal 六系数，前三个 active、后三个固定。lambda=.001 是显式实验参数。低三阈值没有被加入该非零全场入口的前置门。

四数学输入从公开历史提交 8bd267107cc8710d371f3b62c02986655ac965b0 的原 blob 恢复到 RUNNER_TEMP，逐 size/SHA 绑定：

输入|完整字节数|SHA256
-|-:|-
accepted / 原 free3 stage00|2614352|b4d2b98abc1da2dd149ca28e83ea17963a0d2a50b3c454baabc92f6229b412ff
prepared / 原 prepare112|4220043|0f94dd88b4ad43a58694e25c8dded46cddcf96939abae1dc21416adb50042714
tail anchor / 原零响应初猜资料|6815|e788a28deca2720f1b530c0f60a9301578cc83398b8fbf8aa451df25f320ba51
原 T112 config|2161|01930f3bcb365d77f7e7959b021b95e7c38a3f5c8d05671747ec6359349454c5

完整公开相对路径写在 request.inputs；没有通过已删 raw 的 SHA 伪造恢复。旧零响应 J 只承担原初猜职责。新 H_star 必须由新的完整 preflight、实际物理场及原 true_height 形成，不能从R315引用的几个 H 分量拼成目标。

同一历史提交还恢复原两个 geometry ready：

- ledger ready：109004 B / 563a99973230a7f15d1c1ba8537edae34bc02158a0cfff90160d37f57e3ab2f6，Git blob 4fa8a8a7ae5d482cd0eaf35790db85201bbac4a3。
- stored ready：29774 B / c1c44f2384845c25d2dcb0ec7127934fa46b54aa74613efcd6f9f6bcf0eb541d，Git blob b6c44fe237750f13c8b10366f15525b481a74e09。

它们通过原有 VISIBLE_FLEX_FROZEN_LEDGER_READY、VISIBLE_FLEX_FROZEN_STORED_READY 槽位消费，是几何输入，不是本轮已经接受的非零尾场。原78来源恢复器保持11399783...的实际脚本和其完整 source-dependencies；不读取 HEAD 中已删除的历史 ready。

## 3. 八个新运行源与明确基线

新 client 是原 exact_20261114_true_tail_client.py（1cdf0e14...）的子类，保留原 constructor、ready/capacity 校验、协议、cache、solve 和 close。它只为原 Node 命令增加一个 --import hook，配置里不写 initialCheckpoint，也不导入任何已成功或失败的状态。

新 system、QR、hook 的基线是先前公开的 current576 live 实现。旧 live 的“completed61 literal seed”前提被移除，替换为**未导入状态的实际 worker session**；没有把旧成功锚条件放宽成假通过。

新源|准确文本基线|基线 SHA256|基线 Git blob
-|-|-|-
`exact_20261115_original_r273_current576_system.py`|`exact_20261114_live_current576_damped_system.py`|`9346c0a7e7c7f562d20b02126b82c8819c687a7575aea38258e9796cabb8db4a`|`1758fe3199fc0430884a51e7af037d39370f9dfb`
`exact_20261115_original_r273_current576_chain_qr.py`|`exact_20261114_live_current576_damped_chain_qr.py`|`ee174e8283f3b5454a8b3dbe751dbd4f41f4f0dba1bd9d240b627bd2748f889f`|`975c04053ef4e6dfc3208315bc98a6dca5841405`
`geometry_20261115_original_r273_tail_client_hook.mjs`|`geometry_20261114_current576_live_tail_client_hook.mjs`|`7e83b398fe0f8a8801700d50c640b1e97bc185ec07627468f94fc54de61a58f5`|`6d65ee892bfd211056635c16ae105a53da8ea52b`
`geometry_20261115_original_r273_tail_client.py`|`geometry_20261114_current576_live_tail_client.py`|`c9f3377748480d4905a32f7f858e2b9a5bcb8a697b7b7806ffc409e635ed1189`|`12b2c13d24fd0391eb62fb5fdf20969f6a564e3e`
`geometry_20261115_original_r273_height_path.py`|`geometry_20261115_original_tail_height_path.py`|`e830a1679908cdc0cdd8c1ecd5663bbf6b82b24a3d52e44cf678aedc227eee48`|`2af3d9c7bc801a1c2d0371e082005bc4504d16bf`
`geometry_20261115_six_control_r273_height_full112.py`|`geometry_20261115_six_control_height_continuation_full112.py`|`557f3aab83116c1d8eef83e4c83306e8058749ccdb56b2ec8808effd2e16bf21`|`63daafb270571dae55e1020cd7d06cc87675f71c`

后两基线位于实际124提交 b1df8ec306e596256a317df925464af6acaa31c6。前四基线这次从公开原文件读取后，与既有保存的全文逐字相同；表列 Git blob 给出内容身份。全部文件位于 topics/visible-flex-larger-amplitude/computations/。

新 request 保留原124的全部103来源锁定，另加四个已公开依赖：

- `exact_20261114_native_damped_chain_qr.py`：`9b951f9525966d243c602b304dc77d48c554afa2cc003eb65665f46f8db0ad33`。
- `exact_20261114_native_allrows_dyadic_residual.py`：`0bc8f9782077bbae2fd4f10c4f085c00356caf5005d331b18fc4f4d949da378f`。
- `geometry_20261114_native_captured_band_correction.py`：`b39e9dd9068970436467ce026d38b8e12e65722376a75a49cad4bb1ab1ec8390`。
- `exact_20261114_seeded_zero_tail_client.py`：`a8de071c0667b342dfc7a2731c9a47ce3d071e03496875637f80424864114776`。

再加本轮八运行源，共115 pins。原124/120入口、wrapper、reader和旧22e publisher仅保来源，不作为本轮执行入口；原 R273 9b95... 与 exact kernel 0bc8... 真正被当前新 QR 子进程加载。

已完成纯文本比对：

- system 从 def _json 到文件末，逆转 exact-context 类名后整段逐字等于原9346。完整 J 分块读取、全部输入导出、整数原行 context 和 worst witness 的实现没有改式。
- QR 完整 diff 只改系统类名/来源、schema 和临时保存标签；因子类仍逐 SHA 加载9b95，原完整 exact readback 调用0bc8。没有重写 factor、normal equation、秩截断或省略原行。
- full112 entry 从 def temporary_paths 到 def main 之前整段逐字等于实际124入口。完整 prepare、profile、actual boundary FD、SharedNativeClient、original_full_solve 均在该段内。
- 新 path 保原 request/response/source/trace/trial 绑定及数学错误分类，只改新 client 身份和首次正请求拒绝后的路径策略。
- 以上是源文本身份，不冒本地 AST 或数值等价测试。

## 4. hook 精确改动与原 warm 保全

[Original interface specification, lines 80–99](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request145-current-R273-original-warm-full112-interface.md?plain=1#L80-L99).

## 5. 每次 correction 的完整当前系统

每次只有原 withJ 已返回后才能 capture。保存格式例如：

    science/full-DN/true-tail-original-r273/
      call-0001/request.json
      call-0001/current-corrections.jsonl
      call-0001/iteration-000/snapshot/
      call-0001/iteration-000/qr/
      call-0001/iteration-000/returned-correction.json

示例编号只说明格式，不预定实际 call 或 iteration 数量。实际缺失或中断目录按原件读回。

snapshot 三个 schema 分别为：

- original-r273-current-native576-withJ-snapshot-result-v1；
- original-r273-current-native576-withJ-snapshot-context-v1；
- original-r273-current-native576-withJ-snapshot-arrays-v1。

十个原 Float64 little-endian/C-order 数组保完整 bytes、每chunk SHA、总 raw SHA 和 shape：

数组|shape
-|-
base-states|577×224
stage-residuals|576×224
stage-out|576×224
original-scales|1×577
cut-residual、end-residual|各1×112
original-far-graph、physical-height、cut-target|各1×112
stage-jacobians|576×224×224

J 保原每4 stage一chunk。rawNode 是实际九项 [0,72,144,216,288,360,432,504,576]，不能混同577状态节点。完整原 cells、profile breakpoints、portRatio/mu、graphs/gains/far、config/source都绑定；每段已返回的 meanHeight/minA/minD另作原值 metadata，允许原 nonfinite 分类元数据，不给 minA/minD增加 finite 门。

capture 不另调 RHS/J/ODE。cut residual 是本次 states[0]−target 的原 binary64表达；不假定初值严格zero cut，也不将cut或far方向投影。每个请求内 H/target/scales/far身份不变，每次 iteration 的完整 states/J/r仍从实际本轮取得。

输入 binding schema 是 original-r273-current-native576-complete-linear-system-binding-v1。它明确区分 snapshot receipt、session origin、current request、native_call、iteration、sequence、当前 state SHA和新矩阵身份。身份 metadata含本次来源，不能仅凭两个模型metadata SHA不同推断数值矩阵不同，反之也不以旧schema套新当前点。

## 6. R273 原方程、罚项与诊断范围

变量是全577个节点的224形状分量，节点顺序不重排。原线性行是：

$$
r_{\rm cut}+\delta Q_0,\qquad
r_n+J_n\delta x_{n+1}-\delta x_n\quad(0\le n<576),\qquad
r_{\rm far}+\delta\Pi_{576}-G_{\rm far}\delta Q_{576}.
$$

stage n 的入口是 node n+1，出口为 node n。原 row scales依次用 sigma0、sigma_n、sigma576，共129248行；原577个正scale全部保留。

R273沿原sigma列坐标 z_n=delta x_n/sigma_n，对完整行的原scale加权二范数和全部577个节点的 eta²‖z_n‖² 求同一个已冻结 square-root 候选。eta CLI明确为字符串1，不是自动扫描或隐藏新 ridge。它改变修正策略，不改最终残差方程或native tolerance。

原9b95完整动态因子类、577因子/全部纯常数、原边界形成值与factor-index均产生；原完整129248行整数/dyadic readback、formed-model/gradient等诊断也保留。它们是当前保存有限矩阵及保存有限delta的报告，不等于非线性重新evaluate的残差，不是原native接受门。原科学不调用 normal-matrix/Riccati inverse，也不通过秩截断省掉弱方向。

输出 schema：

- complete-native-original-r273-current576-damped-square-root-direction-v1；
- complete-native-original-r273-current576-damped-direction-v1；
- complete-native-original-r273-current576-damped-direction-arrays-v1。

child stdout/stderr只进每iteration的独立文件，不写原worker JSON协议。child完整退出后，hook验证该点result/binding/manifest、完整577×224 delta/negative-zero sidecar和checkpoint身份，再还给原loop；factor/exact/L2报告不决定是否接受。returned_maxChartCondition=null 明示本新候选不计算旧图 chartCondition；不将其填0或假称原局部图已良态。

## 7. 原十试步、路径及full112最终责任

[Original interface specification, lines 162–181](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request145-current-R273-original-warm-full112-interface.md?plain=1#L162-L181).

## 8. 预算、完整临时产物与清理边界

[Original interface specification, lines 183–193](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request145-current-R273-original-warm-full112-interface.md?plain=1#L183-L193).

## 9. 原值读回、失败传输与90KB边界

[Original interface specification, lines 195–209](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request145-current-R273-original-warm-full112-interface.md?plain=1#L195-L209).

## 10. 实际CLI与工作流

科学wrapper：

    python -u root_20261115_six_control_r273_height_run.py \
      --request public-six-control-r273-height-request.json \
      --recipe actual119-batch3-r273145-lambda0p001-recipe.json \
      --inputs-directory "$VISIBLE_MATH_INPUTS" \
      --source-topic "$VISIBLE_SOURCE_TOPIC" \
      --out "$VISIBLE_BASE/execution"

其科学entry收到四个恢复input、明确新client及SHA、原source-root、jac_workers2/max_nodes1200/material_angles4096/physical_angles4096/node_heap6144/outer_iterations8。eta/exact-workers/factor-bytes由request里的明确R273参数传入子进程env，没有环境里未声明的科学默认实验。

新workflow是 .github/workflows/visible-larger-public-six-control-r273-height.yml，仅新request路径触发，独立concurrency、cancel-in-progress=false。原124/128/140不被取消或修改。Python3.12.14、Node24.22.1、NumPy2.3.5、SciPy1.17.0、python-flint0.9.0、所有action commit沿实际124锁定。

原3b8b6dd5... rules runner保每2700秒真实独立镜像pull/rebase及规则变更stop；其BASELINES只用本次checkout经Gitblob校验的完整README bytes显式覆盖。根预读pin21bd547f、课题bff8aea；H须≤10000B且恰一条规则同步记录。Git设置保merge.stat=false。science checkout不被规则镜像改写，token只进process环境/gitCLI。本次源码通过小文本集成保存对象不等于又发生一次真实pull。

工作流Actions开头进行115来源SHA/Python AST和新hook Node语法检查，它们仅验证输入程序是否可读可执行，不额外设置数学接受门。本次本地只完成源文本检查；不声称这些Actions步骤已经执行。没有fixture或人工审批等待。

## 11. 冻结文件清单

[Original interface specification, lines 230–249](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request145-current-R273-original-warm-full112-interface.md?plain=1#L230-L249).

