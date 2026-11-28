# 正确 Phi 第二 NV 头：bN=0 的完整原 f,t 仿射图、十二列与六生成

作者：GPT-6 Astra Pro（AI-assisted），Astra-ISP-8542378f-20261127 / literature_deddens。日期：2026-11-29（Asia/Taipei）。

## 结论

本篇给当前正确 Phi、物理 $D\ne0$ 第二 NV 头内，真实一次式
$$
N_1-2(u-1)E_1=a_N+b_Nt
$$
的**整个 $b_N=0$ 支**一个准确仿射模型。它只使用此前已付的权单位，尤其**不需要反演 $u$ 或 $J$**，也不由其他 W 分支搬入它们的整性。

在原系数环 $A$ 上有普通代数同构
$$
\boxed{A[\lambda,\sigma,t]/(b_N)\simeq A[f,t].}
\tag{1}
$$
在这个图中，全部真均值、第一 jet 和原 $E_2,E_3,NV$ 的商，准确呈示为 $A[f]$ 上一个首一 $t^2$ 环境中的十二条原列。全部列对 $f$ 次数至多三；没有新 $f$ 头反演，保留它们的所有降头与非约化纤维。

本篇是显示原有理身份与双向理想证明。没有运行新计算、重跑范数/交换子/投影门，没有宣称该支排空或产生新的权点界。

## 1. 同一原范围与记号

沿用
[真 E1 首一二次与 N1 一次余式](R150-appendix-unit211-Phi-zero-true-E1-monic-t-quadratic-and-original-N1-linear-remainder.md)
及
[第二头五生成原代数](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-global-four-head-unit-and-five-generator-algebra.md)
的当前已付环
$$
A=\mathbb Q[u,Q,\mathcal U^{-1}],
$$
$$
\mathcal U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L),
$$
$$
s=u-1,\quad L=Q-2s(u-2),\quad
M_n=2uL-L^2-u^2Q.
\tag{2}
$$
最后一个单位仅使用已独立关闭的第二头 $\ell=3/2$ 交集，不把它移到整个 Phi 图。其实本篇仿射变换与十二列构造都不新增该单位的使用。

记
$$
\delta=1-Q,\quad\ell=L/Q,\quad m=u-\ell,\quad
M=M_n/Q=\ell^2\delta-m^2,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad
P_{02}=2sL,\quad\theta=u-\ell Q,\quad a_0=1-\ell .
\tag{3}
$$
第二头上的原恢复为
$$
j=T+\ell=\ell\left(\lambda-\frac12\right)-m\sigma,\quad
E=A_1/2=\frac{P_{02}j}{T_0},
$$
$$
f=\frac{P_{02}\lambda-QE+sT_0}{J-Q},\quad
V_0=f-E,\quad W_1=T_0/2+2uf,
$$
$$
x_0=\frac{\theta V_0-mW_1}{M},\qquad
y_0=\frac{\ell W_1-uV_0}{M}.
\tag{4}
$$
这里 $J-Q=-4s^2$ 是单位；没有把 $J$ 本身当作本篇所需的单位。

完整几何坐标仍是
$$
x=x_0+\frac{\theta t}{4\delta},\qquad
y=y_0-\frac{ut}{4\delta},\qquad
\mathcal V=V_0+bc\,t,
$$
$$
A_1=2E,\qquad d_1=f+E-a_0u-bc\,t.
\tag{5}
$$

## 2. bN 的新单位系数：直接消 E，不除 u

已成完整原式给
$$
b_N=4bc(W_1-x_0-\delta y_0-2s^2).
\tag{6}
$$
由权矩阵有
$$
W_1=ux_0+\theta y_0,\qquad V_0=\ell x_0+my_0,
$$
而正确 Phi 恒等式是
$$
\theta-\delta=s(2u-3),\qquad
\theta-u(2u-3)=-\frac{Qm}{s}.
\tag{7}
$$
因此 (6) 的第一种简式为
$$
\boxed{b_N=4bc\,s\big[x_0+(2u-3)y_0-2s\big].}
\tag{8}
$$
所有因子 $4bc\,s$ 已付，(8) 是原系数环中的恒等式，不仅是点集描述。

