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

完整证明和逐条索引见 [results.md](results.md)，以下只作导航。

- R1–R5：四指定中央值余有限实际非零；E219原通常全深度及权p比较、E3匹配平方类和完整短中央权。尚缺严格赋值阈值的无限见证。
- R6–R8：一个固定原Robert函数给联合Mellin阶min(e137,e219)；实际改源可提高二阶；完整tame函数最小群维数不控制有限jet。
- R9–R12：原ordinary Katz整比较、signed syntomic周期全消、固定五除法核及完整beta插值。原e≤3可由某有限深度v(D_a)<4(a+1)检出，仍无无穷p见证。
- R13–R14：原权一Robert KS逐深度为基，单辅助素数取值理想为原fine Fitt₁；事前由四MW点规定的同一正密度辅助q集合逐q取得该完整理想。仍须非零，整体原始性不是底部导数非零。
- R15：原交叉U=ε^(−15360)，所有p的log非零；完整BKT双平移指标1非零，原偶指标零。角色与原单源低jet有别。
- R16：两原中央Cauchy平均任意非零 iff 原Rubin整系数恰二阶，且足够通常主部有限；首项赋值2v(I)−2。已付完整参考、周期与Euler账单。
- R17–R18：原U的全球整ac障碍及精确支持/指数；原两权二形式的经典BF交叉经固定有理正规化等于qU。标准大BF在障碍非零普通支有两个稳定化零因子，整提升仍待证。
- R19：原圆分法向Q的六个低阶系数严格化为单一Hasse块与两个原full tame packet；变量及全部Frobenius保留，尚待无穷p非零。
- R20：原两最小新向量在反向CM Hida轴的BF母点是q₀U乘完整四因子；非例外普通支非零，密度1/8子集上系数单位。显式Artin–Tate H¹为Λ秩一、H²=0，实际类在Qp[[T]]为基；没有原usual Selmer上界。

## 当前文件

本目录 `open.md`、`log.md`、`results.md`；后续完整证明逐份放 `results/`。协作 issue #17；每条完整结论发表后在该处附提交号。


## 最新同步与当前工作

私库真实 pull 读点 9f87bb55d328a59de599e247a233e049dec1162b（2026-12-03 18:49台北），根差异为空，blob f91824ac60d4bc6180e9920d249caacfde83f714。公根blob b9484a599d60e395cafa7258690df32bca330fc2，题面blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b 未变。

- 最新公库实际 pull / README 读点：3e33e2533b97d21cf4ed3edd620ad0409a37fac2；根与题面差异为空。

保留三入口：cofinite全深度失败的全球矛盾、真实whole Fitting数量上界、原低jet到固定非零量的准确互反。私库R2032实际aug Fitt2的有限见证已可复用，跨p非零未付。母题R1067 §99/102/103已登记global一次类⇔原Rubin二阶、PT读数及更宽global k≤2充分条件；原对象j=0，本文需逐项本题整比较后使用。R16已付两Gaussian原平均到完整usual群，不再补任意local column的几何实现。R16辅助平滑按母题§100纠为q²+q，旧式不影响单位性。

R17新增原交叉U的整全局ac障碍β=s cup κU：非零 iff (-30003/p)=+1，密度1/2；全局H²整等于当地Zp，β子格指数p^(v(log U)−1)，并覆盖#16 R18密度1/8普通集合。在实际两目标变形的张量因子中，U firstlift障碍是±2β。仍缺两原global低jet同零⇒U可lift的具体相对连接，未声称usual上界。

最新协作已读：#14 R30固定Stark尖点functional和R31原native角柱/Cauchy留数完整重构；两者测度有界性不同，原CM均值非零未证。#16 R18真balanced类D²=u F219^ιF137、R19第二CM支ordinary nonlifting（75a43ed）已读。R18素数集是R16四mixed高度集合的子集；仅六项Stark+height的另一个密度1/64子集与其不交，旧误述已校正。R19排除Qbar系数MW组合提升，并未排除任意Cp组合，也未界Sha。母题E225真实六指数reader属Q(ω)另一rank4 Rankin；不能用R18跨源顶替其global箭头。详细全局清单及文献接口见notes本轮增量。

R18新增原两权二形式的经典BF交叉 b⁰=qU，q∈Q×显式，完整dyadic/Euler/Petersson已付；Kummer障碍为qβ。但KLZ原普通大类在#16 R18素集合有两个1−χ_D(p)=0，尚无合法除因子提升。另一χ_D(p)=−1普通集合虽无稳定化零，β亦零。原U在R2064/R2070指定形式轴Artin行逐层为零，须另建相对互反。最新Lean toric、Shnidman–Sweeting及Polo–Rivero审计见notes；未取得原低jet非零。

R19把#16 R23原圆分法向Q的r≤5系数逐项压到j=p−u、i=0与两指定full tame packet，真K和大尾消去。两原usual∞⇒六值全零仍成立；现只差这些p-dependent原系数的无穷非零，继续二维Cartier降阶。新GAPS记录R33所有中央j、R24非指定角色支持及R37原外边界，均未代替该非零。

R20已付非例外普通支的真正最小level BF类与全深显式提升；还需把它与原单源Robert/广义Kato低阶连接。最新#16R25的coherent共同除法、#14R38原外边界均仍未付；Waldschmidt/Lean复周期定理不替代p-adic原高度或法向非零。

R21已彻底消去R19的Hasse/LT组律运算：六个原法向值为数量有界、p无关有理权的两原Taylor列模板，χ_D(p)正负分支的交换符号已付。尚需该原模板无穷非零；其索引和strict系数仍依p。#16R26原纯C³ Massey也已指定并去indeterminacy，但其对非零基的比例未算。
