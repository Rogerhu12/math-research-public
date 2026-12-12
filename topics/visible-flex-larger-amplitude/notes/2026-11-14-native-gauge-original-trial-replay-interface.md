# 保存的节点 G 方向回到原十试步：独立消费接口

2026-11-14。本接口消费新节点 G producer 已经恢复为原 Q/Pi 坐标的完整方向，再取原 577 节点限制，使用原 native 的十档线搜索。它不导入或实例化 RawCell0GaugeSystem，不重新形成 G、Jacobian 或线性方向，不把新 producer 的输出冒称原 30a467… 逐步 producer 的产物。是否调度试步由真实方向结果决定；接口存在不表示方向已经准确、试步已经运行或 native 已接受。

## 1. 冻结文件与身份

[Original interface specification, lines 6–26](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-native-gauge-original-trial-replay-interface.md?plain=1#L6-L26).

## 2. 三个不同对象分别绑定

[Original interface specification, lines 28–36](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-native-gauge-original-trial-replay-interface.md?plain=1#L28-L36).

### 2.1 实际 G 产物格式

完整结果为压缩文件 result.json.gz，schema：

~~~text
native-gauge-original1372-equilibrated-band-correction-v1
~~~

summary.json 只是小摘要。CLI 的 direction-result-sha256 必须是 summary.full_result.sha256，即 **result.json.gz 压缩文件的实际 SHA256**，不能用 summary.json 的 SHA，也不能用解压后的 JSON 文本 SHA。

输出清单 schema 为 native-gauge-original1372-output-arrays-v1。方向结果的四个字段仍为 step_delta、step_direction_checkpoint、restricted_old_node_delta、restricted_direction_checkpoint，但完整/限制 checkpoint 的 schema 分别为：

~~~text
complete-original1372-direction-from-saved-node-gauge-v1
complete-original577-restriction-of-gauge1372-direction-v1
~~~

两者的原输入键是 original_input_binding，不是旧 producer 的 input_binding；全部坐标明确 actual_coordinates_are_original_Q_Pi=true。新完整方向有 1373×224 项，原节点限制有 577×224 项。每行的 negative_zero_columns 参与精确 raw 字节恢复。

G binding 为 gauge-matrix-binding.json.gz，schema：

~~~text
native-original1372-saved-height-slope-gauge-binding-v1
~~~

它另绑定 node-gauge-anchors.json.gz、alpha/beta/eta 原始数组、869 个已形成的变化块、完整 1372 块虚拟流、显式 cut 行乘子、原 H/far/sigma/残差及 actual 41 来源。869 个变化块包含新段 868 的混合接口；其后 503 个段使用原矩阵块。这里没有将“G 在节点 869 后为恒等”误写成“段 868 不变”。

### 2.2 Python 的完整绑定

[Original interface specification, lines 65–79](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-native-gauge-original-trial-replay-interface.md?plain=1#L65-L79).

### 2.3 Node 再核范围

首次实际请求前，Node 再核源/结果/清单、G binding、anchors、保存系数、原输入及 full/restricted 方向的完整字节关系。完整 formed 文件通过流式读取核 SHA，避免将约 349 MB 变化块一次放入内存。

Node 不导入 G 模块，不重新形成矩阵。对内部数值只进行已有输入恢复、位模式与身份核验；真正原非线性试步仍由原 native evaluate 完成。新 source pin、输出 schema、完整方向身份都独立记录，未套用旧 30a467… 结果身份。

## 3. 原基态、缓存与原十试步

沿 17/19/21/22/23 的同一完整非零 H 历史链，基态仍为 actual 23/28 的原 577×224 状态，raw SHA：

~~~text
6b01b385de34af22094bc47fd7c8c2c2da9ac6d07bc40b5ce6362fea241218b8
~~~

原 sigma raw SHA：

~~~text
ecbfd55d5f1dde8f8918818a257f9f2b7638344395d253d7c0844ff407abfecc
~~~

首次基态 norm/minA/minD 明确复用 actual 28 完整 withJac 缓存；原 norm 为 0.04177307820740199。本入口没有新算该基态，也没有重新计算原 correction。记录 new_baseline_evaluations=0、new_J_evaluations=0、new_corrections=0；第 0 个 progress 行不能冒称新 withJac 回执。

与原 engine 的稳定图/恢复处理之后的 runtime core 相比，仍只有三处精确可逆变换：

1. 第一次原 evaluate(states,target,true,scales) 读取已绑定缓存。
2. 第一次原 correction(ev,states,target) 读取保存的原 577 节点方向。
3. 在原十档循环之后插入保存与计划停止观察器。

原十档正文 SHA 不变：

~~~text
603924d1d9c038596d41850b28bb80a9e70d69ccc882af518bfba4bb83444f99
~~~

完整保留原 lambda=2**(-k)、k=0,…,9；原 states+lambda*delta；原 evaluate(trial,target,false,scales)；原 D/S/A 与全部 root/域约束；原 trialDiagnostic；原严格 test.norm<ev.norm；原 accepted recovery progress。没有增加缩步档、Armijo、容差或改变原验收函数。

完整原 no-J trial 使用旧 576 段实际非线性流。新表示的线性方向只通过 oldToNew 限制回到原存储节点；不能从新矩阵求解的线性缺陷自动推断它会在该真实原流下降。

### 3.1 函数身份与可逆源码

[Original interface specification, lines 119–138](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-native-gauge-original-trial-replay-interface.md?plain=1#L119-L138).

## 4. 输出与计划停止

逐个原 trial 保存实际 index/lambda/baseNorm/trialNorm，或原 guard/异常、stage/rawCell/rawSegment，以及原回调可提供的完整失败输入和位模式。发生部分异常时，原 no-J 完成调用数为 null；另报实际观察到的完整 trial 回调数，不补造缺失调用。

若原严格下降接受第一步：

- 原 accepted callback/recovery progress 照常先执行。
- 保存完整原 577 节点 selected-state 与 checkpoint，包含负零和原 H/参数/rawNode。
- checkpoint 绑定原 actual 28、actual 41、原 1372 矩阵、新 formed G 矩阵、coordinate identity、完整恢复方向及限制方向。
- 抛计划标记 VISIBLE_NATIVE_GAUGE_TRIAL_REPLAY_ACCEPTED_STOP_V1；原 worker catch 如实返回 failed，launcher 将其单列为计划诊断停机。
- 只声明 trial_accepted=true；native_accepted、task_completed、完整 response、converged 仍为 false。

若十步都拒绝，保原 multiple-shooting line search failed at … 与完整实际试步记录。协议 request 仍为 jacobian=true,audit=true，但计划停止发生在 endpoint J/fresh audit 前；这两项明确没有执行。没有将候选伪装成 worker 已接受 last 或缓存响应，也没有捏造跨进程 tangentPredictor。

## 5. Actions CLI

以下仅是已冻结接口，不表示当前某个方向已经值得运行。GAUGE_DIRECTION 必须是完整新 G artifact 的提取目录，包括形成块、系数、anchors、所有方向 raw/checkpoint 与 manifest；不能只提供 summary。CAPTURE28 与 STEP41 也要求已钉完整 artifact。大数组只作 Actions artifact 输入，不进 Git。

ACTUAL_GAUGE_RESULT_GZ_SHA256 应从实际 summary.full_result.sha256 读取。

~~~bash
python "$C/geometry_20261114_native_gauge_trial_replay.py" \
  --failed-directory "$TOPIC/notes/public-actions-43598917532-1-coupling112trust/full-DN112" \
  --cold-probe-summary "$TOPIC/notes/public-actions-43602823170-1-coldtailprobe/cold-tail-residual/summary.json" \
  --first-candidate-summary "$TOPIC/notes/public-actions-43603818345-1-zerorkprobe/same-RK-candidate-native-probe/summary.json" \
  --v2-candidate-summary "$TOPIC/notes/public-actions-43604874829-1-zerorkprobev2/same-RK-candidate-native-probe-v2/summary.json" \
  --candidate-directory "$TOPIC/notes/public-actions-43605912092-1-zerorkprobev3/same-RK-candidate-native-probe-v3" \
  --capture-directory "$CAPTURE28" \
  --step-directory "$STEP41" \
  --step-result-sha256 6e9485dcc8bc512481d714d794f87e76f785b577fd6f714ae12fd9d8e9468adf \
  --direction-directory "$GAUGE_DIRECTION" \
  --direction-result-sha256 "$ACTUAL_GAUGE_RESULT_GZ_SHA256" \
  --direction-source-file exact_20261114_rawcell0_gauge_equilibrated_correction.py \
  --direction-source-sha256 16fca40ec0ff21a119ce1563241692248005ec6587af000efb968c5158ad9a00 \
  --source-topic "$REPO/topics/visible-flexible-closed-surface" \
  --node-heap 6144 \
  --out "$OUT/native-gauge-one-line-search"
~~~

输出目录独立且为空。单个新 worker 的原 config/source/ready/capacity 完整核对不变，Popen 仅增加本新 hook。退出码 0 仅表示这一个原线搜索已完成并接受一试步；不代表完整 native 求解成功。

## 6. 实际静态验证范围

[Original interface specification, lines 181–186](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-native-gauge-original-trial-replay-interface.md?plain=1#L181-L186).