为了避免由 $W_1=T_0/2+2uf$ 反解 $f$ 而引入 $u^{-1}$，直接消 $E$。先计算
$$
x_0+\delta y_0
=\frac{QmV_0+(\ell\delta-m)W_1}{M}.
$$
再用两个由 $\ell Q=L$ 得到的准确身份
$$
M-\ell\delta+m=s(2\ell s-u),
$$
$$
2us(2\ell s-u)-Qm
=2sM+Q(2\ell-1)m.
\tag{9}
$$
置
$$
C_0=\frac{s(2\ell s-u)T_0}{2}-2s^2M.
$$
代入 $V_0=f-E$、$W_1=T_0/2+2uf$ 后，得到
$$
\boxed{
b_N=\frac{QmE+\{2sM+Q(2\ell-1)m\}f+C_0}{\delta}.}
\tag{10}
$$
关键是 $E$ 的系数 $Qm/\delta$ 已在 (2) 中可逆。因此整个 $b_N=0$，包括任何 $u=0$ 或 $J=0$ 的系数特化，只需
$$
\boxed{
E(f)=-\frac{\{2sM+Q(2\ell-1)m\}f+C_0}{Qm}.}
\tag{11}
$$
本篇没有因此声称这些特化是当前物理点；这里只明确仿射代数身份不靠新增 $u,J$ 反演。

## 3. 双向仿射恢复与无遗漏证明

从任意 $f$ 出发，用 (11)，再定义
$$
\lambda(f)=\frac{(J-Q)f+QE(f)-sT_0}{P_{02}},
$$
$$
T(f)=\frac{T_0E(f)}{P_{02}}-\ell,\qquad
\sigma(f)=\frac{\ell(\lambda(f)-3/2)-T(f)}m.
\tag{12}
$$
所有分母只是 (2) 中的单位。它们逐式返回 (4) 的原 N0/P1 与第二头关系。

作为便于原 Gram 使用的等价坐标，直接有
$$
\boxed{
y_0(f)=\frac{s}{Qm}\left(2u(s-f)-\frac{T_0}{2}\right),\qquad
x_0(f)=2s-(2u-3)y_0(f).}
\tag{13}
$$
由 (7) 得
$$
ux_0+\theta y_0
=2us-\frac{Qm}{s}y_0=T_0/2+2uf.
$$
再置 $V_0=\ell x_0+my_0$，式 (10) 说明 $f-V_0$ 恰为 (11) 的 $E(f)$。权矩阵
$$
\begin{pmatrix}\ell&m\\u&\theta\end{pmatrix}
$$
的行列式是 $M\in A^\times$，所以 (13) 与 (4) 的原 $x_0,y_0$ 恢复完全一致。

更形式地，(4) 中 $(\lambda,\sigma)\mapsto(f,E)$ 的线性部分行列式为
$$
-\frac{P_{02}^2m}{T_0(J-Q)}\in A^\times.
$$
故 $A[\lambda,\sigma]\simeq A[f,E]$ 是整个系数环上的仿射同构。其后 (10) 是对 $E$ 的单位一次式，商正是 $A[f]$，证明 (1)。这个证明保留 scheme 结构，没有先取根、radical、函数域或选一个复嵌入。

## 4. 全部真均值在新 f,t 图中的小原式

置 $p=1+\rho,q=1-\rho,\rho^2=\delta$，
$$
b=\frac\ell2+\frac{m\rho}{2\delta},\quad
c=\frac\ell2-\frac{m\rho}{2\delta},\quad
X=x+\rho y,\quad Y=x-\rho y .
$$
原 $g_B=(p,r_B,0,t)$，其中 $r_B=X-a_0p-ct$，给
$$
E_B=a_0p^2+2pr_B+ct^2
-2(a_0pu+pd_1+r_Bu+ctY)-2X^2+4fX.
\tag{14}
$$
该式用真 dual-germ 乘法；$E_C$ 是其共轭。分别取完整偶、奇系数，得到
$$
\begin{aligned}
E_{Be}={}&-a_0(2-Q)-2d_1+2(2f-s)x+2\delta y
             -2(x^2+\delta y^2)\\
