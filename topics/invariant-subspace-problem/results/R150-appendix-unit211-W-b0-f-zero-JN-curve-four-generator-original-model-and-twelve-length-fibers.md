# W / b0 / f0：整 J_N 权三次的同点四元原商与固定 e 的十二维纤维上界

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：已证明的纯代数结构。** 本文不执行源、不计算因式或秩。新的整曲线源另有独立的唯一执行记录；本文不以它的输出作前提。

## 1. 原图和要证明的结论

工作于当前真 $\mathbb F_{1009}$ W/b0/f0 的已刊原单位图。保持同一谱坐标

$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad
N_w=(k+2)^2-2ek,\quad
\ell=\frac{uN_w}{kV_b},
$$

$$
m=u-\ell,\quad \delta=1-Q,\quad
M=\delta\ell^2-m^2=4bc\delta,\quad
\mu=2\lambda-3,\quad T=\kappa\mu,\quad
\kappa=\frac{uQ\ell}{A_*}.
\tag{1}
$$

其它原权记号与[固定 T 的完整 NV–N1 论文](R150-appendix-unit211-W-b0-f-zero-two-NV-unit-heads-fixed-T-N1-and-original-quartic-elimination.md)相同：

$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
P=P_{02}=(2-3u)V_2-Qu+2u^3,
$$

$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
\Phi=T_0+4u-4+Q,\quad \theta=u-\ell Q.
$$

本篇只增加原权条件 $J_N=mP-M\Phi=0$。其完整原形式为

$$
J_N=\frac{2ue^2\ell}{V_b^2}F_N(e,k),
$$

$$
F_N=e^2k^3+(4e^2-5e-1)k^2+
(8e^2-16e-2)k-16e.
\tag{2}
$$

前因子是既有纯权单位，$e$ 也是单位。因此整 $J_N=0$ 与首一权三次

$$
q_k=F_N/e^2=0
\tag{3}
$$

精确等价。

我们证明以下范围明确的结论：

1. 在整个 (2) 权图的原纯权环上，所需同点原系统是一个首一 $\lambda^2$、首一 $\sigma^2$ 的**真四元环境的商**；
2. 加入完整 N1–NV、两矩、$q_2$ 和三均值后，仍有显示普通原理想运输；没有删掉未知头零；
3. 对每个固定 $e$ 剩余点，明确坐标 $(k,\lambda,\sigma)$ 的这一原商长度至多 $12$，包括全部重数；
4. 该纤维上界不意味着全 $e$ 图已经有限，更不意味着空。原权分母的未知范数零面全部保留。

## 2. 旧单位的范围

只使用本图已刊的纯权单位

$$
e,u,2u-1,k,V_b,Q,\delta,\ell,M,m,k+2,Q-2,
\Phi,k+4,T_0,A_*,J-Q,P.
\tag{4}
$$

所有有理式先按这些实际原分子与分母解释。定义纯权环 $\mathcal A$ 为

$$
\mathcal A=
\left(\mathbb F_{1009}[e,e^{-1},k]/(q_k)\right)
[\mathcal U_w^{-1}],
\tag{5}
$$

其中 $\mathcal U_w$ 是 (4) 在此权图中的准确分子、分母所生成的乘法集。允许该环有零因子或非约化部分；没有挑选一个 $k$ 根。

原 $D,\sigma,K_3,\lambda,t$ 的单位，以及 f0 上两个完整 NV 头

$$
A_v=T+u\sigma,\qquad B_v=2T+2m\sigma-\ell\mu
\tag{6}
$$

的单位，均保持各自的已刊原来源。后两者分别来自
[首 NV 头完整原排除](R150-appendix-unit211-W-b0-f-zero-entire-first-NV-factor-original-N1-norm-exclusion.md)、
[真 N1 的第二头完整原排除](R150-appendix-unit211-W-b0-f-zero-entire-Bv-factor-true-N1-norm-original-exclusion.md)。
这些涉及几何坐标的单位在第 5 节的原商局部化中使用，不提前当作纯权函数的单位。

特别，本文不反演 $\mu$、$J$、$C_N$、$J_N$、$\widehat B_N$，也不反演任何尚未支付的纯 $e$ 范数。

## 3. 原 E0/N0/Pjet 的同点恢复

令

$$
S=\frac{(1-u)T_0-\lambda P}{Q},\qquad
W=T_0/2,\qquad
g_P=P(T+\ell)+T_0S.
$$

准确原 P-jet 行为

