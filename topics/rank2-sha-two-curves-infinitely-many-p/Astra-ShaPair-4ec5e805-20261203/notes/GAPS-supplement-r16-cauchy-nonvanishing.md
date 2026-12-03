# 全局缺口更新：原中央 Cauchy 平均（R16 后）

2026-12-03。供主会话 open/HANDOFF 更新；只审原命题和已付接口。

原目标仍是
`forall X exists p>X: min(dim Sel_f(Q,Vp E137), dim Sel_f(Q,Vp E219))=2`。
所有地方条件均通常 Kummer 条件。它不要求 p 必须惰性。

## 新的充分闭合节点

#17 R16（提交 `7a32a4bbcad6dd0a7368dd87ae3f30767fde9192`）全文已读。
它将 #14 R27 原 signed Cauchy 均值接到同一原有限导子、正号整局部线的 Rubin 比：

- 每条原 A_d,p 非零，原点阶 r_d,p 为偶数且至少二；
- r_d,p=2 当且仅当原 I_theta,d,p 非零；
- r_d,p=2 蕴含完整 usual Sha_d[p∞] 有限；
- I_theta 的任意有限估价够，不再要求首位单位；
- [T²]A 的估价准确为 2 v_p(I_theta)-2（两端零时取∞）。

因此现在有一个具体充分命题：
对无穷多个充分大 p≡3 mod4，
`(I_theta,137,p, I_theta,219,p) != (0,0)`。

若原目标失败，所有充分大 p 上两原 usual Sha 主部都无限，故所有充分大惰 p 上两原 I_theta 都必须为零。反向未证明：不能把 cofinite I_theta=0 等同原目标失败，也不能把 usual 有限反称 r=2。这个区分保留了全局目标的真实宽度。

## 尚未补上的原系数条件

1. 真实 Cauchy 均值的无穷非消失。母题完整 Hecke primitive 零迹、非中央单位块和原 unsigned 的零迹都不提供 signed 均值常数。固定源非零或全函数非代数也不读出这个常数。
2. 或由 cofinite 的两原坏条件，推出同一个固定非平凡原子商的完整整性，从而发生矛盾。#16 `original-parameter-height-two-integrality-test.md`（00e3d877c567974717fc9952be256978c395136b）已给原 E1、原 t、整个 primitive 到 p² 整的定理；目前原坏条件只给若干 3p−1/4p−1 算子组合。全深度坏条件是否能补齐完整原窗是准确需监测的一步，不是已付事实。
3. 原最高临界联合 Mellin 的 order≤3、普通反圆分 order2、actual aug Fitt₂ 非零或原 κ 非零仍可分别完成目标。R16 没有把这些轴自动等同，不因新入口而删掉真正可用的旧充分节点。

## 已确证非零量的对象边界

#16 R16 的四 mixed heights 是普通分裂 N=Q(i,√30003) 上 xi(c)=xi(s)=−1 方向；有固定 G⁴ 对数及 AST 线性独立，无原 I_theta 比较，也无二次 determinant 或全 Selmer 上界。

#14 R28 两固定 Katz 值及其联合独立性是另一个诱导 CM 型的有限 Artin 角色读数；原中央 Gaussian infinity type 没有因此进入其普通 Katz 临界锥。

#17 R15 / #16 R17 原交叉单位非零属于混合双源角色及相应 parity。其原值准确并不等于两个单源低阶 Mellin/Cauchy 值之一。

这些成果保留为已证真实输入；没有一项单凭其当前陈述排除两个原 I_theta cofinally 同时为零。详见本轮逐文件审计 `literature-original-cauchy-fixed-log-audit.md`。

## 后续查重：同一惰性全局一次类并非更宽的条件

pair 代理的本题适用稿现把原反圆分 Robert 全局类记为 z_d，k 为其 T 可除阶。1+δ≤k≤r−1，而 Lei, QJM 74(4) (2023), 1481–1487, Th.3.5 的原 signed/fine 特征理想整除给 r≤2k。因此 k=1 当且仅当 r=2。这里说的是同一惰性反圆分全局 Robert 首次导数，不能连带宣称所有普通 generalized Kato 类也已逐对象等同。