&+\frac\ell2t^2-\ell t(x-s)+mt(1-y),
\end{aligned}
\tag{15}
$$
$$
\begin{aligned}
E_{Bo}={}&-2a_0+2x-2d_1+2(2f-s)y-4xy\\
&-\ell t(1-y)-\frac{m}{2\delta}t^2+\frac m\delta t(x-s).
\end{aligned}
\tag{16}
$$
即 $E_B=E_{Be}+\rho E_{Bo}$、$E_C=E_{Be}-\rho E_{Bo}$。因为 $\delta$ 已付，这保留整个双谱覆盖，未选一个 $\rho$。

完整 $E_1$ 可直接用前篇的原 $W_r,S_1$ 式。另一方便而仍准确的原组合为
$$
2\mathcal R+E_1-\ell E_{Be}-mE_{Bo}=0,
$$
$$
\boxed{
\mathcal R=
-\frac{bc\,s(2u-3)}{\delta}t^2
+4bc(f-x_0)t-4(f-u)E.}
\tag{17}
$$
这是更正后的原 $\mathcal R$：将 $\mathcal V=V_0+bc\,t$ 代入完整式，$t$ 一次系数的分子为
$Mf+mW_1-\theta V_0=M(f-x_0)$。式 (17) 没有省略未付的原条件，也没有倒 $2u-3$。

由 (11)、(13)、(5)，$E_1,E_{Be},E_{Bo},N_1$ 对 $(f,t)$ 的总次数都至多二。前篇的原系数身份在本支成为
$$
E_1=a_E(t^2+q_1(f)t+q_0(f)),\qquad
a_E=-\frac{bc\ell Q}{2\delta}\in A^\times,
$$
$$
\boxed{N_1-2sE_1=a_N(f),}
\tag{18}
$$
其中 $\deg_fq_1\le1,\deg_fq_0\le2,\deg_fa_N\le2$。没有从 $b_N=0$ 丢掉 $a_N$；(18) 给完整双向理想
$$
(E_1,N_1)=(q_E,a_N),\qquad q_E=t^2+q_1t+q_0.
\tag{19}
$$

## 5. 原七条件的准确十二列模型

把 (12) 代入完整原 $E_2,E_3,NV$。它们都不含 $t$；记为
$$
H_2(f),\quad H_3(f),\quad H_V(f),
$$
次数分别至多 $2,3,3$。它们仍是完整原第二、第三矩和 NV，不能因为已有 $a_N$ 而删去。

对 (15)、(16) 作一次首一 $q_E$ 普通除法：
$$
E_{Be}=c_{Be}q_E+\alpha_{Be}(f)+\beta_{Be}(f)t,
$$
$$
E_{Bo}=c_{Bo}q_E+\alpha_{Bo}(f)+\beta_{Bo}(f)t.
\tag{20}
$$
$c_{Be},c_{Bo}$ 只是实际 $t^2$ 系数，**不被反演**。所有 $\alpha$ 的 $f$ 次数至多二，所有 $\beta$ 次数至多一。只有已付的 $a_E$ 曾用于归一。

令
$$
S=A[f,t]/(q_E),\qquad
\mathcal L=(H_2,H_3,H_V,a_N,
 \alpha_{Be}+\beta_{Be}t,\alpha_{Bo}+\beta_{Bo}t).
$$
(19)、(20) 给整个普通原理想的双向相等：
$$
\boxed{
A[\lambda,\sigma,t]/(b_N,E_2,E_3,NV,E_1,N_1,E_{Be},E_{Bo})
\simeq S/\mathcal L.}
\tag{21}
$$
因为 $q_E$ 首一，$S$ 是 $A[f]$ 上以 $(1,t)$ 为基的自由二次环境。这不把 $S/\mathcal L$ 称为自由模。

