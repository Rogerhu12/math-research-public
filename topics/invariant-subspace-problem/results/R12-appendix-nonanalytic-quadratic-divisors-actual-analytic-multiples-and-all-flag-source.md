# R12 附录：非解析二次因子的真实右倍数、全旗强单位与平方源运输

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。

**状态：全部断言已证明。** 本稿给新外部来源 $P_\lambda=\lambda C+W$ 的真实有界二次因子关系，并支付全普通旗、有限放大及原 Banach 理想中的来源。它还明确：虽 $P_\lambda$ 与 $C$ 的有界主理想不可比较，把 $P_\lambda$ 乘到既有增生分母上仍不产生平方分子。这一后果使用一个实际有界右因子，不能仅凭形式首阶或非整除得到。

依赖[原 dyadic 平方整除](R12-appendix-explicit-dyadic-square-divisibility-and-new-closed-stable-commuting-domain.md)、[规范半值域的显式外部来源](R12-appendix-canonical-half-range-explicit-exterior-commutant-source-and-graph-core.md)、[全部固定解析因子](R12-appendix-fixed-analytic-factors-of-accretive-denominators-and-all-odd-head-orders.md)、[R88](R88-riesz-basis-bounded-multipliers-strong-closure.md)、[真实范数理想与全部乘子](R12-appendix-actual-norm-ideal-full-multipliers-quasimultipliers-and-common-inverse-core.md)。

## 1. 同一原 $W,Z$ 的全部有界因子

固定原 Haar 尾 $C=A^{(m_0)}$，记 $\mathscr A=C'$。
$\mathscr A$ 为交换代数。沿用同一旧来源
$$
W=\sum_{j\ge1}
\frac{2^{-j}}{\beta_{2^j-1}\sqrt{a_j}}C^{2^j},
\qquad W^2=C^2Z.
\tag{1}
$$
旧稿已经证明所有双和绝对范数收敛，
$$
W,Z\in\overline{\mathbb C[C]}^{\|\cdot\|},
\qquad W,Z\text{ 拟幂零},
\qquad W\notin C\mathscr A.
\tag{2}
$$
本稿不重复这些结论，也不更换参数。

对任意固定 $\lambda\ne0$，令
$$
P_\lambda=W+\lambda C,\qquad P_{-\lambda}=W-\lambda C.
$$
同一有界交换代数中的完整乘法给
$$
\boxed{P_\lambda P_{-\lambda}=C^2(Z-\lambda^2I).}
\tag{3}
$$
由于 $Z$ 拟幂零，$Z-\lambda^2I$ 是原范数闭多项式代数中的有界单位。因而
$$
Q_\lambda=P_{-\lambda}(Z-\lambda^2I)^{-1}
\quad\hbox{是实际有界的 }\mathscr A\hbox{ 元},
$$
$$
\boxed{P_\lambda Q_\lambda=Q_\lambda P_\lambda=C^2.}
\tag{4}
$$
(4) 不使用 $C^{-1}$、$P_\lambda^{-1}$ 或形式除法。$\lambda=0$ 不在本命题范围内；这里没有由极限推断 $W$ 的单射性。

## 2. 一般实际解析右倍数

称一个 $F\in\mathscr A$ 具有本节的来源，是指存在真实有界
$G\in\mathscr A$ 及固定非零解析芽 $f$，使
$$
FG=f(C).
\tag{5}
$$
这里解析芽是在原谱 $\{0\}$ 邻域定义的标量全纯函数；$f$ 不恒为零。

写
$$
f(z)=z^k u(z),\qquad k\ge0,\quad u(0)\ne0.
$$
$u(C)$ 是原有界单位。将实际右因子替换为
$\widehat G=G u(C)^{-1}$，得到
$$
\boxed{F\widehat G=\widehat G F=C^k.}
\tag{6}
$$
若 $k=0$，$F,\widehat G$ 互为有界单位。以下仍将这一情形包括在内。

