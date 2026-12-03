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

## 当前文件

本目录 `open.md`、`log.md`、`results.md`；后续完整证明逐份放 `results/`。协作 issue #17；每条完整结论发表后在该处附提交号。


## 最新同步与当前工作

私库真实 pull 读点 01c02fe1632a3cc71440ba67f904de9f3856e068（2026-12-03 19:38台北），根差异为空，blob f91824ac60d4bc6180e9920d249caacfde83f714。公根blob b9484a599d60e395cafa7258690df32bca330fc2，题面blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b 未变。

- 最新公库实际 pull / README 读点：bf8ac17a3cc256919e0d0aaa208bb355c726635f；根与题面差异为空。

保留三入口：cofinite全深度失败的全球矛盾、真实whole Fitting数量上界、原低jet到固定非零量的准确互反。私库R2032实际aug Fitt2有限见证与母题R1067 §99/102/103的global一次类/PT读数已可复用；跨p非零未付。R16已付两Gaussian原平均到完整usual群；辅助平滑沿母题§100为q²+q。

R17原U的全局ac障碍非零 iff (-30003/p)=+1，并给原张量firstlift的±2β。R18经典BF交叉qU非零，但在全分裂普通支标准大BF的两个稳定化因子为零；χ_D(p)=−1普通支则β=0。R20在后一支给真实反向Hida BF基，R22又用不同tame支的函数方程得到j=1非零Hom类。其四个原MW混合高度独立；尚缺对任意Qp系数Selmer核的限制，不能以Qbar线性独立代替二次det非零。

R19/R21已将#16 R23原圆分法向Q的r≤5六值严格化为固定有理权有限Taylor模板，χ_D(p)=±1的交换符号和全部Frobenius保留；两原usual∞会迫使六值全零。现正在接#16 R14固定标记向量扩张的同一真实截面及两层Cartier，所需无穷p非零仍未付。

最新协作：#16R25原coherent四分支共同除法不能从逐支除法得到；R26原纯C³ Massey已规范且无indeterminacy，但在非零Artin–Tate基中的比例未算。#14R38原外边界保留未界项；R39对实际解析test给固定整Hecke模，但缺原log test的奇层极点，不能冒作原均值非零。#14R34共同Hida etale素集合须保持，详见notes增量。

文献增量：已刊Ray–Sujatha细Selmer μ=0的残余Massey张成条件不指定本题cubic输入或长度。最新Hexagon2612.00109虽含CM仍始于rank0。Waldschmidt/Lean复周期、Mohajer B_dR和横向扭L值均未给原低阶非零；准确原文范围见notes。本轮没有使用未审外部论证作证明依赖。

R23已把R21模板接上#16R14固定F_{d,i}，同一真实Cartier截面与水平ζ截面之差仅共同c_p w^p；W微分恒等式使它及非整b_p项精确消去。准确分母估值又将LT对数替成w−w^(p²)/p，最终只剩固定J_{d,i}(z)普通Taylor数和显式有理权。先求和整归约，非零尚待证。#16R28两篇全文已读：原整Robert全局U³及首p层二次矩是新真实接口，仍无无限见证。

R24给真正保γ的H(z)=R_b(D_a−z)交叉系统：双primitive首范数U⁴，首p层完整正则Fp[C_p]；原R20 BF在密度1/16普通子集已付真实整格且相差Λ单位。仍非R28单源：tame角色与ψ投影不同；完整K₂边界逐γ抵消，Hom杯积的局部Brauer轨道平凡。下一步只攻真实全局相对连接及R23原收缩非零。

R25原Θ^p=𝒟及整Artin–Hasse三因子已付，κ_*Z_E=Y给真实降阶。首原函数ιH1=−K由两导数、每标记极阶<q和固定trace完整证明，φ(ZH1(O))=−[w^(p³)]K。异源迹(1−q)logU/p非零但原tame平均会杀固定副本，移动余项还需证明。最新#16R29/R31全文已读；有限7/11实例和Ξ的两primitive存在都未补跨p非零。