一般桥其实母题已登记：`results/R1067-original-global-derived-classes-and-exact-tate-readers.md`，blob `9a935eef70a5b910aea7177486ad4c8926fa23ad`，本轮完整读取 §99。它直接用 Agboola–Howard II Th.4.2/(4.1) 令 A=len(Srel/C)、B=len(H⁺/loc Srel)、A_Z=ord原Z，得 1≤B≤A≤A_Z 与 r=A_Z+B；(BO1) 已给原 z1≠0⇔r=2⇔原 a2≠0。(BO3) 还给原一次类与一级 Bockstein 的准确 Poitou–Tate 读数。新增应仅算本题两原曲线的适用及接 R27，而不是重证一般一次全局/二次局部等价。

该段同时说明已知非挠 MW 点不能自动给非零原 z1：z1 是 λ_p(log P2·P1−log P1·P2)，未知仍是原 λ_p 是否为零。这与当前 I_theta 非消失是同一个原标量问题。此前本轮消息中暂把 k=1 称为“可能比 r=2 更宽”现已撤回。

## 最新已付联系与仍缺的一步（09:49 UTC）

#14 R30（`8457a27e45eba89da7ed3ed174361eb5ef7a4263`）确实把同一原权一 F 的一个固定有理尖点 Cauchy 组合写为 R28 固定 Stark 单元的复对数。它同时精确算出原 CM 核的 Teich 投影多出连续因子 `x^(p−1)/(1+x^(p−1))`；全部非平凡有限角色矩可以决定这个积分，但各矩非零不推出积分非零。R28 全分歧扭补篇（`398d0c2b03967f66db4fc7763413416a91c68f90`）已经付清所有这些角色 Katz 值非零，尚未付同一原 signed 特化比例与 CM 除子的读取。根本缺口仍是原 I_theta 不同时消失，而不是寻找更多非零角色矩。

#16 固定 mock-modular 常数 note（`ef04a8f378aa17fb1fd66c6d4066283c2d3b717b`）提供的单位只控制 de Rham 坐标；在原带标记 log Q 的二、三阶迹中，单位缩放由低矩消去。其值非零没有替代原高矩非零。旧水平零除子对旧 W 的 KZB 障碍也不适用于新 R14 只有垂直 tame 极点的 F_a，不能用旧障碍提前封闭新原子商的整性检查。

## 09:55 UTC：较宽全局门与两项真实新接口

母题 R1067 §102（blob `9a935eef70a5b910aea7177486ad4c8926fa23ad`）本轮已完整读。它的离散 strict 控制给 `s−1≤A≤A_Z`，因此同一原全局 Robert 类的增广可除阶 `A_Z≤2` 也足够通常主部有限；当 A_Z=2 时允许局部 Rubin 阶为4，故这个门确实比 I_theta≠0 宽。其原正文是 j=0 曲线 E17 / Q(sqrt(−3))，本题移植需要同一离散 strict/通常条件比较；不能仅改曲线名。本会已识别该抽象输入，不再将一般三行幂门本身算新进展。准确需找的是无穷 p 至少一条原 global 前两阶不同时消失，或更直接的 actual Fitting 循环性。

#14 R31（`3059237920d7a0832aea938f1595ce6466b6329f`，blob `a7233035dced9cffdd26d6b92ffa9c7738ecdfa1`）全文已读。原 native Robert μ₀ 的全部偶层角柱质量等于原 Cauchy 微分真实留数，且有限 Eisenstein 插值准确重构原 J_*，误差估值≥r−O_p(1)。任意深偶层留数非零仍不推出原首层均值非零；其 native 角限制具有 p^{n−O_p(1)} 的质量增长，并非 R30 的有界普通 Stark 测度。这里已经付原源身份，尚缺该指定加权泛函不消失。

#16 R18（`0ada922f3003c790832aaf7196772cb43642be34`，blob `969e94b05afad03c777ec1a68ffd2421fa9df8bb`）全文已读。它在 p≡1 mod4 且 (137/p)=(219/p)=−1 的密度1/8集合构造实际三尖点 CM 家族及 balanced 对角类，中央四因子恰 V1⊕V137⊕V219⊕V30003，实际 regulator 满足 `D_p(S)^2=u_p(S)F219^iota(S)F137(S)`、u_p(0)≠0。两条通常主部都无限迫原 D 的阶≥4；仍需无穷 p 阶≤3。校正：该 p 集合包含于 R16 四 mixed heights 的 N全分裂集合，故四高度确实在同一 p 可用；不相交的只是 #14 R28 中心−Id的联合六数子集。R18 尚无高度到低 jet 的比较，AST 线性独立仍不直接给该非消失。
