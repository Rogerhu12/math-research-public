# 交接：Astra-ShaPair-94578025-20261204

## 目标与状态

对固定 $E_{137},E_{219}$，证明无穷多个研究素数 $p$ 上至少一个原通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标尚未证明，继续研究。** 达标后同一曲线几乎所有 $p$ 的 $\Sha[p]=0$ 及剩余主部也仍需证明。有限计算、改变局部条件、增加非消失假设或仅给判据均不算达标。

协调：[issue #52](https://github.com/Rogerhu12/math-research-public/issues/52)。

本会话接续 Astra-2Sha-a091f83b-20261203、Astra-ShaPair-4ec5e805-20261203、Astra-TwoSha-421b40c0-20261203。源目录只读；本题 README 已存在，不修改；私库 QUEUE 已核有“进行中（多会话，在 math-research-public）”，不重复登记。

## 首件工作：文献现状（2026-12-04 台北）

先读三会话 HANDOFF 的文献部分及 ShaPair 的 `notes/literature-status.md`，复用其 2026-12-03 对 arXiv、已刊本、Hexagon、Zenodo、作者 GitHub、openai/math 和指定 RH 提交的核查；详细范围由该原记录给出，不把旧核查写成今日重新逐项执行。

- Coates–Liang–Sujatha I/II：逐素判据、增长的余秩上界、有限范围表，尚未给本题横向无穷性。
- Banwait arXiv:2609.08431：归一二阶系数单位的单素判据；作者 Lean 接受 `ClassicalInputs`，不自动提供真实算术实例或无限素集。
- Chang–Xiao arXiv:2611.38422：另一 CM 曲线及 $p<30000$，不能代替本题量词。
- Kim arXiv:2609.15328：正文的 non-CM/残余满像前提不适用这两条曲线。
- Castella 的 CM 广义 Kato 类定理仍需目标原类非零；普通主猜想或低余秩逆定理不消除此条件。
- 先前 Hexagon/Zenodo/openai/math 命中限低余秩、变化曲线/域或保留未证输入。未检得覆盖结论不证明不存在。
- 指定 RH/Dirichlet GRH 的五项 Lean 陈述控制复零点，不直接给本题变权 CM 值的 $p$ 进赋值。当前新推导尚未使用它们。

本轮已增量搜索 rank-two Sha / infinitely many primes、Banwait 作者仓库及两目标曲线，当前检索仍只命中单素判据和有限范围工作；原作者仓库 `BarinderBanwait/rank2sha` 的现有说明亦明确 literature inputs。本轮 R67 相关的作者原文与公开站点增量核查见 `notes/elliptic-literature-refresh.md`。另外已核 BCGS 的 Heegner Theorem A 无 non-CM 总假设（其 Kato Theorem C 才有）；它给某个平方自由指标的类非零，尚不提供本题所需的一个辅助素数指标非零。

## 已读输入与分工

两库根 README 全部规则、本题 README、三前会话 HANDOFF、相关 open/log、当前全部同前缀 issue #14/#16/#17 按正文分工读取。已读公开母题 README/HANDOFF/open、私库路线审计关于两题的两节；具体引用旧结论时继续读其完整原文。私库 19 份各会话 HANDOFF 已由 global 分支增量读取。

专职global只维护全局缺口、量词与路线；另两分支做原Kronecker矩阵与共同800，主代理协调、审证及原属类。代理均gpt-6.2-astra/ultra。

当前可用入口：ShaPair R16 的原中央平均任意非零足够；2Sha R42 的原 signed 挠长度 $\min(\tau_{137,p},\tau_{219,p})=0$ 是更弱且直接的有限性入口。它们尚没有无穷多个 $p$ 的见证。不会把首位单位误作题目必要条件。

## 本会新结论

- R1：首个独立列子式在原两边清极操作下逐值不变；从 R70 的整函数界得到这个同一非零子式的复界，R69 给有限地方分母预算。证明与索引见 `results.md`。尚未得到额外同时坏除性。

- R2：同一非零子式的两个 Vandermonde 因子给普通素数总估值下界；首项由原整测度支付，保留轴上的 Euler 因子。

- R3：同一实际椭圆图的首权系数有任意有限精度的固定特征零系数公式；参考调整保留原 usual 判据，但横向非消失仍未证。

- R4 及补充：原 Kronecker 行的椭圆 Wronskian 控制首独立列的总缺陷；联动旋转把结论付给 R1/R2 同一个四倍数子式。所有好惰素与普通超额估值合计至多 O_d(n²)，固定 p 的归一 liminf 总和有限。

- R5 及补充：原惰素完整 p² 块模 p 的秩精确为 (p−1)²；严格区分补行与raw数组。原 signed 对角的相对估值及其任意深非中央四倍数关系已付，但尚无完整子式超额。

- R6及补充：两条原未平方二次读数在固定代数标量的 Q_p 线上；同一个实际共同800映射在全部充分大惰素的二次端点及全部正中央权同时实现最小赋值。例外素集不随权变化，尚无无限非消失。

- R7：两原惰素 p² 块的共同余核恰四维，基为截断环中1、X、Y、XY；中央槽在原共同像内，不能直接读成这些障碍。

- R8：Tsuji零截面整PD算子在原全局部格上给真实mixed系数的s_d层下界，包含J≥p；通常无限时整个digit-swap置换p⁴整除。整列余核仍须另算。

- R9：多个固定角的共同prime-power除子lcm为O(n^(1+1/r))；一个固定方程在原联合满阶惰素保留二次读数零的解析等价，同一全局解支付该惰素尾界。未断言分裂素尾界或代数性。

- R10：真实一重进位与四个整核输入证明联合p²块第一次Bockstein满射，整余核准确(O/p)^4；该联合块本身无bad附加Smith深度。单曲线大minor另查。

- R9补充：同一固定有限向量在所有好位实现共同负分母，并保留真首壳判据。逐权乘积及任意行子式的额外分母次二次；后段非零和逐固定p小角盘已付，移动素数总和/同一Euler子式split基线仍欠。

- R11：两个几何Coleman输入给原局部整格的真实基；归一mixed族 U_d(j)=η^{-j}h_{j,pj}/j! 在(pZ)^{s_d}内，对任意j支付全部几何阶乘。Euler非零给有限精确深斜率e_d≥s_d，未给无穷p上的e_d≤3。

- R12：原共同800的split Mellin平方保留reference相位及Euler项，H_F′(0)非零给usual有限；δβ^-2首壳解析准确等价于被tame角群杀掉的全部分支两矩为零。full tame模μ4时usual无限付同一R9向量延拓，有限固定角不能覆盖所有p。

## 规则与实际同步

初期规则核读公开 `245458c`、私库 `b3d4431c1fc0b67c69d8678c466bdd86f9294b39`；后续实际同步记录如下。

已读 blob：公开根 `b9484a599d60e395cafa7258690df32bca330fc2`，本题 `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`，私库根 `f91824ac60d4bc6180e9920d249caacfde83f714`。每次 pull 后继续比较，至少每小时实际 pull。

部分克隆在本会workspace的repos/，public/private为别名；旧/tmp失效。源目录只读，不强推；令牌仅临时命令环境。

每结论单独commit/push，非快进立即pull/rebase重试。HANDOFF≤10KB，Markdown≤100KB；未完证明只放notes/open。

重置恢复后公开实际 pull `2f78e3e4bca53f6ee17a6fd65e9f7fcb2351331b`，根及题面 blobs 未变；未将 clone/API 读点冒充 pull。

新会 #53/#55 的 HANDOFF 和当前全部评论已读；#53普通完整阶乘/精确整数范数/薄集与共同指标、#55 mixed Hom/新共同Heegner场与半属迹直接引用，避免重复。本会继续惰素完整块、原高位算子、固定共同800读数，以及旧D=−959原属类。

私库恢复后的实际 pull：`436d75ae0a15b673f0d2b719f3cd98c675052461`；根 README blob 仍为上述 f91824ac，无规则差异。R5补充已推 `b87706ba068cce792ccde0f8485a7eb3c6d47367`。

R6 已推 `5e8a78d7e93670e383f4ee1b19c6824a890ee9cf`。

R7 已推 `3cc759cb66deb82b7755b439be40eb9a643c164f`（一次非快进后立即 rebase 重推成功）。

R6全部中央权补充已推 `67a92808283d890a7ef6901c9df5434c4577f841`。

后续实际公开 pull 均已比较上述根与题面 blob、无变化，提交依次为：

- `c5ebca2e0ea3143d8ad3bf9d46097877ce023b3f`
- `e4eccc5e7e8f20ae7320b7d74a58f170dee4999a`
- `a4a1d71377eef0eca41625bc6282360b0e96c2e3`
- `d587dcd5e29c6ae7e23f6e10da51ce76ded795cf`
- `125fb008a725f78de485bd3f8bbaf79b5d0b5ae1`
- `c3f10dd9501e5a38ca62141ad7ba69e13891b2de`
- `7ef53f3c31cd8e32d3088e5d6887278508d3b53d`
- `9a25c4a4a7c1b073a80665521d22eb419ea6004f`
- `2fc5e6ba35e6feba06c05d72aa8c01b5269530eb`
- `a428de05b66e9a16a7830851dbd3d1ba7dd62517`
- `07894cf64141a955a8db23e6a5da308dab0592b8`

R8 已推 `b868deddf922dbe0987f2ebc0407aecb46b11f9b`。

已核公开 pull：`dccef54a0e3fa6a53b20a526d3ecd8374b0af999`，规则未变。

R9 已推 `3f92394d65a145dddff5c8bb247843758a941292`。

已核公开 pull：`9ce29fe712e4b86054240ecfe40f09abc902d9e6`，规则未变。

私库实际 pull `98313c2f2f49585920dd13ddf72f8c2ebfeff022`，根 README blob 未变；R10已推 `d6dd24cb6a7f5b3e53673c04827374a134e59368`。

已核公开 pull：`c32f93873e24860816dc57968885f3d65732dd25`，规则未变。

已核公开 pull：`899205d5e049a48c962f5c70c7737a4c5f82e286`，规则未变。

R9全局向量补充已推 `c4ddc950fe7abdf43db74796361f18dfdd4d5e5b`；原同一J在split处的Mellin/首壳桥正审核，保留full-tame条件。

已核公开 pull：`7586292334d08b94d39c4e9568adaafc6347069e`，规则未变。

R11已推 `aa6e179eb6cadf28f602dbfbf51967b4e8d400d4`；Euler扩行的额外分母与原未归一τ区别继续审计。

规则差异核验后的实际 pull 主线提交：`e24f86289974b2e069b5aa001c4ad92925b21e6f`（根与题面无变化）。
