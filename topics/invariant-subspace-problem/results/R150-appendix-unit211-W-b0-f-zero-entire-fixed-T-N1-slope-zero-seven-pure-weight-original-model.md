# W / b0 / f0：整固定 T 的 N1 斜率零支、双一次原恢复与七个纯权条件

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：纯代数证明，无新数学执行。** 本文处理固定谱坐标中的真正 N1 斜率 $\widehat B_N$ 整零支。它与另一个纯权条件 $J_N=mP-M\Phi=0$ 不同；不续算 JN 的任何剩余域，也不使用该次计算未返回的尾。

结论是同点原商的精确消元：只用旧单位 $mP$ 先恢复唯一 $\lambda$，再用已刊原 $D$ 单位及同 $\sigma$ 三矩恢复唯一 $\sigma$。完整八个必要原式准确变成七个纯权式；两次普通差商给全部正反来源。本文不计算这些纯权式的 gcd、覆盖、秩或空性。

## 1. 原环与固定 T 的正确斜率

采用当前真 $\mathbb F_{1009}$ W/b0/f0 原图。记

$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad
\ell=\frac{u[(k+2)^2-2ek]}{kV_b},
$$

$$
m=u-\ell,\quad \delta=1-Q,\quad M=\delta\ell^2-m^2=4bc\delta,
$$

$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
P=P_{02}=(2-3u)V_2-Qu+2u^3,
$$

$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
\Phi=T_0+4u-4+Q,\quad
\theta=u-\ell Q.
\tag{1}
$$

纯权环 $\mathcal A$ 为 $\mathbb F_{1009}[e,k]$ 按既刊原权单位及其实际分母的局部化。使用的旧单位表为

$$
e,u,2u-1,k,V_b,Q,\delta,\ell,M,m,k+2,Q-2,
\Phi,k+4,T_0,A_*,J-Q,P.
\tag{2}
$$

没有预先支付任何未知纯权范数。令

$$
\mu=2\lambda-3,\qquad
\kappa=\frac{uQ\ell}{A_*},\qquad
T=\kappa\mu,\qquad w=\lambda-1-T.
\tag{3}
$$

不假设 $\mu$ 为单位。所有系数恒等式保持在原已刊的 W 权图，没有把另一谱图的关系移入。

从[固定 T 的完整 NV–N1 原身份](R150-appendix-unit211-W-b0-f-zero-two-NV-unit-heads-fixed-T-N1-and-original-quartic-elimination.md)，有

$$
N_1-2eE_1=\widehat A_N(\lambda)+\widehat B_N(\lambda)t,
\qquad
\boxed{\delta\widehat B_N=mP\lambda+C_N,}
\tag{4}
$$

其中

$$
C_N=\frac{[ue+(1-\ell)\ell Q]T_0}{2}-2e^2M.
\tag{5}
$$

这是**固定 T** 后再按原 Pjet 恢复的式子。若先用 Pjet 改变谱 $T$ 坐标，另一个斜率满足 $\delta B_N=J_N\lambda+C_N$；两者不能混同。固定 T 的原桥始终是 $N_{1,\mathrm{fixed}}-N_{1,P}=+4\lambda L_P$。

本篇新增支条件记为

$$
\mathcal B=mP\lambda+C_N=0.
\tag{6}
$$

$\delta$ 为旧单位，故它与整 $\widehat B_N=0$ 等价。我们不反演 $\mathcal B$ 或 $J_N$。

## 2. 第一个唯一原恢复：lambda

$mP$ 是旧纯权单位。因此设

$$
\boxed{\lambda_N=-\frac{C_N}{mP},\qquad
h=\lambda-\lambda_N=\frac{\mathcal B}{mP}.}
\tag{7}
$$

整支 (6) 使 $\lambda=\lambda_N$，包括所有厚度；这不是选取某个二次根。没有 $C_N$ 逆，也没有对 $\mu$ 或任何新首项的假设。

原前两矩给

$$
S(\lambda)=\frac{(1-u)T_0-\lambda P}{Q},\qquad
W=T_0/2.
\tag{8}
$$

令 $a=1-\ell$。固定 T 的原 Pjet 行及恢复为

$$
L_P=P(T+\ell)+T_0S+bc\Phi t,\qquad
P_{\rm jet}-3wP=3L_P,
$$

$$
t(\lambda)=-\frac{P(T+\ell)+T_0S}{bc\Phi},\quad
V=S+bct,\quad
x=\frac{\theta V-mW}{M},\quad
y=\frac{\ell W-uV}{M}.
\tag{9}
$$

这里 $S,t,V,x,y$ 都是 $\mathcal A$ 系数的 $\lambda$ 仿射式，所有分母来自 (2)。因此各自与代入 $\lambda_N$ 后的差都是 $h$ 的一个普通多项式倍数。

斜率零还给一个较短、完全不含 $P^{-1}$ 的 $S$ 公式。由

$$
x_0=\frac{\theta S-mW}{M},\qquad
y_0=\frac{\ell W-uS}{M},\qquad
\widehat B_N=4bc(W-x_0-\delta y_0-2e^2)
$$