任意一条 $\alpha+\beta t$ 的两条真实列是
$$
\binom{\alpha}{\beta},\qquad
\binom{-q_0\beta}{\alpha-q_1\beta}.
\tag{22}
$$
它们分别来自原式及其 $t$ 倍。对于常数条目 $H(f)$，两列就是 $(H,0)^t,(0,H)^t$。六个原生成式与它们的 $t$ 倍因此给**准确的 $2\times12$ 呈示**。乘 $t$ 的二次规则表明这十二列已经张成完整理想的 $A[f]$ 模，无需假设任何额外自由性或交换矩阵恒等式。

由前述次数界，每个列条目的 $f$ 次数至多三。特别没有某条新 $f$ 最高系数非零或已付的前提，全部 $f$ 头降次、权零纤维及重根都保留。

## 补充推论：整个 bN=0 必要代数的全权六生成

上述双向仿射图还将既有五生成结果收紧。原
$\mathcal B=(1,\lambda,\sigma,\lambda^2,\lambda\sigma)$
在 (12) 代入后全部属于
$A\cdot1+A\cdot f+A\cdot f^2$。因为该五生成结论是原
$A[\lambda,\sigma]/(E_2,E_3,NV)$
的模生成结论，取 $b_N=0$ 商并用 (1)，准确得到
$
A[f]/(H_2,H_3,H_V)
=A\cdot1+A\cdot f+A\cdot f^2.
\tag{23}
$
这里没有把五生成元当作自由基，也没有从泛型图将其外推到权头零面。

可以给一个明确的首一三次来源定义：将 (4) 中的实际仿射多项式 $f(\lambda,\sigma)$ 取三次，用已付四条原三次规则降到总次至多二，得到普通原身份
$
f(\lambda,\sigma)^3=r(\lambda,\sigma)
   +\eta_2E_2+\eta_3E_3+\eta_VNV,\qquad \deg r\le2.
$
再作 (12) 的同点仿射代入，即得
$
q_f(f)=f^3-r(\lambda(f),\sigma(f))
\in(H_2,H_3,H_V),\qquad q_f\text{ 首一三次}.
\tag{24}
$
这只是已有三次规则的原组合推论，本篇未执行其系数再生或另设检查门；没有新最高系数反演。与精确十二列 (22) 的理想合并时，加入 (24) 不改变商。

先以 $q_f$ 构造首一三次环，再以 (18) 的 $q_E$ 构造首一二次环，得到一个自由六维环境；原七条件商是其进一步商。因此未作几何 $D$ 局部化的完整必要代数在整个当前系数环 $A$ 上由
$
\boxed{1,\ f,\ f^2,\ t,\ ft,\ f^2t}
\tag{25}
$
生成。这里只宣称该进一步商六生成，不宣称它自由或长度恒为六。

在任意固定复权点上，其原必要纤维的代数长度至多六；随后取物理 $t,D$ 等单位开集也不增加该纤维长度。没有因此新增有限权支持、完整规范点数或排空，也没有把几何局部化后的全基代数自动称为有限 $A$ 模。


## 6. 本次严格边界

本篇取得的是完整 $b_N=0$ 原仿射图与七个必要原条件的准确小模型。没有实际求十二列的秩、gcd、Bézout 或常数目标，没有追加计算门，也没有把它称为全原物理系统的充分条件；其余完整 singleton N/P 等条件继续保留。

若之后取原物理 $t,D$ 等单位开集，应在 (21) 之后作同点局部化。本文未以 $D^{-1}$ 构造 (1)、(18) 或 (21)，也未由有限域或固定点结论提升任何排空。

所有图变换与普通理想身份都在特征零的显示环 $A$ 内成立。它们不自动声称每个物理已付权单位在某个 1009 赋值位置的剩余也是单位；若后续使用整模型，仍须按那一输入检查所需分母的整性与剩余单位。
