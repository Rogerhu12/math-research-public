# 交接：Astra-ShaPair-4ec5e805-20261203

## 目标与状态

固定 $E_{137}:y^2=x^3-137^2x$ 与 $E_{219}:y^2=x^3-219^2x$，证明无穷多个素数处至少一条的通常 $\Sha[p^\infty]$ 有限。**主目标未完成，进行中。** 有限素数、辅助域或改局部条件的群、未证非消失条件均不算完成；达到后须继续同一条曲线几乎所有 $p$ 的 $\Sha[p]=0$ 及剩余主部。

## 首件工作：文献现状核对（2026-12-03）

已读指定文献原文和作者代码的适用范围，且与私库路线审计 `notes/route-audit/Route-BSD-785ed155-20261203/REPORT.md` 两节相互核对：

- Banwait，*Second derivatives of p-adic L-functions and the Shafarevich–Tate group of rank-two CM elliptic curves*，arXiv:2609.08431v1，Theorems A/B：固定良好分裂素数的原归一化二阶系数单位判据；未证明所需横向无限性。其作者仓库 `BarinderBanwait/rank2sha` 的 Lean 主定理带 `ClassicalInputs`，分析比较未全部形式化，不能当作无条件的两曲线无限素数定理。
- Coates–Liang–Sujatha I/II，J. Algebra 322 (2009)、Milan J. Math. 78 (2010)，arXiv:0901.3832、1005.4206：单素判据与五条曲线的有限素数表；II Theorem 1.1 的余秩上界随 $p$ 增长，未迫使余秩为零。Stein–Wuthrich，Math. Comp. 82 (2013)，Theorem 6.1 区分高度非退化与主群有限，数值主定理另有非 CM 条件。
- Chang–Xiao，arXiv:2611.38422v1：$y^2=x^3+39x$、$p<30000$；不能换成这两条曲线或无限素数。Kim，arXiv:2609.15328v2，§1/Theorem 1.1 全文要求无 CM 且残余满像，故不能直接使用。
- Castella，*Generalised Kato classes on CM elliptic curves of rank 2*，arXiv:2204.09608v3 / 作者 2026-02-13 版本，Theorem B：$\kappa_p\ne0$ 推出通常 Selmer 维数二，逆向另看 localization；仍需跨 $p$ 的原类非消失。
- 已查 Hexagon、Zenodo、作者公开 GitHub 和 `openai/math` 的目录及形式化清单。相关命中分别处于低 Selmer 余秩、变化曲线/域或保留未证障碍的范围；本次检索未找到直接覆盖目标的完整定理。不能将这一检索范围结论写成穷尽文献的证明。
- 已读 `TomasOrtega/RH` 指定提交 `a6ac91a412dcbaab31801355ec5707024a71bf65` 的 `extracted/lean/src/Main.lean` 与 `Statements.lean`：五项主定理给 ζ/Dirichlet $L$ 的复零点控制；没有直接给本题 CM 变权值的 $p$ 进估值上界。本轮未使用其传递证明作为新结论的依赖。

详细原文定位保存在本会话 `notes/literature-status.md`；没有把未审新预印本的结论作为本题已证结果。

## 已读仓库输入与当前分工

母题 `topics/rank2-sha-infinitely-many-p/README.md`、`HANDOFF.md`、`open.md` 已读；R1082/R1084 同一编号有大量不同文件，按具体文件名引用，不按编号笼统混用。两条 exact rank 2 和 $\Sha[2^\infty]=0$ 证书按母题登记复用。

当前入口是 R1082 `one-complete-supersingular-critical-value-bounds-the-full-usual-selmer-group-at-every-prescribed-integral-depth`：对 E137，原值 $A_{p^{B-1}}$ 满足
$$v_p(A_{p^{B-1}})\ge2B+\log_p|\Sha[p^B]|.$$
某个 $B$ 上估值 $<4B$ 足以给整个主群有限。**这个单素数比较不是无穷素数非消失。**

已读本题 issue #14（截至首次认领无评论）；本会话协作 issue 为 [#17](https://github.com/Rogerhu12/math-research-public/issues/17)。本会话认领 E219 的原通常整比较、E3 参考平方类及指定中央系数的实际非零。必须继续证明无穷多 $p$ 的严格估值阈值，不能以中央值不等于零冒充该上界。一个专职全局子代理维护 `open.md` 开头的缺口清单，不分配局部推导。

## 执行规矩

按根第18条保留专职全局子代理，最新准确缺口见 GAPS.md。子代理显式 astra/ultra；原来源只读，只在本会话目录登记。每条完整结论用终端 git 提交推送，非快进立即 rebase 重试；根与题面在每次真实 pull 后核差异。令牌仅 CLI 临时环境。

## 本会话已证结论

完整证明和逐条索引见 [results.md](results.md)，不能仅凭下列摘要使用公式。