以及 $\theta-\delta u=Qm$，严格得到

$$
\boxed{
\mathcal B=(M-\delta\ell+m)W-2e^2M-QmS.
}
\tag{10}
$$

故定义

$$
\boxed{
S_N=\frac{(M-\delta\ell+m)W-2e^2M}{Qm}
=S(\lambda_N).
}
\tag{11}
$$

后一等号由 (4)、(8)、(10) 直接成立。它是准确同一点的替代表达，不是新的分支或另一种值选择。再令

$$
\mu_N=2\lambda_N-3,\quad T_N=\kappa\mu_N,\quad
w_N=\lambda_N-1-T_N,
$$

$$
t_N=-\frac{P(T_N+\ell)+T_0S_N}{bc\Phi},\quad
V_N=S_N+bct_N,\quad
x_N=\frac{\theta V_N-mW}{M},\quad
y_N=\frac{\ell W-uV_N}{M}.
\tag{12}
$$

这些全是原纯权有理式。尤其没有把 $t$ 的分母改成尚未支付的斜率。

## 3. D_N 的单位范围和第二个唯一原恢复

写

$$
A_2(\lambda)=2\lambda^2-2\lambda+1,\quad
B_3(\lambda)=4\lambda^3-6\lambda^2+3\lambda-1,
$$

$$
D(\lambda)=\ell A_2-T^2,\qquad
K(\lambda)=\ell^2B_3-3\ell TA_2+2T^3.
\tag{13}
$$

定义纯权式 $D_N=D(\lambda_N)$、$K_N=K(\lambda_N)$。注意：本文不在裸 $\mathcal A$ 中假定 $D_N$ 是单位。它的准确原来源是已刊的原 $D$ 单位以及普通身份

$$
D-D_N=hQ_D,
\tag{14}
$$

其中

$$
Q_D=(2\ell-4\kappa^2)(\lambda+\lambda_N)-2\ell+12\kappa^2.
$$

所以在 (6) 商中 $D_N=D$，由[完整 D 正赋值排除](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)知它是单位。整 $D_N=0$ 与 (6) 的交支在当前原 $D$ 单位图中本来就是空支；这里没有丢弃未知的合法原点。

原同 $\sigma$ 关系保持

$$
H=K-2mD\sigma
=\ell(2m\sigma+3T)E_2-\ell^2E_{3,c}.
\tag{15}
$$

令 $Q_K$ 为普通差商 $K-K_N=hQ_K$，并设

$$
Q_H=Q_K-2m\sigma Q_D.
$$

则完整未约化恒等式为

$$
\boxed{
H=hQ_H-2mD_N(\sigma-\sigma_N),\qquad
\sigma_N=\frac{K_N}{2mD_N}.
}
\tag{16}
$$

因此在 (6)、$H=0$ 上，$\sigma$ 唯一为 $\sigma_N$；没有选择 $\sigma^2=D/M$ 的一个符号。原 $E_2$ 必须另行保留为纯权条件

$$
E_{2,N}=\frac{M\sigma_N^2-D_N}{\ell}=0.
\tag{17}
$$

等价地，仅乘旧单位和此分支的已证 $D_N$ 单位，

$$
4m^2\ell D_N^2E_{2,N}
=MK_N^2-4m^2D_N^3.
\tag{18}
$$

(18) 是同点原 $E_2/H$ 运输，不以一个独立范数为零代替同根条件。本文不执行 (18) 的消元目标。

## 4. 任意原式的两次普通差商

在 $\mathcal A[D_N^{-1}][\lambda,\sigma]$ 中，取任意原多项式 $F$，设

$$
F_N^\star=F(\lambda_N,\sigma_N).
$$

定义两个**普通多项式**差商

$$
F(\lambda,\sigma)-F(\lambda_N,\sigma)=hQ_{\lambda,F},
$$

$$
F(\lambda_N,\sigma)-F_N^\star
=(\sigma-\sigma_N)Q_{\sigma,F}.
\tag{19}
$$

它们由 $X^j-Y^j=(X-Y)\sum_{r<j}X^{j-1-r}Y^r$ 构造，不反演 $h$ 或 $\sigma-\sigma_N$。结合 (7)、(16)，得到

$$
\boxed{
F_N^\star
=F+\frac{Q_{\sigma,F}}{2mD_N}H
-\frac{\mathcal B}{mP}
\left(
Q_{\lambda,F}+\frac{Q_HQ_{\sigma,F}}{2mD_N}
\right).
}
\tag{20}
$$

这是普通原来源，且可直接移项反向恢复 $F$。对原有理式，先只用实际旧权分母清成原分子，再使用 (20)，最后把那些原分母逐一乘回；没有把模 $\lambda$ 或模 $\sigma$ 的结果冒充普通原式。

若进一步使用 H 的两矩来源 (15)，(20) 就回到原 $F,E_2,E_{3,c},\mathcal B$。所有来源始终在同一 $\lambda,\sigma$，包括非约化环中的幂零量。

## 5. N1 的一个无需 sigma 的纯权原条件

为了把 (4) 的常数项写全，令

