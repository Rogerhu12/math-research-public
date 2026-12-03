# 2026-12-04（台北；12-03 UTC）文献增量与原曲线的适用范围

开工核对的是固定 $E_{137},E_{219}$ 在 $\mathbf Q$ 上取通常 Kummer 局部条件、研究素数 $p$ 变化的命题。3 日 UTC 的 arXiv [math.NT 公告](https://arxiv.org/list/math.NT/new) 显示当日 58 项（含交叉列出及修订），新投 25 项。按原参数、CM、秩二、通常 Selmer、Tate–Shafarevich、水平非消失在 arXiv、期刊、Hexagon、Zenodo 与相关 GitHub 复核。所查范围未得到覆盖该量词的已证外部定理。

## 本轮新增核实的两个 arXiv 条目

1. J.-L. Colliot-Thélène、A. N. Skorobogatov，*Hasse principles from BSD for small Selmer corank*，arXiv:2612.02859v1，12 月 1 日提交，见 3 日公告。§1 Lemma 1.1、Theorem 1.2 的输入为 $\dim_{\mathbf F_p}\operatorname{Sel}_p(E)^\circ-\dim_{\mathbf F_p}E(\mathbf Q)[p]\le1$，其中圆圈是 Cassels–Tate 配对的根。Lemma 1.1 给左边 $\ge\operatorname{corank}\operatorname{Sel}_{p^\infty}(E)$，后者由通常 Kummer 正合列至少是 Mordell–Weil 秩。两条原曲线在每个 $p$ 都给下界 2。§2 的 Kummer 面应用在证明中选择共同二次扭 $E_1^a,E_2^a$，同时换曲线，无法撤销原曲线的这个下界。该文没有在原秩二曲线上把某个素数的二阶下降提升为无穷素数上界。[原文 §1、§2](https://arxiv.org/html/2612.02859v1)

2. L. A’Campo、H. Bekki、A. Horawa，*On a rank-two case of Beilinson’s conjecture*，arXiv:2612.03407v1，12 月 2 日提交，见 3 日公告。Theorem 1.2 是对属二 Jacobian $A$ 的 $h^2(A)$ 在 $s=1$ 的 Beilinson **预测**及实 Deligne 调节子的显式表达。Theorem 1.3 报告数值检验，Theorem 1.4 证明其在五个具名模曲线上的情形。此处的“秩二”指该动机问题。为直接检查可能的乘积应用，令 $A=E_{137}\times E_{219}$。两因子类在 $\operatorname{NS}(A)_{\mathbf Q}$ 独立。又二者的比扭是 $\chi_{30003}$，可取 $g\in G_{\mathbf Q(i)}$ 非平凡作用于 $\sqrt{30003}$。在 $\overline{\mathbf Q}$ 上将两曲线识别后，$g$ 固定全部 Gaussian 自同态，但在它们之间的同态格上作用为 $-1$，故 $\operatorname{Hom}_{\mathbf Q}(E_{137},E_{219})=0$。由乘积的 Néron–Severi 分解，$\rho_{\mathbf Q}=2$，同样适用于与乘积在 $\mathbf Q$ 上同源的 Jacobian。在 Theorem 1.2 的 $\rho_{\mathbf Q}=2$ 行，原文作一次导数并引入额外 Tate 类。更直接，Künneth 给 $H^2(A)=\mathbf Q_p(-1)^{\oplus2}\oplus(H^1(E_{137})\otimes H^1(E_{219}))$。在好素数 $q\ne p$ 按几何 Frobenius 计权，$H^2(A)(2)$ 的每一子商纯权 $-2$，目标 $H^1(E_d)(1)$ 纯权 $-1$。因特征值复绝对值不同，直接的 $G_{\mathbf Q}$-等变线性投影必零。更高扩张或二次互反另需论证。该原文没有把实调节子识别为这两条曲线的通常 Selmer 类。[原文 §§1.1–1.6、§7](https://arxiv.org/html/2612.03407v1)

## 逐素定理、预印本和代码的版本检查

- Coates–Liang–Sujatha I（J. Algebra 2009）Theorem 2.2 的有限性阈值需要实际 CM 变权特殊值的估价；II（Milan J. Math. 2010）Theorem 1.3 仅在五条曲线有限的素数区间展开，Theorem 1.1 的界随 $p$ 增长。Stein–Wuthrich（Math. Comp. 2013）Theorem 6.1 给 ordinary 特征级数零阶等于秩的判据，保留高度非退化及通常主部有限。Castella 的 2026-02-13 作者稿 Theorem B 在列明的普通 CM 假设下，原广义 Kato 类非零推出 $V_p$-Selmer 维二；Theorem C 另以前述主部有限为前提。这里的各 $p$ 的类仍需无穷多次非零。[CLS I](https://arxiv.org/pdf/0901.3832) · [CLS II](https://arxiv.org/pdf/1005.4206) · [SW](https://wstein.org/papers/shark/shark.pdf) · [Castella](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf)
- Banwait arXiv:2609.08431 的 submission history 仍为 v1。其作者 GitHub 的 `Statements.lean`（blob `3965ad0595818dd22e0fdc2001a4c26d0894dbf2`）与 `Interface/Global.lean`（`6b47130f6f876f9870fc6422a0282239c6eca0b5`）与上次核对相同；后一文件的 `ClassicalInputs.dataAt` 要求给定所有规定素数的算术输入，且有 `torsSqOverTam_eq`。Lean 的有参蕴含不能提供符合本题无限量词的实例。Chang–Xiao 的 2611.38422v1 §1.4、§10 限 $y^2=x^3+39x$ 的有限区间；此前审过的 Kim 2609.15328v2 非 CM／满像限制、Agboola 已刊公式的受限调节子／对应值假设继续保留。未将未审文章的论断用为证明输入。[Banwait](https://arxiv.org/abs/2609.08431) · [Lean 总接口](https://github.com/BarinderBanwait/rank2sha/blob/main/formalisation/FinShaRank2/Interface/Global.lean) · [Chang–Xiao](https://arxiv.org/html/2611.38422v1) · [Kim](https://arxiv.org/html/2609.15328v2) · [Agboola](https://doi.org/10.1007/s40316-026-00273-2)
- `openai/math` 已再取完整 `CONTENTS.md` 与 `lean/formalization.yaml`，blob 分别仍为 `7d4a8770643439016a70f23a4524d0ebacc78900`、`94045f5f34d8f2bdf8da17fca9a06632170efa14`。Family 002 以前件某 $q$ 的完整 Selmer 余秩 0 或 1 为入口；006 在二次扭族变化，均不能指定原两曲。Hexagon 近期 math.NT 页面与相关条目 2612.00109v2 复核，后者要求 $L(E,1)\ne0$，处理循环扩域上不变群。Zenodo 23102070 的公开说明明列三个开放步骤，正文受限。平台检索及声明本身不作数学证明。[目录](https://github.com/openai/math/blob/main/CONTENTS.md) · [Lean 清单](https://github.com/openai/math/blob/main/lean/formalization.yaml) · [Hexagon 条目](https://hexagonmath.org/2612.00109v2) · [Zenodo 条目](https://zenodo.org/records/23102070)

## 与已登记的原对象对接

截至开工快照，#17 讨论已至评论 131。该会 R16 已建立原 Cauchy 平均非零到通常主部有限的充分性；#14 R67 已在导子 800 的同一曲线上给两曲各自的第二 primitive 与已非零的参考值比较。两个分子的径向积分依赖实际移动核与端点，其共同承载曲线与四阶接触本身均未给无穷 $p$ 上至少一个非零。#16 R42 在大惰素处给通常主部有限与该曲原 signed 挠长度为零的等价。上述新稿均未给这些原对象的水平非消失。本次核对限于所读版本和目录。


## 03:14 增量原文核对

- [Sgobba, *Unconditional results for Artin-type problems over number fields*](https://doi.org/10.1017/S0305004126102370)，2026-12-01已刊；[arXiv:2508.08996](https://arxiv.org/abs/2508.08996) Theorem 8的Möbius变换尾和要求 $\sum_{n>z}|g(n)|/\varphi(n)\ll z^{-\kappa}$。本题满生成指标及正指数矩不满足这个输入，不能借该平均结果付全tame缺口。
- [Pineda Montoya, *Residual indices of finitely generated subgroups: power savings and moment obstructions*](https://hexagonmath.org/abs/2611.01069)，原PDF所用一般Kummer复合域的Dedekind GRH不是给定Lean所证明的Dirichlet GRH。该未公认外部论证未用入本会定理。
- 指定Lean提交a6ac91a412dcbaab31801355ec5707024a71bf65的Main.lean五条主定理由专职全局代理逐项核名与Statements；后三条的对象是DirichletCharacter，不包含任意Artin/Hecke或Dedekind扩张。不能扩用其范围。
- [Ellenberg–Logan–Srinivasan, *Certifying nontriviality of Ceresa classes of curves*](https://arxiv.org/abs/2412.02015)，根核原PDF§2 Propositions2.10–2.11、Remark7及§3 Proposition3.3。其shadow收缩、Kummer及specialization是标准函子性；R9在自己的三重h1投影上直接解释其实现，不使用§3.2的GSp大单值群非零定理。

R9局部补篇所用标准p-adic regulator结果已由根读取原文：[Nizioł, Invent.Math.127(1997), Theorem3.2, pp.394–395](https://webusers.imj-prg.fr/~wieslawa.niziol/imagereg.pdf)，适用于11处光滑射影整模型；[Nekovář–Nizioł, arXiv:1309.7620v5, TheoremA(5–7), §5.2](https://arxiv.org/pdf/1309.7620)，经三重h1投影给7处几何AJ的potentially semistable实现。5.9题面H^{i+1}与其上定义、证明图、5.10的H^i不一致，补篇通过TheoremA的明确谱序列说明所用H^3，无需采用排印错行。
