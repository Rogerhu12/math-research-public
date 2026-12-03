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


## 最新同步与下一块

多次中断后，显式 /tmp 工作目录已恢复。两库重新浅部分克隆，恢复终端提交；R7曾按根8/17以小文本API发表，其余已发表结果均在远端。私库真实pull读点6140572eaf2286001b933f4c4d34798c60fa9f8b（2026-12-03 17:10台北开始的本轮pull），根blob f91824ac60d4bc6180e9920d249caacfde83f714 未变。公根blob b9484a599d60e395cafa7258690df32bca330fc2，题面blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b 未变。

- 最新公库实际 pull / README 读点：cf142f1f5d31d2116dc0f668f3057f3062ef9129；根与题面差异为空。

后续集中三项替代入口：(a) cofinite全深度失败的全球矛盾；(b) 原迹或rank0辅助B的whole λ核增长上界，惰素原范数费用已由私库R2025付成floor(h/2)；(c) 原signed低jet的非零固定点互反律。#16已付固定曲面原迹，#14 R12已证generic曲率非零，故不再把这两处列成待补接口。原single-disk负权积分与完整正权beta尾已由R12付清；当前核原单辅助素数Robert导数的跨p非零，普通支核真实Kato类在(S)处原始性；不能将已知MW非退化块当作全Selmer上界。

私库 R2032 已发表且读全文：原通常主部有限 iff 某层 actual aug Fitt2 非零；惰素预算每层自动满足，跨p非零仍未证。新节点与#14 R17见 notes/GAPS-supplement-r2032-r17.md。

最新全局增量：#14 R18–R20已付共同节点及保整格Hankel转移，但额外保证增益只有O(n)；私库R2031未给本题CM原非零。指定来源新作者稿审计可直接复用，见两份0830增量notes。

本轮文献增量：Sano相关四篇2026预印本的范围和BSS II正式出版状态，详见 notes/literature-sano-20261203.md；未将新插值等式或全系统原始性当作指定低阶分量非零。

最新协作输入：R16已将#14 R27的原中央Cauchy平均接到整个通常Selmer；参考整线和全部周期抵消已付，当前须证明两平均在无穷惰p不同时零。#16 R17（ceeab22f）独立给同一原交叉U=ε^(−15360)，类数40、8；其全函数传播仍不把乘积角色换成原低jet。#14 R28的另一CM型Katz非零未识别为原I。新稿WXX/FW的适用与母题先例详见 notes/literature-central-mixed-weight-bridge-audit.md。

R16辅助平滑因子已按母题R1067 §100更正为q²+q；旧q²+q^(−1)同为模p的2，结论不变。该文件§99/102/103的原global前两jet和PT身份已读，k≤2亦足够通常有限，作为比Iθ非零更宽的已登记入口保留。