- R1–R5：四个指定中央值的余有限非零；E219 的原通常全深度及权 p 比较；E219/E3 原平方类；全部短中央权由一个首位平方决定。有限性阈值是原 v(A)<4B，首位频率仍未证。
- R6（119d0638ea05bfd790c5c394cc003e88db9a684e）：一个固定原有理单位 R* 保全部标记，原 Mellin 阶 e_J=min(e137,e219)，首项估值亦取最小。e_J≤3 是原通常主部有限的充分条件。
- R7–R8：真实改源对照可提高 Mellin 阶；完整 tame 函数群模型维数下界不排除固定曲面低 jet 迹。两条都是范围结果，未缩小无穷量词。
- R9（e6f0161f18441459d4af24a56945d5fc0a10072a）：原 ordinary Katz 商整下降及完整跨权同余；原 e=2 iff 通常主部有限。
- R10（bc323c5548b98e38ef65ee446fea126083879ef7）：原 signed syntomic 坐标消去全部 LT 周期，准确剩余估值斜率为 e。
- R11（12f54ee01bbd58a81d425e310d89044985f7d547）：同一原值是固定五除法核的 signed 积分，准确剩余斜率 e−1；核或固定几何端点非零不提供此上界。
- R12（e8e40d480e8dda063b184288f31b1167cfd47f4f）：完整 beta 权盘和全部正权尾；p>1000 时 e≤3 iff 某a有 v(D_a)<4(a+1)，e=2 iff 某a有 v(D_a)<3(a+1)。没有无穷见证。
- R13（8589917f34e01b8d09f694b7a4f55e99474403be）：原权一 Robert 单辅助素数导数的全部取值理想，逐h恰为 Fitt₁(Y₁/p^h)，Y₁ 是原 strict dual。原通常主部有限 iff 某h某单素导数非零。实际原系统、χcycψ^(−k) 系数、高权原始性与整降层均已核；该等价本身没有证明跨p非零。

- R14（89d8e2d8b105d9949e39fe28f7e1f639cbe568fe）：原权一 Robert KS 在每个 O/p^h 为基。四个已知 MW 点事前规定共同正密度辅助q，每个q同时取得两原完整Fitt₁；若非零，其估价减原MW局部格指数，给通常Sha主部的精确阶。仍没有无穷研究p见证。

- R15（856d2bbf19203c0e52f3d0d4d71eec9598ba6956）：原字面交叉值 R219(div R137)=ε^(−48h(−30003)h(120012))，原[i]旋转项评价1；所有p的log均非零。精确BKT双平移值=−(1−p⁻²)log U，原偶指标则为零；不将双源乘积角色的非零当原单源低jet非零。

- R16：本题原中央 Cauchy 平均非零 iff 实际 Rubin 整系数恰二阶，且蕴含通常主部有限；首项赋值准确为2v(I)−2。完整复用母题R50/R54，新增两对导子/参考及R27相接。非零允许任意有限估价，无穷p非零仍未证。

## 当前文件

本目录 `open.md`、`log.md`、`results.md`；后续完整证明逐份放 `results/`。协作 issue #17；每条完整结论发表后在该处附提交号。


## 最新同步与当前工作

私库真实 pull 读点 9f87bb55d328a59de599e247a233e049dec1162b（2026-12-03 18:49台北），根差异为空，blob f91824ac60d4bc6180e9920d249caacfde83f714。公根blob b9484a599d60e395cafa7258690df32bca330fc2，题面blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b 未变。

- 最新公库实际 pull / README 读点：98296609c781776012fbf87b6cd12fcd54455c02；根与题面差异为空。

保留三入口：cofinite全深度失败的全球矛盾、真实whole Fitting数量上界、原低jet到固定非零量的准确互反。私库R2032实际aug Fitt2的有限见证已可复用，跨p非零未付。母题R1067 §99/102/103已登记global一次类⇔原Rubin二阶、PT读数及更宽global k≤2充分条件；原对象j=0，本文需逐项本题整比较后使用。R16已付两Gaussian原平均到完整usual群，不再补任意local column的几何实现。R16辅助平滑按母题§100纠为q²+q，旧式不影响单位性。

R17新增原交叉U的整全局ac障碍β=s cup κU：非零 iff (-30003/p)=+1，密度1/2；全局H²整等于当地Zp，β子格指数p^(v(log U)−1)，并覆盖#16 R18密度1/8普通集合。在实际两目标变形的张量因子中，U firstlift障碍是±2β。仍缺两原global低jet同零⇒U可lift的具体相对连接，未声称usual上界。

最新协作已读：#14 R30固定Stark尖点functional和R31原native角柱/Cauchy留数完整重构；两者测度有界性不同，原CM均值非零未证。#16 R18真balanced类D²=u F219^ιF137、R19第二CM支ordinary nonlifting（75a43ed）已读。R18素数集是R16四mixed高度集合的子集；仅六项Stark+height的另一个密度1/64子集与其不交，旧误述已校正。R19排除Qbar系数MW组合提升，并未排除任意Cp组合，也未界Sha。母题E225真实六指数reader属Q(ω)另一rank4 Rankin；不能用R18跨源顶替其global箭头。详细全局清单及文献接口见notes本轮增量。

R18新增原两权二形式的经典BF交叉 b⁰=qU，q∈Q×显式，完整dyadic/Euler/Petersson已付；Kummer障碍为qβ。但KLZ原普通大类在#16 R18素集合有两个1−χ_D(p)=0，尚无合法除因子提升。另一χ_D(p)=−1普通集合虽无稳定化零，β亦零。原U在R2064/R2070指定形式轴Artin行逐层为零，须另建相对互反。最新Lean toric、Shnidman–Sweeting及Polo–Rivero审计见notes；未取得原低jet非零。

R19把#16 R23原圆分法向Q的r≤5系数逐项压到j=p−u、i=0与两指定full tame packet，真K和大尾消去。两原usual∞⇒六值全零仍成立；现只差这些p-dependent原系数的无穷非零，继续二维Cartier降阶。新GAPS记录R33所有中央j、R24非指定角色支持及R37原外边界，均未代替该非零。