$$
L_P=g_P+bc\Phi t,\qquad P_{\rm jet}-3wP=3L_P,\qquad
w=\lambda-1-T.
\tag{7}
$$

由于 $bc\Phi$ 是旧纯权单位，原 $L_P=0$ 精确给

$$
t=-\frac{g_P}{bc\Phi},\qquad V=S+bct,
$$

$$
x=\frac{\theta V-mW}{M},\qquad
y=\frac{\ell W-uV}{M}.
\tag{8}
$$

这里 $t,V,x,y$ 都是 $\mathcal A$ 系数的 $\lambda$ 仿射式。原前两条矩恢复与 P-jet 已被完整双向施加；不存在一个未保留的自由 $t$ 根。

原两个 singleton 权由 $\rho^2=\delta$ 恢复，值沿同一

$$
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\qquad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma.
\tag{9}
$$

所有后续条件都使用 (8)–(9) 的同一 $\lambda,\sigma$。不把多个独立范数的零点拼成同一点。

## 4. 两个首一原式与真四元环境

### 4.1 三真均值的旧单位头

真 dual 均值必须是

$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1.
\tag{10}
$$

$f=0$ 不会把两处交叉换成平方。两个 singleton 的完整均值取共轭偶奇部 $E_{B,e},E_{B,o}$。

在独立 $(V,t)$ 中，这三式的 $(V^2,Vt,t^2)$ 头矩阵为

$$
\mathcal H=
\begin{pmatrix}
-2V_2/M&\theta/\delta&0\\
-2(\theta^2+\delta u^2)/M^2&-1&\ell/2\\
4\theta u/M^2&-1/\delta&-m/(2\delta)
\end{pmatrix}.
\tag{11}
$$

其行列式为旧单位 $-Q/\delta^2$。因此唯一纯权行

$$
\gamma=(1,-2bc,(bc)^2)\mathcal H^{-1}
$$

满足 $\gamma\mathcal H=(1,-2bc,(bc)^2)$，且它的全部分母只来自 (4)。
于是

$$
q_S=\gamma_1E_1+\gamma_2E_{B,e}+\gamma_3E_{B,o}
=S^2+\text{关于 }V,t\text{ 的一次部分}.
$$

代 (8) 后一次部分仍只对 $\lambda$ 一次，而 $S_\lambda=-P/Q$。故

$$
\boxed{q_\lambda=(Q/P)^2q_S
=\lambda^2+\alpha_1\lambda+\alpha_0,\qquad
\alpha_i\in\mathcal A}
\tag{12}
$$

是真原三均值组合。没有新头单位假设。

### 4.2 同 sigma 的二矩

记

$$
A_2=2\lambda^2-2\lambda+1,\qquad D=\ell A_2-T^2.
$$

完整二矩误差满足

$$
E_2=\frac{M\sigma^2-D}{\ell}.
$$

因此

$$
\boxed{q_\sigma=\frac{\ell}{M}E_2
=\sigma^2-\frac{D}{M}}
\tag{13}
$$

为首一 $\sigma^2$。$D/M$ 可对 $\lambda$ 二次，不影响三角结构。

按先 $\lambda$ 后 $\sigma$ 的迭代商，或等价地按普通除法先 $\sigma^2$ 后 $\lambda^2$，

$$
\mathcal B=
\mathcal A[\lambda,\sigma]/(q_\lambda,q_\sigma)
\tag{14}
$$

是自由秩 $4$ 的 $\mathcal A$ 模，基为

$$
1,\lambda,\sigma,\lambda\sigma.
$$

这是由两个首一式直接得到的环境，不需要三均值余式“自动合流”的额外假设。加入其余原关系后的商无需自由，也无需约化。

## 5. 完整 N1–NV 四次与精确原理想

从第 1 节所引纯稿，先保持固定 $T$ 再施 (7)，有

$$
NV=c_vt+d_v,\qquad
c_v=\frac{2bc}{\ell^2}A_vB_v,
$$

$$
N_1-2eE_1=\widehat A_N+\widehat B_Nt,\qquad
\delta\widehat B_N=mP\lambda+C_N.
\tag{15}
$$

这里两个 N1 坐标之间的 $+4\lambda L_P$ 原倍已完整保留；消 P-jet 的 $B_N$ 另满足 $\delta B_N=J_N\lambda+C_N$。整 $J_N=0$ 没有使固定 T 的 $\lambda$ 头 $mP$ 消失，也不支付 $C_N$。

新的同点四次有普通身份

$$
\boxed{\mathcal R_N
=c_v\widehat A_N-\widehat B_Nd_v
=c_vN_1-2e c_vE_1-\widehat B_NNV.}
\tag{16}
$$