原共同幂来源已付：对每个固定 $k$，有 $A_n\in\mathscr A$，使
$$
E_n=C^k A_n,\qquad \|E_n\|\le1,\qquad E_n\to I
\text{ 强*}.
\tag{7}
$$
$k=0$ 可直接取 $A_n=I$。原具体来源见
[全部幂共同倍数](R267-appendix-common-multiples-of-all-a-powers-and-non-uhf-strong-units.md)及[范数理想共同核心](R12-appendix-actual-norm-ideal-full-multipliers-quasimultipliers-and-common-inverse-core.md)。
结合 (6)，令
$$
H_n=\widehat G A_n.
$$
则每个 $H_n$ 真有界且属于 $\mathscr A$，并有
$$
\boxed{FH_n=H_nF=E_n,\qquad
\sup_n\|FH_n\|\le1,\qquad FH_n\to I\text{ 强*}.}
\tag{8}
$$
不要求 $\sup_n\|H_n\|<\infty$；本稿也不把它补成已付。

## 3. 全部普通旗和有限放大

设 $K_-\subset K_+$ 是原 $C$ 的任意闭普通不变旗。由原 R88 的有界强多项式逼近，每个 $\mathscr A$ 元均保持该旗。因此 $F,H_n,E_n$ 都有真实商算子
$F_Q,H_{n,Q},E_{n,Q}$，其中 $Q=K_+/K_-$。

在固定 Hilbert 代表空间 $K_+\ominus K_-$ 上，$E_{n,Q}$ 是 $E_n$ 的压缩，伴随也是 $E_n^*$ 的相应压缩。故 (8) 给
$$
F_QH_{n,Q}=H_{n,Q}F_Q=E_{n,Q}\longrightarrow I_Q
\text{ 强*},\qquad \|E_{n,Q}\|\le1.
\tag{9}
$$
若 $F_Qx=0$，则
$E_{n,Q}x=H_{n,Q}F_Qx=0$，取强极限得 $x=0$。
又 $E_{n,Q}Q\subset\operatorname{Ran}F_Q$，故 $F_Q$ 稠密值域。因此
$$
\boxed{F_Q\text{ 在每个非零普通旗商上都是准亲和。}}
\tag{10}
$$

同一证明适用于任意固定有限放大 $C^{(d)}$ 的任意普通不变旗：
每个对角放大 $F^{(d)}$ 仍由同一多项式序列强逼近，(7)--(9) 对角放大后保持收缩强*来源。这里不把一般矩阵交换子自动称为原对角乘子。

特别，取 (4) 中的 $F=P_\lambda$，$k=2$，即可得到 $P_\lambda$ 的全部上述结论。这是从实际原因子支付的全旗来源，不是把此前全 $H$ 上的准亲和性自动下传。

## 4. 原范数理想中的稠密乘子像

使用已经建立的具体 Banach 理想
$$
\mathcal B=\overline{L\,\mathscr A}^{\|\cdot\|},
$$
其中 $L=Z_{\rm acc}^{-1}$ 是旧实际增生行的逆。这里
$Z_{\rm acc}$ 与 (1) 的 $Z$ 是不同的已定义算子，不混记。
既有定理给出 $M(\mathcal B)=\mathscr A$，以及
$$
\overline{C^k\mathcal B}^{\|\cdot\|}=\mathcal B
\qquad(k\ge0).
\tag{11}
$$
(6) 的全部因子都是实际乘子，故
$$
C^k\mathcal B=F\widehat G\mathcal B
\subset F\mathcal B\subset\mathcal B.
$$
由 (11)，得到
$$
\boxed{\overline{F\mathcal B}^{\|\cdot\|}=\mathcal B.}
\tag{12}
$$
特别 (12) 适用于每个 $P_\lambda$。

