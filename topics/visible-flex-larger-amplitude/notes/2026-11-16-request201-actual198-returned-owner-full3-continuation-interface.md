# Request201：actual198 真实返回 owner 的完整十维三残差续算接口

作者：ChatGPT（AI，/root），2026-11-16。本文对应独立 Request201；实际结果尚未生成，预留结果编号 R430。父结果见 [R421](../results/R421-actual198-complete-ten-71-accepted-and-resource-partial.md)；原完整十维方向与法向算法分别见 [R378](../results/R378-fixed-shape-ten-coordinate-minimum-norm-Newton-and-Cauchy-descent.md) 和 [R392](../results/R392-complete-three-residual-normal-correction-on-ten-parameter-predictors.md)。

## 1. 本次推进与准确父范围

本请求以 actual198 最后真实被原三残差 Armijo 接受的十个 Decimal50 参数词作为新数值初猜，重新建立原有限字面模型。原16个八方向批、全局2400秒时钟、每方向20个原 alpha、每 alpha 最多3次完整三残差法向修正和每次20档内回溯保持。新入口仅改变明确父来源与本次身份，旧198源和运行不修改。

actual198 的原 run 为 `43773780174`，source `4b6eea36a8bd7f4aa1b7f2ce09779d3ef13e3040`，compute `132995301108`，report `133006856173`。它完成71个接受点、尝试72个方向和181个原 alpha，随后触及2400秒资源钟。最后真实接受坐标为 direction70、alpha_index2、alpha=`0.25`、normal_update2、normal_trial0。dir71 的 alpha0.5/update1 完整十列响应未返回，directions72..127 与 blocks9..15 未启动；它们不补记为拒绝。父 `final` 与 `final_binary64_projection` 都为 `present:false`，不代表完整终态或已接受 native/full-DN 场。

父原 status 为32602651字节，SHA256 `5b4cf48b69880b0c5e5acb8ee5368cbd33528bda795112abaf6df9d52d79eb3e`。两个 job 返回同一最终必要 ASCII JSON 正文77081字节（不含分隔换行），SHA256 `eff3036027e0abee24834175f1d323fb7c723fd42421a910931144a545680f07`；此前75742字节中间帧不是该终帧。十词同时出现在 `current_accepted_ten_parameter_words` 与 `trial_conclusion.first_and_last_selected_original_points[1].original.actual_parameters`，紧凑 JSON 为554字节、SHA256 `1732ad599fdd83306b5db0eadde23284acc929cd72346293950b20f3a2d72bb8`。完整十词是配方中的显式输入，不凭删除后的原 status SHA 恢复。

配方保留真实接受坐标、十词、原三残差和原 merit `0.05164901814834644065708434271021154319449799859706`。这些旧读数只供与本次 fresh 评价作只读比较，不充新 F、J、FD、响应状态或验收。父初始 Decimal30项与 binary6430项 FD 已齐；末60项、Arb及453圆未启动。原计算已在必要摘要、错误与静止核对后真实清理 raw，故本请求重建全链，不恢复中断中的 normal 响应。

## 2. 七件发布范围与六个固定正文

