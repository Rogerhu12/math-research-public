# R1487　原两条固定 Gaussian 行的极点消去、首共振与 Jacobi 参数导数

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明下述同一原行的完整有理身份与首共振公式。** 一般四行不相容、原共同零和 Serre 主目标仍开放。全文纸证。


固定 R1478 的 $p=6k-1=3a-1\equiv-1\bmod12,\ p>37,\ a=2k,\ n=a-1,\ N=k-1$，以及原 $Q(0)=1,\ Q(1)=q_1,\ A_1q_1=1$。用 $\mathcal G(F)=\sum_{Q(\alpha)=0}\lambda_\alpha F(\alpha)$，其中 $\lambda_\alpha=q_1^2/[\alpha(1-\alpha)Q'(\alpha)^2]$。R1478.7–8 以原 SS 的平方权不变性和实际立方升点证明 $T=1,z^a$ 两行确可撤去 Frobenius；本篇只对这两行作精确有理计算，不对一般 $T$ 撤 Frobenius。

## 1. 同一 Cauchy 函数的两个端点

写
$$
 C(z)=\mathcal G\big(1/(\alpha-z)\big)
       :=\sum_\alpha\frac{\lambda_\alpha}{\alpha-z},\quad
 H_s(z)=\frac1{(1-z)Q(z)^2},\quad h_i=[z^i]H_s,\quad h_i=0\ (i<0).
$$
这里的 $\alpha$ 在 $C$ 左边缩写中是节点变量。R1475 的真有限系数给 $Q(z)=z^NQ(1/z)$：其 $j$ 项为
$\binom Nj\binom mj/\binom{a+j}j$，其中 $m=a+N$，换 $j\mapsto N-j$ 后相等。故首尾均一。逐节点反射得
$$
 \lambda_{1/\alpha}=-\alpha^{2N-1}\lambda_\alpha,\qquad
 \mathcal G(z^j)=-\mathcal G(z^{2N-1-j})\quad(j\in\mathbf Z).
 \tag{1}
$$
在 $\alpha=-1$ 的固定点也成立，未除两点差。

有以下精确的有理微分方程：
$$
 (1-z)(z\partial_z-a)C(z)=\frac{q_1^2}{Q(z)^2}-1 .
 \tag{2}
$$
在简单节点 $t$ 用 $C=-\lambda_t/(z-t)+O(1)$。左边双极系数 $t(1-t)\lambda_t$，单极系数 $[a+1-(a+2)t]\lambda_t$。右边双极系数相同，单极系数为 $-q_1^2Q''(t)/Q'(t)^3$。Jacobi 方程 $t(1-t)Q''+[a+1-(a+2)t]Q'+N(N+a+1)Q=0$ 给这两单极相等。两边在 $0,1$ 均正则，在 $\infty$ 都取 $-1$：左边用 $\sum\lambda_t=\int_0^1z^a dz=1/(a+1)$。故差为零。置 $L(z)=\sum_{i=0}^{a-1}z^i/(a-i),\ R_C=(C-L)/z^a$，则
$$
 R_C'=\frac{q_1^2}{z^{a+1}(1-z)Q^2}-\frac1{z(1-z)} .
 \tag{3}
$$
这也补齐 R1476 恰当微分的一个具体规范。$R_C$ 的节点留数为 $-\lambda_t t^{-a}$，在 $0$ 至多 $a$ 阶极，在 $1$ 正则，在 $\infty$ 取零。$R_C'$ 在每个节点的双极系数为 $\lambda_t t^{-a}$，无单留数。

在 $0$ 展开 (2)，并在 $\infty$ 用 (1) 等价转写，得
$$
 (i-a)[z^i]C=q_1^2h_i-1\quad(i\ge0),\qquad
 (j+a+1)\mathcal G(z^j)=1-q_1^2h_{j-2N}\quad(j\ge0).
 \tag{4}
$$
后式既可由 (2) 在 $\infty$ 直接比较，也可在 $j<2N$ 用真 Gaussian 精度、$j\ge2N$ 对 $i=j-2N$ 用 (1)；那里 $j+a+1=i-a$ 于 $\mathbf F_p$。首共振是 $i=a,\ j=2a-2$，给
$$
 h_a=q_1^{-2}=A_1^2.
 \tag{5}
$$
R1478.1 的指定系数行因此准确是 $[z^a](1-z)^{a-1}U=0$。仍须 $Q\mid U$ 及 $U\equiv(1-z)^{-a}Q^{-2}\pmod{z^k}$，特别 $U(0)=1$。把 $U=U_0+\rho U_\rho+\sigma U_\sigma$ 代进上式后的右边仍是 $-[z^a](1-z)^{a-1}U_0$，不得把三标量系统改成齐次。

## 2. 两个真实平方原函数及其反演

沿用 $V=z^{a+1}(1-z)^aD,\ \deg D\le a-2,\ V'=z^a(1-z)^n Q^2/3$。置
$$
 D^*=z^{a-2}D(1/z),\qquad W=z^pV(1/z)=(1-z)^aD^*,\qquad V_p=[z^p]V .
$$
由 $Q$ 自反与 $n$ 奇，
$$
 W'=(1-z)^n Q^2/3=z^{-a}V',\quad W(0)=V_p,\quad W(1)=0 .
$$
相应的 $Z=W-z^{-a}V$ 满足
$$
 Z'=a(1-z)^aD,\qquad z^{2a-1}Z(1/z)=-Z(z).
$$
$Z$ 在 $1$ 的零阶恰为 $a+1$：$Z(1)=0$ 且 $D(1)=-q_1^2/(3a)\ne0$，而 $\deg Z\le2a-1<p$。于是
$$
 E_*(z)=\frac{Z}{(1-z)^{a+1}}=\frac{D^*-zD}{1-z}
   =z^{a-2}E_*(1/z),\quad E_*(0)=V_p,\quad E_*(1)=\frac{q_1^2}{3(a+1)} .
 \tag{6}
$$
并有 $aD=(1-z)E_*'-(a+1)E_*$。这些端点与 (1) 的所有节点同时保留。

## 3. 两条真正 Gaussian 行的无节点计算式

令 $F(z)=(1-z)^nD(z)$，$\deg F\le2a-3$。对 $j=0,1$ 写 R1478.8 的两行
$$
 L_j=\mathcal G(M/z^{(2-j)a+1})=\Lambda\,G_j,\qquad
 G_j=\mathcal G(z^{ja}F).
$$
$M=[(1-z)^{-a}U]_{\le a}$，仍有 $M_a=-\Lambda V_p$。左边精确为
$$
 L_j=[z^{(2-j)a}]\,M(z)C(z).
 \tag{7}
$$
因为 $\deg M\le a\le(2-j)a$，展开 $1/(\alpha-z)$ 逐项给出 (7)，没有多项式部溢出。右边定义
$$
 K_0(z)=\int_0^z\frac{W(t)}{1-t}\,dt,\qquad
 \chi=[z^{a-2}]F(z),
$$
并取常项为零的 Laurent 多项式 $K_1$ 使
$$
 K_1'(z)=z^{-a}\frac{W(z)}{1-z}+\frac{\chi}{z}.
 \tag{8}
$$
$K_0$ 次数至多 $2a-2$，$K_1$ 的指数在 $1-a,\ldots,a-2$。于是
$$
 \boxed{\begin{aligned}
 G_0&=K_0(1)-q_1^2[z^a]K_0 H_s,\\
 G_1&=K_1(1)-q_1^2[z^a]K_1 H_s+\chi\,\mathcal G(z^{2a-2}).
 \end{aligned}}
 \tag{9}
$$
第二式中 $[z^a]K_1H_s$ 是整个 Laurent 乘积的系数，含 $K_1$ 的负指数。

为证 (8–9)，取 $g_0(0)=g_1(0)=0$，使
$$
 g_0'=z^aF,\qquad
 g_1'=z^{2a}F-\chi z^{p-1},\qquad [z^p]g_1=0.
$$
第一原函数次数至多 $p-1$。第二个未减的源最高次数 $4a-3<2p-1$；唯一不能积分的 $p-1$ 槽正是 $\chi$。减去后全积分分母均为单位。于是 $\deg g_1\le4a-2$。$z^pg_j(1/z)$ 分别是 $K_0,K_1$：逐项微分，$n$ 奇的符号精确给 (8) 两行；$g_0$ 次数 $<p$ 给 $K_0(0)=0$，$[z^p]g_1=0$ 恰定 $K_1$ 的常项。特别 (8) 整个 $z^{-1}$ 系数为零；没有对留数非零的项形式积分。

由 (3)，$g_jdR_C$ 在每个节点的留数为 $\lambda_t t^{-a}g_j'(t)$。它在 $0$ 无极，因为 $R_C'$ 至多 $a+1$ 阶极而 $g_0,g_1$ 至少有 $a+1$ 阶零；在 $1$ 同样正则。故节点留数之和等于 $g_jR_C'$ 在 $\infty$ 展开中的 $z^{-1}$ 系数。由 (3) 和 $Q$ 自反，
$$
 R_C'=\frac{z^{-2}}{1-z^{-1}}-q_1^2 z^{-2a}H_s(1/z).
$$
第一项贡献 $g_j(1)=K_j(1)$，因 $g_j(0)=0$。第二项贡献 $-q_1^2[z^{p-2a+1}]K_jH_s$，这里 $p-2a+1=a$。$g_1'$ 所减的单项在节点留数和中正少 $\chi\mathcal G(z^{p-1-a})$，$p-1-a=2a-2$；补回即 (9)。

## 4. 首个 $p$ 槽由同一有限 Jacobi 变形决定

(4) 在 $i=a$ 不能除。可以在不除 $p$ 的情形下付清 (9) 所含的真共振值。取 $A=a+\varepsilon$ 于 $\mathbf F_p[\varepsilon]/(\varepsilon^2)$，以
$$
 P_A(z)={}_2F_1(-N,N+A+1;A+1;z),\qquad
 \Xi(A)=P_A(1)^2[z^a]\frac1{(1-z)P_A(z)^2}.
$$
首 $N$ 个定义分母均为单位，首一化所需最高系数也为单位（在 $\varepsilon=0$ 其值为一）。原单根及 $t(1-t)P'_a(t)$ 的单位性保证在含所有原根的有限域扩张上，各根唯一升至 dual numbers；一阶根改变量为 $-\varepsilon (\partial_A P_A)(t)/Q'(t)$。取同一权公式 $\lambda_{t,A}=P_A(1)^2/[t_A(1-t_A)P_A'(t_A)^2]$ 组成有理函数 $C_A(z)$。

式 (2) 对 $A$ 原样成立。确实 Gauss 方程核对各节点双极、单极的计算保持有效。两边之差为常数，取 $z=1$ 即见为零，因为所有 $t_A,1-t_A$ 均单位，且 $P_A(1)$ 是单位。这一证明不要求先有变参正交测度。比较 $z^a$ 给
$$
 (a-A)[z^a] C_A=\Xi(A)-1.
$$
$\Xi(a)=1$ 由 (5)。取 $\varepsilon$ 的系数，并用 (1)，遂得完整一阶有限表达式
$$
 \boxed{\qquad
 \mathcal G(z^{2a-2})=-[z^a]C(z)
  =\left.\partial_A\left(P_A(1)^2[z^a]\frac1{(1-z)P_A^2}\right)\right|_{A=a}.
 \qquad}                                                        \tag{10}
$$
这也从 $\infty$ 的变形读数独立锁定规范。与 (1) 的物理自反性不同，一般 $A$ 须写 $\overline P_A(z)=z^NP_A(1/z)/\operatorname{lc}(P_A)$。逐项反序给 $\overline P_A=P_{-A-2N-1}$；特别 $A=a+\varepsilon$ 时右边是 $P_{a-\varepsilon}$。在 $\infty$ 的系数恒等，右边出现的是 $\overline P_A(1)^2/((1-z)\overline P_A(z)^2)$，所以既保留了首项的变形，也确实在这个比中消去其标量。于 $j=2a-2$ 的系数方程左端乘 $j+A+1=\varepsilon$，右端为 $1-\Xi(a-\varepsilon)$，再得 (10) 的正号，未把 $\operatorname{lc}(P_a)=1$ 推到整个变形。

它是有限参数导数，不是未定的对数常数。比如若需要逐项读 $\partial_A P_A$，每个 $j$ 系数只乘
$\sum_{h=0}^{j-1}(1/(N+a+1+h)-1/(a+1+h))$；最大整数 $a+2N<p$，所有这些分母是单位。$C$ 的其它 $i\le2a$ 槽由 (4) 直接取 $(q_1^2h_i-1)/(i-a)$。这样 (7)、(9) 和 $M_a=-\Lambda V_p$ 均只含有限多项式系数和端值。P2、无穷行以及两条固定行的一般不相容性、原 $e,K_4$ 与 O4 饱和像仍待证明。本篇没有把独立的有限素数读数当统一矛盾。

来源为 R1447 的原 Cartier 双标量判据、R1476–1478 的原 Gauss 零点/固定权/带边界平方原函数，以及 R1486 的实际 SS 微分框架。全文纸证。