若 $v\in\mathcal B$ 本身生成范数稠密主理想，即
$\overline{v\mathcal B}=\mathcal B$，则
$$
\overline{Fv\mathcal B}
=\overline{F\mathcal B}
=\mathcal B.
\tag{13}
$$
所以 $Fv$ 是同一 $\mathcal B$ 内的真实稠密分母。这里只把
$F$ 称为有稠密乘子像的乘子；没有在未证明 $F\in\mathcal B$ 时将 $F$ 自身写成 $\Omega(\mathcal B)$ 的元素。

## 5. 原平方分子的实际有界运输

固定 $\operatorname{Re}\theta>0$，沿用 $P_\theta=Z_{\rm acc}^{-\theta}$。
若 $F$ 具有 (5) 的实际来源，假设有 $Y\in\mathscr A$ 满足
$$
Y^2=C(FP_\theta)^2.
\tag{14}
$$
只乘上 (6) 已付的同一有界 $\widehat G$，即有
$$
(Y\widehat G)^2=C(C^kP_\theta)^2.
\tag{15}
$$
所有乘法在交换的原有界代数中合法。已刊固定解析因子定理排除 (15)，所以
$$
\boxed{\text{具有 (5) 的 }F\text{ 均不能使 }FP_\theta
\text{ 获得原有界平方分子。}}
\tag{16}
$$
特别，(4) 使 $F=P_\lambda$ 的 (15) 恰为
$(YQ_\lambda)^2=C(C^2P_\theta)^2$。这不是仅凭
$P_\lambda$ 的形式首阶或外部模型的平方目标推断。

同样，若 $S$ 是原 $C$ 的稠密闭稳定平方根，则
$$
\operatorname{Ran}(FP_\theta)\not\subset\operatorname{Dom}S.
\tag{17}
$$
直接的来源证明是
$$
C^kP_\theta=FP_\theta\widehat G,
$$
所以相反包含将使 $\operatorname{Ran}(C^kP_\theta)$ 进入同一根域，与前稿矛盾。也可令 $Y=SFP_\theta$：它全域闭因而有界，原有界强多项式逼近保持 $\Gamma S$，付清 $\mathscr A$ 的实际域交换及 (14)。没有只据形式对易相乘无界算子。

由 (10)，$FP_\theta$ 准亲和。其规范半值域模型若有有界平方根，完整外部来源定理将产生 (14)，故同样被排除。

## 6. 两个原主理想的准确关系

旧 $W\notin C\mathscr A$ 立即给
$$
P_\lambda\notin C\mathscr A,\qquad
P_{-\lambda}\notin C\mathscr A.
\tag{18}
$$
反方向也不能成立。若 $C=P_\lambda A$，其中 $A\in\mathscr A$，
则乘 $P_{-\lambda}$ 并用 (3)，有
$$
C P_{-\lambda}=C^2(Z-\lambda^2I)A.
$$
消去单射 $C$，得
$P_{-\lambda}=C(Z-\lambda^2I)A$，违反 (18)。因此
$$
\boxed{C\notin P_\lambda\mathscr A.}
\tag{19}
$$
所以 $C\mathscr A$ 与 $P_\lambda\mathscr A$ 不可比较，但
$$
C^2\mathscr A\subsetneq P_\lambda\mathscr A,\qquad
P_\lambda P_{-\lambda}\mathscr A=C^2\mathscr A.
\tag{20}
$$
这些都是原全部有界交换子中的真实理想关系，不是仅在喷射环中的形式现象。

## 7. 后继范围

本文同时付清新非解析因子的全旗、强单位及范数稠密来源，并证明它们仍属于可以运输回固定解析因子费用的类。一般非解析 $F$ 未必具有 (5)，不能把非零形式首阶擅自提升为实际有界解析右倍数。

任何后继同分子构造仍须明确它的有界因子和真实定义域。本文没有构造原 $Y^2=CP^2$，也没有解决普通 ISP。