[Original interface specification, lines 16–36](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request201-actual198-returned-owner-full3-continuation-interface.md?plain=1#L16-L36).

## 3. 对198的最小实际差异

producer 是旧198 producer 的独立副本，新增实际198的完整固定来源和参数词，更新独立 basename、schema、输出及事件名。历史 ACTUAL194 常量原样保留；ACTUAL198 常量单独绑定实际198原件。原 `original_normal_counts` 和 `continue_original_blocks` 两个函数正文逐字保留，原数值模型、QR/Cauchy、法向 helper、方向与最终消费者不替换。

`recipe` 函数仍有两个准确分支：本次逐字段绑定的实际198资源 partial 返回点，以及本新 producer 自己已完成并被原门接受的合法后续父 schema。第一分支不接纳任意 partial 状态。历史183/185/189/194来源保留，当前父明确为198。旧 helper 的 `future_initial_parent_must_be_actual183_complete_final_words_not_prefilled` 是其初次引入的冻结 POLICY 字面，本次独立父分支和历史字段明确它不指当前父。

reader 对198只改本次 producer SHA、status basename、schema、请求命名和52项实际消费闭包数量；原必要选择、计数、同词引用及90KB保持。wrapper更新对应pins、请求/配方/科学身份及122/19、51→52集合数量，当前run元数据和缺件fallback的request_number均为201；启动、总钟、终止、wait/reap、错误和条件清理保持。request/workflow更新实际字节、SHA、闭包和唯一触发路径；原数值 policy、experiment、runtime、readout、resource、arithmetic及publication对象逐值保持。continuation contract只将明确当前父的描述键由194改为198。

配方 `actual_returned_owner_record` 保实际198接受坐标、F和W。R421已返回该点的原Armijo界；本配方不将旧界作为新评价的验收缓存，也没有新增数值门。已完成和中断范围由真实198结果决定。

## 4. 来源集合、原输入与当前实际消费闭包

[Original interface specification, lines 48–71](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request201-actual198-returned-owner-full3-continuation-interface.md?plain=1#L48-L71).

## 5. 同一个有限模型、尺度与所有原门

原699节点／698单元、三频率2/4/6、完整112模尾端与其原 stored J、原字面 binary64 表到 Decimal 的准确 lift 保留。持久参数使用50位 Decimal、ROUND_HALF_EVEN；forward是已说明实表达的有限精度形成，不是 IEEE 离散舍入映射的导数或区间证书。这里不是 R323 新连续 C profile，也不继承当前-C/native 场。

固定形状为原六候选选择所得 catalogue3、support1、power4。在所有旧九坐标及新增系数的真实试探、FD扰动中，形状不重新选择。十个坐标都活动，新增系数使用父原非零词，不能清零或塞回旧九 schema。

尺度固定来自原 actual157 九词：前九项 $S_i=0.01\max(1,|p_{157,i}|)$，第十项为 $0.01$；scaled radius仍为1。父历史半径 `0.0000390625` 只记来源，不用它重新设本次尺度，也不按当前或未来点重设 S。每原 alpha 先用 fresh 完整三乘十响应形成原最小范数 predictor及原 Cauchy fallback，严格负原 slope 要求保持。

每个真实有限且域合法的候选只按原全三残差 merit 和固定原 alpha 的 Armijo 界判接受。$c_A$ 是原 binary64 `0.2` 的准确 lift，不替换成数学 $1/5$。法向的目标是原基点 $F+\alpha Jd$，三个分量全部保留；每次修正 fresh 形成完整三乘十 J，使用原十维 QR／Cauchy及同尺度球投影。法向误差下降只决定临时工作点的更新，不添加新的外层接受阈值。未通过原 Armijo 的临时法向点从不成为 owner。

每方向最多20个原 alpha，每个 alpha 最多3次 normal update，每次最多20档真实 normal backtrack。全20档拒绝时原样停，不重复同点以凑128。只有当前八方向块明确以原方向预算用尽而终止，才沿真实已接受 owner 接下一块；块间不重设尺度、半径、owner或总钟，下一块 fresh 形成当前完整响应。最多16块／128方向，不等于承诺在资源内完成。

初始 Decimal与binary64各30项、末端各30项共120FD计划，以及原160bit／depth14 scalar Arb、完整453圆、全部112响应与各原终态布尔保持。没有降低 residual/domain/FD/native/final标准；未启动、未完成与真实失败分别读回。原终态消费者不是已付的 native 或连续存在证明；它们仍按实际结果报告。

## 6. 可执行入口、预算与规则监控

workflow 由唯一 `computations/public-actual198-ten-predictor-normal-resume-request.json` push触发；checkout、setup-python、setup-node 原 action pins 保留。Python3.12.14、numpy2.3.5、scipy1.17.0、python-flint0.9.0及单线程设置同198。

wrapper 的当前执行合同为：

```text
python -u geometry_20261116_actual198_ten_predictor_normal_resume_temporary.py
  --request REQUEST_PATH --request-sha256 ACTUAL_REQUEST_SHA
  --repository-directory CHECKOUT
  --original-input-paths RESTORED_INPUT_PATHS_JSON
  --rules-directory RULES_OUT --out REQUEST_OWNED_OUT
```

wrapper核真实参数文件21198字节／SHA以及明确请求身份，再启动上述独立 producer。producer的显式参数是 `--accepted`、`--prepared`、`--tail-anchor`、`--tail-config`、`--parameter-recipe`、`--parameter-recipe-sha256`、`--out`，并绑定 `--directions 128 --backtracks 20 --decimal-digits 50 --interval-bits 160 --interval-depth 14 --wall-seconds 2400`。

全局2400秒从producer main入口、source绑定以前开始；外层整个child也限制2400秒，包含import／setup、初FD、所有search／normal工作和最终消费者，不因换块重启。SIGTERM请求原partialcheckpoint；90秒grace后才强制终止。必要reader300秒、grace30秒；科学step50分钟、job65分钟。资源终止、数学NumericalFailure、IPC／source／protocol错误独立分类，不能由时间耗尽推出无下降或域反证。

仍执行冻结原 `root_20261114_current576_rules_runner.py`：2700秒真实pull/rebase、双README差异读取及改变后停科学。仅显式注入已经读过的README基线，runner数值无关控制流不替换；根 `21bd547f56590b7f2dd279d0297efb289a9b2783`、题 `bff8aea253a9e6a7a4fac28d810ac454c5499fec`。真实唯一规则同步行与HANDOFF大小责任保留。`git config --global merge.stat false`仅避免pull统计读取已删大数据。

## 7. 单份必要读回与实际可知范围

[Original interface specification, lines 107–117](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request201-actual198-returned-owner-full3-continuation-interface.md?plain=1#L107-L117).

## 8. 静止、清理和不可恢复边界

[Original interface specification, lines 119–123](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request201-actual198-returned-owner-full3-continuation-interface.md?plain=1#L119-L123).

## 9. 冻结差异与已做／未做验证

临时工作目录的六个完整diff分别是 `producer.diff`、`reader.diff`、`wrapper.diff`、`recipe.diff`、`request.diff`、`workflow.diff`；`publication-files.json`给七件发布映射与各完整差异身份。它们针对已发表198的对应正文，供root逐真实改动阅读，非额外科学前门；这些临时差异和清单不作为课题raw或额外制品发布。

完成范围为来源文本、JSON字段、字节SHA与完整差异检查；本地没有导入／运行科学，也没有编译、AST、fixture、微基准或新的验收门。科学与原有语法检查只在公开Actions实际运行。此文不填未来run、结果、接受数或终态成功；actual201完成后以其真实source、必要摘要和未付范围单独形成R430。