$$
U_{20}=\frac{V_2S^2-2uWS+\ell W^2}{M},
\qquad
S_{20}=\frac{uQS^2-2\ell QWS+(2\ell-u)W^2}{M},
$$

$$
c_E=\ell T_0+8uS-2U_{20}.
$$

完整固定 T 常数项为

$$
\widehat A_N(\lambda)
=4\left[
S_{20}-uU_{20}+aQS-SW+aeT_0-\lambda wP
\right]-2ec_E.
\tag{21}
$$

其中 $\lambda wP$ 是 $\lambda\cdot w\cdot P$。它是 $\lambda$ 次数至多二的原多项式，不含 $\sigma,t$。取普通差商

$$
\widehat A_N(\lambda)-\widehat A_N(\lambda_N)=hQ_A.
$$

则由 (4)、(7) 得

$$
\boxed{
\widehat A_N(\lambda_N)
=N_1-2eE_1-
\mathcal B\left(\frac{t}{\delta}+\frac{Q_A}{mP}\right).
}
\tag{22}
$$

这是一条新的纯权必要原关系，其来源只需 $N_1,E_1,\mathcal B$。它不需要先消 $\sigma$，也不需要完整 NV 的斜率逆。若 $\widehat A_N=a_2\lambda^2+a_1\lambda+a_0$，则准确地 $Q_A=a_2(\lambda+\lambda_N)+a_1$，包括 $a_2=0$ 或 $a_1=0$ 的降头情形。

## 6. 七个纯权式的完整同点呈示

以已经施加原 E0/N0/Pjet 恢复 (8)–(9) 的环为起点。保完整必要原理想

$$
\mathcal I=
(E_1,E_{B,e},E_{B,o},q_2,E_2,H,NV,N_1).
\tag{23}
$$

$E_1$ 必须是两处交叉和 $-4d_0d_1$ 的真实 dual 式；$E_{B,e},E_{B,o}$ 是两个 singleton 的共轭偶奇部。$N_1$ 是完整原极化，NV 保留完整 $N_4$ 两个 $F_2$ 项。这里没有用错误普通 mean(1) 或“NV 等于两头乘积”的替代式。

设 $\mathcal A_N$ 为 $\mathcal A[D_N^{-1}]$ 再按所有原几何单位在 (12)、(16) 下的像局部化。具体包括原 $\lambda,t,\sigma,D,K$ 及 f0 原 $A_v,B_v$ 的像；支付来自原商，不能将这些像或其范数宣布为整个裸权环的旧单位。它们的零点只按对应原单位条件排除。

由两个旧单位一次式 (7)、(16)，有精确环同构

$$
\mathcal A[\lambda,\sigma]_{\mathrm{原支持}}/
(\mathcal B,H)
\simeq\mathcal A_N.
\tag{24}
$$

将其余原式用 (20) 运输，并用 (22) 替换 $N_1$，得到

$$
\boxed{
\mathcal A[\lambda,\sigma]_{\mathrm{原支持}}/
(\mathcal B,\mathcal I)
\simeq
\mathcal A_N/
\left(
E_{1,N},E_{B,e,N},E_{B,o,N},q_{2,N},
E_{2,N},NV_N,\widehat A_N(\lambda_N)
\right).
}
\tag{25}
$$

右侧全部是同一 $(e,k)$ 的七个纯权有理式，实际分母已经有上述精确来源。两方向分别由 (20) 及其移项、(22) 及其移项给出，不只是相同点集。故整支全部重数均保留。

若原物理系统另有 NS、PS 或个别 N/P，它们仍按 (20) 在同一点作额外纯权关系；本文不把 (23) 这个必要族宣称为全部物理条件的充分描述。

在每个固定合法权点，$\lambda,\sigma$ 与所有已恢复的 $t,V,x,y,w$ 均唯一，且 (7)、(16) 的单位一次头排除这些变量产生额外幂零厚度。这个相对唯一性不说明纯权基已经有限或非空；$\rho$ 标签恢复和原 $U_0$ 尺度仍另计。

## 7. 未付零面与新计算接口

本篇没有要求 $J_N\ne0$；整 JN 与本支的交集也完整保留。没有预先把 $\mu,C_N$ 或未知纯权首项当作全权单位。对 $C_N$，原 $\lambda$ 单位与 $\mathcal B=C_N+mP\lambda$ 确实给出准确的**分支内**支付：在 (6) 商中 $C_N=-mP\lambda$ 是单位。因此 (24) 对 $\lambda_N$ 原单位像的局部化可等价写成分支内的 $C_N$ 局部化；这不是全 f0 权图的 $C_N$ 单位结论。其它纯权像同样必须由 (24) 的原商身份支付。

若对 (25) 作新的泛域计算，只能在实际七个纯权原式的终端乘子合并并清完分母之后形成新的纯参数异常覆盖。未知分母范数的整个零面必须保留；没有已运行的覆盖、因式或秩可以在本篇预记。

本篇已经给出的是 (10)、(16)、(20)、(22)、(25) 的普通双向原结构。它独立于 JN 唯一执行的 29 次冻结尾，也独立于另一整 $\mu=0$ 输入；不触碰任何旧投影或旧域目标。
