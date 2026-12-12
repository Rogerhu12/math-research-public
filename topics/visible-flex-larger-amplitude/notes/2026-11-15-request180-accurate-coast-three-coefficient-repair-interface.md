# Request180：同一准确 R323 九族的 coast 三系数实际修域

作者：ChatGPT（/root/amplitude），2026-11-15。全部科学求值只在本公开仓库 GitHub Actions。
这是一个独立实际参数选择计算，源与配方可复算；没有执行本地科学、导入数学模块或新增 fixture。
本接口不填写未来 run、选中 β 或成功。实际结论编号预留 R384。

## 1. 直接推进的对象与已有证据

实际165的严格速度反证由 [R381](../results/R381-actual176r2-complete-strict-refutation-locations-and-readback-recovery.md)
定位到原 numeric piece416；其准确目标身份与169/179初点的对应见
[R383](../results/R383-accurate-R323-target-identity-and-coast-control-necessary-band.md)。
原419片的最后四片是 first-velocity-transition、negative-speed-coast、
last-velocity-transition、canonical-cubic-cut-collar；准确 coast 是 index416。

本次不重算原C、不重跑差额网格，也不把旧有限Gauss族的参数/J当作准确连续族。
从实际165原定义来源恢复同一 R323 准确九族，显式调整 coast 的三个真实自由系数
$p_3,\theta_3,\eta_3$。其余六系数、core、原cut、两个过渡窗口、collar宽度、
$\kappa$、自然长度定义及全许可C根族均不变。support1 的新 $\xi$ 不在本实验中，
没有把它当成 coast 修复方向。

实际165初九数值来自实际146；原浮点词在准确模型中按 `Fraction.from_float` 精确提升，
不是把显示十进制字符串另解释成新的有理数。原顺序是
$[p_1,p_2,p_3,\theta_1,\theta_2,\theta_3,\eta_1,\eta_2,\eta_3]$，原词为：

```json
[0.3055213835477326,0.21645013203050154,0.34270051957744246,-0.06322334619266512,-0.01747451701873286,0.9376115689625685,1.0751306255033548,0.6886900390922872,0.9385431607625546]
```

以上只是实际输入，初点不宣称域合法。新结果也不借用178/实际157的十族状态或被删除的raw。

## 2. 原165恢复与来源责任