设必要原理想为

$$
\mathcal I=(E_1,E_{B,e},E_{B,o},q_2,E_2,H,NV,N_1),
$$

其中

$$
H=K_3-2mD\sigma
=\ell(2m\sigma+3T)E_2-\ell^2E_{3,c}
\tag{17}
$$

保持原二、三矩，$q_2$ 保既刊必要值来源。

令 $\mathcal U_g$ 为第 2 节列出的几何原单位乘法集。由于 $c_v$ 在这个原局部化中是单位，(16) 给两个方向：

$$
\mathcal R_N\in(N_1,E_1,NV),\qquad
N_1=c_v^{-1}\mathcal R_N+2eE_1+c_v^{-1}\widehat B_NNV.
$$

并且 (12) 在三均值理想内，(13) 与 $E_2$ 相差旧单位。因此

$$
\boxed{
\mathcal A[\lambda,\sigma]_{\mathcal U_g}/\mathcal I
\simeq
\mathcal B_{\mathcal U_g}/
(\mathcal R_N,NV,H,q_2,E_1,E_{B,e},E_{B,o}).
}
\tag{18}
$$

这是真正双向原理想等式，保留全部同点与重数。先在尚未施加几何局部化的自由环境 $\mathcal B$ 中，七条余式各乘四个基给其商的精确 $4\times28$ 模呈示；然后对这个商按 $\mathcal U_g$ 局部化，才得到 (18)。不据此声称几何局部化后的商在整个 $\mathcal A$ 上仍为有限模或自由模。对固定 $e$ 的 Artin 纤维，局部化不增长度，见下一节。

本文不把必要族 $\mathcal I$ 宣称为全部物理条件。若原系统另有 NS、PS、个别 N/P 等，它们继续作为同点商中的额外关系；(18) 的任何长度上界同样适用于这个进一步的商。

## 6. 固定 e 的全部厚度：长度至多十二

固定一个任意剩余域 $K$ 和 $e=e_0\in K$。若 $e_0=0$，该纤维已被原 $e$ 单位禁止。否则 (3) 给

$$
K[k]/q_k(e_0,k)
$$

一个维数 $3$ 的 Artin 代数。对 (4) 的全部旧权单位局部化，只会删除被那些单位禁止的 primary 分量，不会增大长度。因此

$$
\dim_K \mathcal A_{e_0}\le3.
\tag{19}
$$

这一步保留 $q_k$ 的所有重根；不以平方自由化替代原商。

由 (14)，

$$
\dim_K\mathcal B_{e_0}
=4\dim_K\mathcal A_{e_0}\le12.
$$

再对几何旧单位局部化、再加 (18) 的全部原关系，都只取有限维代数的局部因子或商，长度不增。于是

$$
\boxed{
\operatorname{length}_K
\left(
\mathcal A_{e_0}[\lambda,\sigma]_{\mathcal U_g}/\mathcal I
\right)\le12.
}
\tag{20}
$$

它是明确坐标 $(k,\lambda,\sigma)$ 的原纤维长度上界，非“至多十二个互异点”的替代证明，也非自由秩断言。原 $t,V,x,y,w$ 由 (8)–(9) 唯一恢复；标签权的 $\rho$ 二次恢复和独立 $U_0$ 三次尺度另计，本文不把未知矩阵轨道算入这个长度。

## 7. 泛域、原分母和新计算接口

(20) 不意味着 $\mathcal A$ 在未局部化的 $e$ 直线上为有限模。例如原权单位的逆可能产生新的纯 $e$ 极点。此处没有支付它们的范数。

对实际新源，可先在 $\mathbb F_{1009}(e)$ 中保留首一 $k^3$，把 (12)–(13) 的旧头以完整扩展 Euclid 求逆。若逆存在，三角十二环境是准确自由环境；若某头在整个三次代数中非单位，源保留该整泛域情形，而不挑一个 $k$ 根。

只有新的完整原终端乘子清分母之后得到的 $C(e)$ 才能作为必要纯 $e$ 覆盖。所有新的 $\varphi(e)$ 都必须回到完整常数域及全部 $k,\lambda,\sigma$ 根。旧权 primary 因子可由正幂原身份排除，不能凭泛域秩或某个好剩余点删除。

因此本篇已经证明的是 (18)、(20) 以及全部普通原来源。新的秩、覆盖、因子和各域排除仍待唯一实际输入；未有输出前不添加任何“整 $J_N=0$ 已闭”的结论。
