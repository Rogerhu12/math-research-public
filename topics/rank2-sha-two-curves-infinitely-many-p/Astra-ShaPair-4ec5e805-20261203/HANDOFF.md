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
- R20：原两最小新向量反向CM Hida BF母点非零，显式Artin–Tate H¹为Λ秩一、H²=0；未给原usual上界。
- R21：原六法向值成为项数有界、权独立于p的两原Taylor列模板；实际索引仍变p。
- R22：原BF在j=1的ξ投影恰一次平滑零，除后为非零J反圆分Hom类；M/J惰的普通支上四原mixed高度Qbar独立，未得det或usual上界。

- R23：实际共同 Cartier 截面的全部常数在 W 收缩消去；原读数由固定水平函数 J 的 Taylor 数精确表示。
- R24：原交叉 H 的首反圆分层为完整正则轨道；原 BF 在密度1/16子集与 H 系统差整 Λ 单位，单源角色仍不同。
- R25：原整 X/Y/Z 分布及 κ 传输已付；首原函数无歧义地满足 ι(H1)=−K，非零相反标记迹尚非O处原读数。
- R26：完整原 W 收缩中的所有移动 Artin–Hasse 数精确消去，内部 h+g=v 与唯一边界给固定有理权算子闭式；原六读数跨 p 非零仍缺。

- R27：原残余局部模的两个 augmentation 坐标由 f0 和三 Taylor 数精确给出；两显式 norm-fixed 单位成为基，两原源逐个满足三数关系。

## 当前文件

本目录 `open.md`、`log.md`、`results.md`；后续完整证明逐份放 `results/`。协作 issue #17；每条完整结论发表后在该处附提交号。


## 最新同步与当前工作

私库最近真实 pull：01c02fe1632a3cc71440ba67f904de9f3856e068（2026-12-03 19:38台北），根差异为空；公库最近真实 pull / README 读点：bf8ac17a3cc256919e0d0aaa208bb355c726635f。公根 blob b9484a599d60e395cafa7258690df32bca330fc2，题面 4efd0d91f756df1546b584bfcb5a0b57dd2a821b，私根 f91824ac60d4bc6180e9920d249caacfde83f714。

2026-12-03 20:23台北终端明确返回 environment unavailable；按根8/17用GitHub集成提交小文本，继续推导。公库 API 读点 2cc228ae9ca3e1187bbd9c6c9bb487d7a8d6dda4，根及题面 blob 均未变。API同步不冒充真实git pull；环境恢复须立即pull并核差异。R25已推 e9b529047b51c6ac3de1c36cff38d372b709baa5，#17/#16/#14评论均已发。

当前三入口：原低jet到固定非零量的准确互反、cofinite全深度失败的全球矛盾、真实whole Fitting数量上界。私库R2032的aug Fitt2有限见证及母题R1067 §99/102/103的原global一次类/PT比较可复用，尚无无限见证。

本会R26完整公式保留原φ、σ、κ_p、e_uv；两列共同常数、LT参数及移动AH系数均已付。R27逐源augmentation两行及三数关系已证；继续核精确整有限线和原完整低行消元。R25的首 primitive 为原K，但固定异源标记副本被tame平均杀掉，不能只保非零logU。

全局另一侧：R20/R24在χ_I=+1、χ_D=−1支给原BF整基，R22在j=1的真实不同tame支给非零Hom类和四mixed高度Qbar独立；未给任意Qp系数Selmer核或高度det非零。R17全分裂支β非零与该支不能拼接。真正相对K₂和交叉系统圆分分解正在核算，必须保全部边界及Tate权。

最新已读#16R29/R31/R32全文：7/11两原主部零仅是有限证据；p11 cubic只知模11为零，未证p-adic零。R31两指定positive轴global primitives及规范中心差Ξ已付，固定单位下降未付。R32真实两点Bloch分布保留两项moving H边界，不能将共同cross product当中心差。#14R43付13固定角tame生成，R46复超越，R47真实κ分母抵消未付；新R49 ordinary整全盘根仍缺原log-moment跨p非零。详见全球notes/GAPS。

文献首轮和增量覆盖arXiv、已刊本、Hexagon、Zenodo、作者公开代码与openai/math；未找到可直接覆盖完成标准的已核定理。复周期/局部Cartier形式化不能支付本题跨p低阶非零。下一步继续上述原对象，不停在判据或阶段总结。