[Original interface specification, lines 32–75](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request180-accurate-coast-three-coefficient-repair-interface.md?plain=1#L32-L75).

## 3. 实际参数算法

候选的共同缩放是准确有理运算：

$$
(p_3,\theta_3,\eta_3)_\beta
=\beta(p_3,\theta_3,\eta_3),\qquad
\beta\in\{1,2^{-1},\ldots,2^{-16},0\}.
$$

这18档顺序明确，先大后小；0是显式原coast基底候选，不是隐藏重置。
每档都保原输入参数、三条准确新系数、实际证明/反证/未决/资源结果。
只选声明顺序中第一个完整419片域均已证明的候选，不宣称连续最大β或全局最优。
若有限计划全失败、未决或预算未付，就记录真实范围与全部未访后缀，不宣称不可行。

令 $t=(s-S_1)/L_C$，$P(t)=p_3B_0(t)+\theta_3B_1(t)+\eta_3B_2(t)$，
其中 $B_j=64t^3(1-t)^3(2t-1)^j$。
由于原真实校准使 $S_1,L_C,L$ 与九系数无关，本次在准确目标上使用：

$$
a_\beta(t)=R_A+I_A-\kappa L_Ct+\beta L_C^2P(t),\qquad
(a_\beta)_s=-\kappa+\beta L_CP'(t),\qquad
(a_\beta)_{ss}=\beta P''(t).
$$

这是原准确表达式的恒等形式；不把这些约简施加于另一个binary64数值程序。
区间系数由原完整语义叶外包得到，未用中点。根族中每一许可选择都被这些外包覆盖；
各叶间可能有相关性，使用乘积外包只会扩大范围，不把独立box当作新精确定义。

[ R386 ](../results/R386-accurate-coast-uniform-feasible-scaling-and-C2-bounds.md)
给出显式充分缩放界，但本实现直接沿全coast有理区间Bernstein计算，
不把中心必要带、该充分界或任何新阈值加作另一求解门。
中心速度 $-\kappa+2\beta L_C\theta_3$ 只作为必要诊断保存，不能代替全域。

## 4. 全部419片的准确域责任

先且只先计算一次其余418片；每个β复用这个真实不变部分的域结果。
零二阶jet保证缩放coast控制不会改变相邻片连接的半径、一阶或二阶导数。

- 原415个core片各沿其准确有理局部坐标；support0端点若落在一片内，按准确端点分开闭区间。
  相应完整三阶组控制合并后再与原半径多项式相加，支撑外原式保留。
- first-transition415含完整support1三控制，真实共同anchor/width显式核同。
- last-transition417与collar418保原完整表达式；coast控制在其连接端点为零二阶jet。
- coast416每档覆盖准确闭区间 $[0,1]$，三控制先准确合并，系数次数至多8；
  用同一半径的准确导数形成速度和加速度，不能拿互不一致的表替代。

对每个闭子区间，全系数Bernstein区间外包检查严格
$a_{\rm lower}>0$、$-1<(a_s)_{\rm lower}$ 及 $(a_s)_{\rm upper}<1$。
若 $a_{\rm upper}\le0$ 或速度包围完全在允许区间之外，明确记严格反证；
宽包围而未能判定时二分，深度/预算用尽记未决，不能当反证。
coast已出现一个足够严格反证可停止该候选，但把尚未访问的完整区间栈保留。

全部节点、终叶及准确Q端点只在当次临时ledger；小摘要返回完整片计数行、
所有实际反证/未决/未访记录和原ledger bytes/SHA。通过的巨量叶表只identity。
返回端点可用向外128bit dyadic summary网格并绑定原准确Q区间identity；
**证明谓词始终用原准确Q端点**，不用summary网格判定。

固定418若未付完整，则任何coast通过只叫 `coast-proved-fixed-part-unpaid`，
不会被选成完整目标。真实算术异常、严格反证、宽包围未决、资源停止各字段分开。

## 5. 实际输出与后继参数合同

顶层schema：
`request180-accurate-R323-coast-three-coefficient-repair-v1`。

`all418_unchanged_piece_domain.complete` 与实际候选的
`complete_coast_domain.complete` 均true，且 `new_profile` 实际生成成功后，
才设 `full_accurate_nine_domain_proved=true` 和非空 `selected_profile`。
该顶层字段始终bool。提前异常或部分覆盖保持false；没有未来selected数值占位。

selected保存：

字段|实际含义
-|-
nine_parameters_exact|完整九个准确有理词，非仅coast三项
beta_exact|本次实际选中共同缩放
recipe / accurate_definition|两个实际新文件的basename、bytes、SHA
factory_source_sha256 / new_selection_source_sha256|原定义函数与当前选择器身份
continuous_model_schema|原准确R323 family schema
semantic_C_remains_original_all_root_family|原全部许可C根族责任
full_length_expression_unchanged|长度表达式没有以新参数重定义
binary64_projection|每项准确词、真实double词及是否逐词精确可表

输出文件为
`selected-accurate-nine-recipe.json` 和 `selected-accurate-nine-definition.json`。
后者由原factory的真实 `definition` 调用生成。
本次没有调用原factory.main，也**不制造**它的 `result.json` schema；
本次独立 `result.json` 是180自己的科学报告。

`binary64_projection.parameters[i].exact_projection_difference` 的符号严格是
$Q(\operatorname{binary64}(p_i))-p_i$；`binary64_word` 为小端double的16个hex字符。
`all_nine_exactly_representable` 只有实际九项全部准确相等时true。
即使全true，也没有支付numeric shadow/J、IEEE舍入域、BVP或metric误差；
后继必须真实形成自己的数值对象与原门。

不同C包围宽度/run/result SHA并不自动改变原准确函数：
同C根族、core、cut、窗口、$\kappa$及九个准确参数的语义同一性依R383。
本次保留原165包围与provenance作为实际证明来源，不伪装成未来新C的原文件。
后继薄适配可据这份准确函数身份与全部419片证明交接；
不得要求无关provenance字节相等而加域重算门，也不得省掉新数值shadow/J/实际活动参数点责任。

## 6. 资源、真实规则与失败读回

[Original interface specification, lines 178–208](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request180-accurate-coast-three-coefficient-repair-interface.md?plain=1#L178-L208).

## 7. 清理与公布

[Original interface specification, lines 210–219](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request180-accurate-coast-three-coefficient-repair-interface.md?plain=1#L210-L219).

## 8. CLI 与完整冻结

恢复：

```bash
python root_20261115_restore_actual165_coast_inputs.py \
  --request public-accurate-coast-three-coefficient-repair-request.json \
  --out "$RUNNER_TEMP/visible-accurate-coast-repair180/restored165"
```

科学（真实workflow经原rules runner启动，token先移除）：

```bash
python geometry_20261115_accurate_coast_three_coefficient_repair.py \
  --request public-accurate-coast-three-coefficient-repair-request.json \
  --restored-directory "$RUNNER_TEMP/visible-accurate-coast-repair180/restored165" \
  --accepted-core "$RUNNER_TEMP/visible-accurate-coast-repair180/original-inputs/accepted.json.gz" \
  --config "$RUNNER_TEMP/visible-accurate-coast-repair180/original-inputs/tail-config.json" \
  --code-directory topics/visible-flex-larger-amplitude/computations \
  --out "$RUNNER_TEMP/visible-accurate-coast-repair180/science"
```

角色|basename|bytes|SHA256
-|-|-:|-
恢复|root_20261115_restore_actual165_coast_inputs.py|12957|`630c288e45efa1f1f6649e9a9588f2dc7d01aea64e7fc9544107c83925f69ee2`
科学|geometry_20261115_accurate_coast_three_coefficient_repair.py|33533|`595bf01cd89690629ca167d5be9d674951d9959d7fd61717a296ecbd3fcd8c4c`
请求|public-accurate-coast-three-coefficient-repair-request.json|16925|`3df438b87ecdd659b7796169d50f84d7daa9e0d02280d3ae5007fa45b212e954`
工作流|visible-larger-public-accurate-coast-three-coefficient-repair.yml|20757|`ee7044e4ab7181d46c92b8cdb1a70b0c8c692e6c017ecff0e47667b8a02d4c66`

新两源均独立文件，旧21源完全不改。没有修改179、178或任何既有科学预算/接受标准。
工作流只监听新 `computations/public-accurate-coast-three-coefficient-repair-request.json`，未派发未来run。
全部交付在独立 `/tmp/visible-continuous-coast180/`，root唯一Git/ref/dispatch。
