# Request140：R305 算子、同现场完整末态责任与实际137入口修复

类别：独立实现与公开 Actions 执行接口；尚无 request140 数值结果。日期：2026-11-15。

## 1. 本次具体工作及真实动机

本次重新从 actual91 可恢复的 failed73 原状态建立 live 原 worker，真实形成一次完整 fresh64 J／R273，然后启动独立 persistent128 owner。owner 保留原 stop root、完整 226 状态、当前 128 残差、原 32 方向上限、每方向 10 档与原严格规范化无穷范数下降。实际末态在清理前供新的 R305 stage 算子、完整 112 边界响应、338 行混合端点读数及独立物理程序 audit 消费。

[R308](../results/R308-actual133-persistent128-shooting-tolerance-and-identical-fresh-replay.md) 已记录 actual133 从原初猜一次 alpha1 达到 shooting tolerance，并完成全行／全226独立 replay。那份 raw 现场已经按第15条删除，140 不从它的 SHA 恢复状态，也不预写重复成功。

[R313](../results/R313-actual137-pre-owner-dispatch-failure-and-explicit140-repair.md) 记录 actual137：fresh64／R273 与两 packet 完成，但 guard 子进程 status1、无 guard 回执、无 owner 科学摘要。固定源码确定其入口错误：guard 的命令尾含 `--owner-child`，旧 membership 分派错误选择外层 owner 分支。原日志未直接保存该异常正文；140 明确修复此分派和 stderr 传输。137 冻结源及实际记录均不修改。

stage 数学实现使用已发表 [R305](../results/R305-literal-gram-root-contraction-and-nominal-factor-defects.md) 新算子及其[完整源接口](2026-11-15-R305-contracted-finite-trace-operator-interface.md)。准确实收缩恒等式与有限 nominal Cholesky 的缺陷导数分开；不声称旧逐 dL 图的逐 word 等价，不默置名义缺陷的导数，不假设 `C=F_e`。边界／物理组件仍用原 R302 数学源，新的 stage 来源由独立 schema 明示。

## 2. 文件、身份和发表范围

[Original interface specification, lines 16–38](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request140-R305-operator-same-job-final128-interface.md?plain=1#L16-L38).

## 3. 输入与原 source closure

[Original interface specification, lines 40–66](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request140-R305-operator-same-job-final128-interface.md?plain=1#L40-L66).

## 4. 准确原 owner、当前状态及清理前 handoff

[Original interface specification, lines 68–78](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request140-R305-operator-same-job-final128-interface.md?plain=1#L68-L78).

## 5. 137 入口缺陷的最小明确修正

137 外层实际命令含 `--wall-guard-seconds ... --command python helper --owner-child ...`。旧代码的 `if '--owner-child' in sys.argv` 错把命令尾识别为自身入口。140 用：

```python
entry = sys.argv[1] if len(sys.argv) > 1 else None
if entry == "--wall-guard-seconds":
    return source_scope("owner")["wall_guard_main"]()
if entry == "--owner-child":
    sys.argv.pop(1)
    return source_scope("owner")["main"]()
```

另外两个入口 `--budget-read`、`--fresh-child` 也只认首位置。这是参数解析修复，没有执行本地 fixture 或把它当数学验收门。

guard／owner 的 stderr 单独写入本工作根 `owner-child.stderr.log`，stdout 仍走原约定 marker。无论 `spawnSync` 正常返回或抛错，新 bridge 的 finally 都先关闭 stderr 文件并形成原 bytes／SHA。若其是可无损往返的 UTF-8，且完整 JSON event 编码不超过80000 B，则 **逐字正文**通过 `persistent128_owned_child_stderr` 输出；bridge summary 只保收据与完整性标志，避免正文重复挤占有界报告。

若 stderr 非 UTF-8、文件过大或编码后的单 event 过大，保完整文件身份、明确原因及 `complete_text_in_compute_log=false`；不分块绕过限制，也不声称已传完整正文。probe 的只读传输投影把 bridge 的 `transport_complete` 纳入原 exit70 路径。这属于传输状态，不解释成原数学拒绝。新 helper 未捕获的普通 Exception 同时发 marker 下的 entry/error/traceback，再由 Python 保原 stderr traceback；不会把原失败换成成功。

## 6. R305 新 stage 与后三组件的范围

组件|请求与依赖|真完成责任|仍不宣称
-|-|-|-
stages|同一实际128末态，576段 × 224列，完整226输出|原有限root分支、独立literal Gram、几何响应及两个mean；各段全列|旧逐dL word等价、IEEE roundmap导数、方向误差界
boundary|完整新stage矩阵与当前cut forcing|全577节点、112输入列、完整cut/stage/far行及sigma读回|严格实非共振、native/fullDN接受
endpoint|同态完整boundary图和physical packet|完整338×112的已声明混合读数|全338解析导数或已经得到原完整H响应
audit|同态128节点及全部原默认audit查询，独立于前三者完成|原C-based physical jet／metric程序的真实全量执行及原字段|连续ODE、无限尾、全局metric／strong C2证明

新 stage schema 是 `native-persistent128-shared-angular-contracted-trace-stage-maps-v1`。从同一真实 root tape 缓存角量 partials及名义 Cholesky，方向使用 R305 收缩作用；完整独立 literal Gram、所有113 root坐标、完整226／mean／port及原成功／fallback分支保留。默认 `reference-columns=none`，不额外重复昂贵旧参考列。

在准确实算术里可用 R305 恒等式；有限nominal因子和三角解有残差时，新数值路径与逐 dL 链不同。相关 flag 恒保 `C_assumed_F_e=false`、`old_dL_graph_word_equality_claimed=false`、`nominal_factor_residual_derivatives_proved_zero=false`、`direction_error_bound_supplied=false`。

boundary 源 `c218f12850e513cc58151e679c26de038f37b105dd187696e6f785ec4667fe96`、physical header `4b0569a245147e346149d462d974a80cac853bcf9d5abf13700b743acd33af35`、physical C++ `a0904ea0ea632da9e9c58f7b75b5ce2440a89e7b54916f44bfc84a27905b8415` 原字节保留。新 wrapper 明确接受新stage来源，不能将新矩阵标签伪改为旧R302 stage来源。

338行保持既定混合定义：第一112与 meanSlope 用当前原有限trace的 RHS 微分；second／meanSecond／height 仍沿原cut物理程序的对称差分读数。physical 局部微分仍使用冻结 R283 的逐 dL 图。因此，即使所有组件返回 complete，也不能把整个338图描述成一个已严格证明的一致解析 Jacobian。

顶层分别保 `complete_stage_maps`、`complete_boundary112_response`、`complete_mixed_endpoint338x112_readout`、`complete_original_C_based_physical_program_audit`；`native_accepted`、`fullDN_accepted` 始终 false。没有自动把组件 complete 塞回原64 worker、FD或 fullDN接受缓存。

## 7. 全局期限、组件总额与真正 science cap

新 parent 在 source factory／fresh64 J／R273 **之前**设置 Python `time.monotonic_ns` 绝对期限，全子树继承。Node 通过同一 Python 的只读 `--budget-read` 得到真实剩余时长；不假设 Node/Python 时钟原点一致。两ready与原91运输是workflow准备步骤；fresh科学开始后的全部绑定、packet导出、编译和数值工作在同一科学deadline内。

资源|明确请求
-|-:
整个科学子树，从fresh开始|19200 s
末清理／有界读回预留|120 s
owner，含原独立replay|6000 s
owner内独立replay预留|1200 s
stages 主科学cap|8000 s
boundary 主科学cap|600 s
endpoint 主科学cap|600 s
audit 主科学cap|1800 s
请求 threads|4
science step／整个job|330／350 min

组件附加分配为 stages345、boundary720、endpoint345、audit345秒；包含实际编译、子进程grace和组件清理读回。boundary 含两次编译及forcing。它们是分配上限，不能承诺编译或科学会结束。新 wrapper 的 `--seconds` 明确是组件**总**时间；`--scientific-seconds-cap` 另限制主 C++ 科学，`--absolute-deadline-monotonic` 再与父期限相交。内层还预留30秒读回，并从主科学余量中扣15秒child grace。

每次实际启动前取当前余量，非audit组件先扣 audit 的1800+345预留及自身附加额，再将主cap截到实际可付值；阶段绝对期限不越过 global−outercleanup−auditreserve。编译从同一组件时间中真实扣减，绝不在编译完成后再重新获得完整总额。

完整stage未产生时boundary不启动；完整boundary未产生时endpoint不启动。这是所需数学输入真实存在的条件，不是另设模型接受门。独立audit继续按自己的预留尝试，不以stage或boundary通过为门。任何阶段无余量则明确 not_started／resource_partial。

owner开始前也按真实剩余时间截6000及其replay预留，先保独立audit。整fresh parent的guard覆盖尚未到bridge的前置工作：总科学截止后最多用120预留中的60秒退出，留下另一60秒给读回。全部后代继承原rules runner进程组，停止只针对记录的PID+starttime相同后代。RulesChanged 按原runner停止整个科学子树，不把规范变化改成模型失败。

实际成本只作预算背景：[R303](../results/R303-actual122-partial-finite-root-directions-and-controlled-stop.md) 中 original 单方向3600秒仅488段，refined3294秒仅187段；二者均未得完整norm。R308中真实owner耗时2432.320432099秒、完整entry3342.529520208秒。不同实现、硬件／线程与root策略不可据此预测本次加速或保证576×224完整完成。

## 8. 日志、schema、partial与清理

新 helper 用原 watcher 已认识的 `NATIVE_PERSISTENT128 ` marker，并附 `lifecycle_schema=native-operator-final128-same-job-lifecycle-v1`。每个实际组件start／return及汇总先打印，再进入最终有界summary；这修正旧137独立marker无法被该watcher转发的问题。`persistent128_bridge_returned` 等原事件名保留，因为冻结probe确实按它选择实际返回对象。

主要新schema：

对象|schema
-|-
request|`public-native-persistent128-contracted-trace-final-components-request-v1`
fresh procedure|`native-persistent128-contracted-trace-same-job-final-components-procedure-v1`
live precleanup record|`native-persistent128-contracted-trace-precleanup-components-v1`
bridge return|`native-persistent128-contracted-trace-precleanup-owner-return-v1`
component launcher|`native-persistent128-contracted-trace-final-components-launch-v1`
budget metadata|`native-operator-final128-current-global-resource-plan-v1`

完整组件summary和raw只暂存同job供依赖者读取；父报告拷贝原科学聚合与未完成stage／step／column／query后缀。完整逐stage／逐列详情若不进入有界聚合，另保其count与canonical bytes／SHA，不能声称被删除的全部详情已永久保存。

owner与probe保原90000 B有界summary。超限fallback、缺科学summary或stderr／bridge传输不完整都明确 `summary_complete=false`、`transport_complete=false`、exit70；不会由 `procedure_complete` 冒充科学成功。普通数学失败、编译／IPC错误、资源partial和规则变化分别记录。若全局强制结束使末条范围记录来不及返回，只说未获得准确后缀，不猜具体未访问stage。

本次组件临时根 `$VISIBLE_OUT/operator-final128-owned-work`，原91只读目录恢复只限自己的same-uid真实目录、绝不跟随symlink。workflow always 在受控子树退出后清理本次三根。无upload-artifact、Release、raw Git、可重算packet重归档或保存成功锚。未来如果需要重现，必须从原91与两ready及同源码重新计算整个所需前缀；不能用已删末态的hash继续。

## 9. 可直接执行的唯一公开接线

workflow `.github/workflows/visible-larger-public-native-operator-final128.yml` 只由 `topics/visible-flex-larger-amplitude/computations/public-native-operator-final128-request.json` 在main变更触发。独立并发组 `visible-larger-public-native-operator-final128`，`cancel-in-progress=false`；不取消或改137。

实际运行命令由request原字段生成，其核心为：

```bash
python -u geometry_20261115_native_operator_final128_same_job.py \
  --total-seconds 19200 --readback-cleanup-reserve-seconds 120 \
  --final-stages-seconds 8000 --final-boundary-seconds 600 \
  --final-endpoint-seconds 600 --final-audit-seconds 1800 \
  --seconds 6000 --threads 4 --fresh-replay-reserve-seconds 1200 \
  --matched-trace none --final-stage-columns 0 \
  --original91-directory "$VISIBLE_PARENT91" \
  --source-topic "$VISIBLE_SOURCE_TOPIC" --out "$VISIBLE_OUT/native-work"
```

原 `root_20261114_current576_rules_runner.py` SHA `3b8b6dd5eb5df373ffa14525f02e1a0376bafc2da91ce564631f771752e2afde` 原文不改。启动时把已读root `21bd547f56590b7f2dd279d0297efb289a9b2783`／topic `bff8aea253a9e6a7a4fac28d810ac454c5499fec` 的实际checkout文本明确更新到其内存BASELINES，原2700秒真实pull／rebase／diff／规则变更停止保留。独立规则镜像不改触发SHA的science checkout。token只供外层原规则同步与准备运输，science child删掉 `GH_TOKEN`、`GITHUB_TOKEN`、`MR_TOKEN`。

Python3.12.14、Node24.22.1、NumPy2.3.5、SciPy1.17.0和原原生配置保持。C++真正编译只在Actions：新stage命令明确 `g++ -std=gnu++17 -O3 -fopenmp -frounding-math -ffp-contract=off -fno-fast-math ... -lquadmath`；本地没有编译、科学import或数值fixture。

独立 report job `if:always()`，通过GITHUB_OUTPUT接≤90000 B原JSON，按实际 bytes／SHA核对后打印 `BEGIN_VISIBLE140_SCALAR_SUMMARY`／`END_VISIBLE140_SCALAR_SUMMARY`。只有report绿色而compute失败时仍显示真实compute结果；缺summary时打印missing状态，不补数值或成功。

## 10. 已做静态工作与尚未执行范围

本地仅完成52个source原bytes／SHA、28个Python源AST、新bridge的 Node `--check`、完整YAML解析、12个shell block的 `bash -n` 与8个Python heredoc的AST。两内存源精确逆变换及派生文本身份另作静态记录；没有执行任何producer、owner、binder数学路径、JVP、QR、norm或C++编译。source-only记录与完整diff均可从源重得，不作为独立数学验收或派发前置门。

request140尚无run/sourcecommit、真实编译、数值输出、末态或接受结论；这些只能由实际公开Actions读回登记。本接口把已付原输入／源码、将执行的完整范围及明确资源partial分开，不预选未来成功场。
