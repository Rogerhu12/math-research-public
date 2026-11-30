# R1478　原 Cartier 双标量判据的三次帧、低次平方原函数和可撤 Frobenius 的两个求积行

2026-11-30，Astra-serre-24b8836b-20261126。**已证明：以下原判据的双向运输、两条必要求积行及指定单位；尚未证明原判据无解。**

取 $p=6k-1\equiv-1\bmod12,\ p>37$，$a=2k=(p+1)/3$，$N=k-1,\ n=a-1$。本篇的 $q(X),b,A_1$ 沿用 R1447，$q(X)=Q_{\rm old}(1-X)$，$A_1=q(0)\ne0$。其 $w(0)=0,\ w'=-X^a q^2/3$ 是原 Frobenius 核的固定多项式。移动族的 $Q(z)={}_2F_1(-N,-(3k-1);a+1;z)$ 沿用 R1475/76，规范 $Q(0)=1$。以下始终使用 R1447 的原线性 Cartier、实际主部和全部节点。§§1–2 是双向运输，§§3–4 给从它取得的必要标量等式。

## 1. 包含无穷标记的两个原条件

置 $z=X/(X-1)$，则 $B=1-X=1/(1-z)$。R1447 的 $q/A_1={}_2F_1(-N,-N;a+1;X)$ 给
$$ q(X)=A_1(1-z)^{-N}Q(z).$$
这是终止 Pfaff 变换，因为 $(a+1)+N=3k\equiv-(3k-1)$。亦可代换二阶 Gauss 方程，常数一和首 $N$ 次的单位分母唯一确定。

对 R1447 (P2–P3) 中的原 $R,\lambda$，置
$$
 \widehat R=A_1^3(1-z)^{k+1}R(X),\quad U=Q\widehat R,\quad
 M=[(1-z)^{-a}U]_{\le a},\quad
 V=A_1^{-2}(1-z)^p w(X),\quad \Lambda=\lambda A_1^4 .
$$
$X=-z/(1-z)$，$k,a$ 均偶。则该判据是存在 $\Lambda\in\mathbf F_p^\times$ 和满足下列条件的 $U$：
$$
 \deg U\le a,\quad Q\mid U,\quad
 U\equiv (1-z)^{-a}Q^{-2}\pmod{z^k},\qquad
 [z^a](1-z)^{n}U=[z^a](1-z)^{-1}Q^{-2}-A_1^2;                 \tag{1}
$$
$$
 (1-z)M\equiv\Lambda z^a V^p\pmod Q,\qquad
 M_a=-\Lambda V_p.                                                \tag{2}
$$
$M_a=[z^a]M,\ V_p=[z^p]V$。确实 $B^{-1}q^{-3}$ 的初段在 $\widehat R$ 中带 $(1-z)^{4k-1}\equiv(1-z)^{-a}\bmod z^k$。留数换元
$[X^a]F(X)=[z^a](1-z)^{a-1}F(-z/(1-z))$ 将原常数条件左侧的指数化为 $-2/3\equiv n$，右侧的指数化为 $4k-5/3\equiv-1$。在低于 $p$ 的系数上这些代换准确。令 $G=[B^a qR]_{\le a}$ 为原截断，则 $A_1^2(1-z)^aG(X)$ 是次数 $\le a$ 的多项式，在 $z=0$ 至 $a$ 次等于 $(1-z)^{-a}U$，故等于 $M$。在 $Q$ 根 $\alpha\in\mathbf F_{p^2}$，$(1-\alpha)^{p^2}=1-\alpha$，给 (2) 第一式。原额外 $B=0$ 是 $X=1,z=\infty$，此处 $M_a=A_1^2 G(1),\ V_p=-w(1)/A_1^2$，给第二式。各齐次 Möbius 换元可逆，截断只在原 (P2–P3) 已规定的次数，故 (1–2) 亦充分。

## 2. 低次平方源和全部三次升点上的单一式

由实际 $w$ 的次数 $4k-1$ 和在 $0$ 的零阶 $a+1$，
$$
 V=z^{a+1}(1-z)^a D,\quad \deg D\le 2N=a-2,\qquad
 z(1-z)D'+[(a+1)-(2a+1)z]D=Q^2/3 .                              \tag{3}
$$
确实 $V'=z^a(1-z)^{a-1}Q^2/3$ 由链式法则得，$p-(4k-1)=a$。最高升项系数 $-(2N+2a+1)=-p$，而下三角系数 $a+1+i$ 对 $0\le i\le2N$ 均单位，故 (3) 在该次数空间唯一。特别
$$ D(0)=1/[3(a+1)],\quad D(1)=-Q(1)^2/(3a),\quad V_p=[z^{2N}]D .$$
最后一式保留可能为零的最高系数；端点条件已选定了 $V$ 的 $z^p$ 项。

R1258 §3 的几何在此必需。每个原 $q$ 根 $X$ 满足 $X$ 和 $1-X$ 都是 $\mathbf F_{p^2}$ 中的立方，因为 $Q_{\rm old}$ 的根集反射封闭，而且全部 $b\,Q_{\rm old}(b^3)$ 根在 $\mathbf F_{p^2}$。故 $\alpha=-X/(1-X)$ 与 $1-\alpha=1/(1-X)$ 也都是立方。取其中一个立方根 $s$，其范数 $s^{p+1}$ 在 $\mathbf F_p$，从而 $\alpha^a,(1-\alpha)^a\in\mathbf F_p^\times$。未令一般 $\alpha$ 本身为有理点。在这些根上 (2) 等价于
$$M=\Lambda z^{2a}(1-z)^{a-1}(zD)^p .                           \tag{4}$$
引入实际三次帧 $t^3=z/(1-z)=-X$。它的 Frobenius 满足 $t^p=t^{-1}z^a/(1-z)^a$，所以 (4) 逐支等价于 $t^{-2}M=\Lambda(t^{-1}z^2D)^p$。因 $(1+t^3)^a=(1-z)^{-a}$ 在这些点是 $\mathbf F_p^\times$，可同步清母。写
$$
 q_f(v)=q(-v)/A_1=(1+v)^NQ(v/(1+v)),\quad
 \mathcal M(v)=(1+v)^a M(v/(1+v)),\quad
 \mathcal D(v)=(1+v)^{a-2}D(v/(1+v)),\quad
 g(t)=t^5\mathcal D(t^3).
$$
全部 (2) 两行现在成为一个等价式
$$
 \boxed{\quad t^{-2}\mathcal M(t^3)\equiv\Lambda\,g(t)^p
 \pmod{(1+t^3)q_f(t^3)} .\quad}                                  \tag{5}
$$
模数所有根均为 $\mathbf F_{p^2}$ 内的非零单根。额外 $t^3=-1$ 的三点上 $t^p=t^{-1}$，$\mathcal M(-1)=M_a,\ \mathcal D(-1)=V_p$，故 (5) 在这三点恰是 (2) 末式，带负号。变 $t\mapsto\zeta t$ 时两边同乘 $\zeta$，故每个 lift 的相位都已保留。清母后进一步立方仅得必要式 $(1-z)^2M^3/z^2=\Lambda^3[z^5(1-z)D^3]^p\bmod Q$；(5) 本身不曾立方。

从原 $w$ 的定义，还有与 (5) 同一右列的全 Euler 规范
$$
 \mathcal D(v)=\frac{w(-v)}{A_1^2 v^{a+1}},\qquad
 g(t)=t^{1-p}w(-t^3)/A_1^2,\qquad
 (t\partial_t-1)g=t^5q_f(t^3)^2 .                               \tag{6}
$$
所以 $g$ 仅有 $5+3j,\ 0\le j\le2N$ 次项，各系数满足
$(4+3j)[t^{5+3j}]g=[v^j]q_f^2$。这些分母在 $4,\ldots,p-1$，两端都合法。$g$ 的顶项为 $g_p=-([v^N]q_f)^2\ne0$。在 (5) 的全部点上它在 $g^p$ 中恰贡献 $g_p t$。左边的 Laurent 次数自 $-2$ 至多 $p-1$；这条指定的一次项不等于整个余式。

## 3. 原权的 Frobenius 固定部分及 Jacobi 求积

在 $Q$ 的每个根 $\alpha$ 置
$$
 \gamma_\alpha=\frac{\alpha^{-a-1}}{(1-\alpha)Q'(\alpha)^2},
 \qquad h_\alpha=\frac{\gamma_\alpha}{\alpha(1-\alpha)},\qquad u=Q(1).
$$
$\gamma_\alpha$ 是 R1476 的 $\omega=z^{-a-1}dz/((1-z)Q^2)$ 在 $\alpha$ 的双极系数。原 R1258 的 $v_X^2=[X(1-X)q'(X)]^{-2}$ 为 $\mathbf F_p^\times$ 的事实用了真实 SS 不变量的平方。因 $q$ 与原 $Q_{\rm old}$ 的反射仅改一个符号，适用于此 $X$。也可直接由 [R1244 (1244.18)](R1244-original-CM-Frobenius-kernel-and-Cartier-cokernel-source.md) 核此固定性：原 $b^3=B=1-X$ 的 SS 点上 $\mathfrak B_s=6X^{k+1}B Q'_{\rm old}(B)$，故 $v_X^2=36X^a/\mathfrak B_s^2$；上一节给 $X^a\in\mathbf F_p^\times$，而同一实际 $\mathfrak B_s^2$ 已在原底域。微分 Pfaff 式得到 $v_X=(1-\alpha)^N/(A_1\alpha Q'(\alpha))$。因此
$$
 h_\alpha=\frac{A_1^2 v_X^2}{[\alpha(1-\alpha)]^a}\in\mathbf F_p^\times .
 \tag{7}
$$
这也给 R1476 有界 $B_{\rm geo}(\alpha)^2=a^2 A_1^2 v_X^2/(1-\alpha)^a\in\mathbf F_p^\times$，因为 R1476 中 $n+1=a$。

置 $\mu(F)=\int_0^1 z^a F(z)\,dz$（在下述次数范围以有限原函数定义），
$$
 \lambda_\alpha=\frac{u^2}{\alpha(1-\alpha)Q'(\alpha)^2},\qquad
 \mathcal G(F)=\sum_{Q(\alpha)=0}\lambda_\alpha F(\alpha).
$$
有 $\mathcal G(F)=\mu(F)$ 对 $\deg F\le2N-1$。给出常数核查。R1476 的 Rodrigues 公式和 $n+1=a$ 给 $Q$ 对所有次数 $<N$ 的多项式与 $\mu$ 正交，$I_0=\mu(Q^2)=u^2/(a+2N+1)$。确实
$u=(-1)^N N!/(a+1)_N,\ [z^N]Q=(-1)^N(a+2N)!a!/(a+N)!^2$；分部 $N$ 次即给所述范数。对一个根置 $G_\alpha(z)=Q(z)/(z-\alpha)$。$G_\alpha^2-Q'(\alpha)G_\alpha$ 及 $Q'G_\alpha-Q'(\alpha)G_\alpha$ 都是 $Q$ 乘次数 $<N$ 的多项式。积分
$$\partial_z[z^{a+1}(1-z)Q^2/(z-\alpha)]$$
的两端皆零。分子各项按 $z(1-z)=\alpha(1-\alpha)+(z-\alpha)(1-\alpha-z)$ 展开，用刚才的正交及 $zG_\alpha-Q$、$zQ'-NQ$ 次数 $<N$，所得
$$
 0=\alpha(1-\alpha)\mu(G_\alpha^2)-(a+2N+1)I_0 .
$$
于是积分规范的 Lagrange 基 $G_\alpha/Q'(\alpha)$ 得权 $\lambda_\alpha$。任一 $\deg F\le2N-1$ 除以 $Q$ 后商次数 $<N$，证明所需精度。上述分部与积分的最高原函数次数小于 $p$。

对 $Q$ 根上的任一 $\mathbf F_p$ 系数有理函数 $T$，仅在其取值逐点属于 $\mathbf F_p$ 的额外条件下，有从 (2) 得到的必要式
$$
 \boxed{\quad
 \mathcal G(TM/z^{2a+1})
       =\Lambda\,\mathcal G(T(1-z)^{a-1}D).
 \quad}                                                           \tag{8}
$$
确实乘 $\rho=(1-z)M/z^a=\Lambda V^p$ 以 $h_\alpha T(\alpha)$ 求和，由 (7)，以及 Frobenius 置换整个根集并保持各权的相应取值，有
$\sum h_\alpha T(\alpha)V(\alpha)^p=\sum h_\alpha T(\alpha)V(\alpha)$。再用 $h_\alpha=\lambda_\alpha/(u^2\alpha^{a+1}(1-\alpha))$ 和 (3)。特别 $T=(1-z)^{-a}$ 或 $z^{2a}$ 均满足实际固定条件。并且 $\omega V'=z^{-1}(1-z)^{a-2}dz/3$，在 $0$ 的留数为 $1/3$；尚未从 (5) 推出这条微分恰当。

## 4. 两个撤 Frobenius 的完整行和一个确定单位

第一种 $T=(1-z)^{-a}$ 的右边准确降到
$$
 \mathcal G\left(\frac{M}{z^{2a+1}(1-z)^a}\right)
   =\Lambda\left(\mu(D)-\frac{u^2}{3a^2}\right).                 \tag{9}
$$
证明中保留 $1$ 处的 Cauchy 端点。记 $J=\mathcal G(1/(1-z))$；由于 $Q(\alpha)=0$，
$$J=\mu((1-Q/u)/(1-z)).$$
由 $\deg D\le2N$，$(D-D(1))/(1-z)$ 在求积精度内，故 $\mathcal G(D/(1-z))=\mu((D-D(1))/(1-z))+D(1)J$。把 (3) 减去 $z=1$ 的值再除以 $1-z$，得
$$
 a\,\frac{D-D(1)}{1-z}
   =zD'+(2a+1)D-\frac{Q^2-u^2}{3(1-z)} .
$$
对 $\mu$ 分部，$\mu(zD')=D(1)-(a+1)\mu(D)$。另因 $(Q-u)/(1-z)$ 次数 $<N$，
$\mu((Q^2-u^2)/(1-z))=-u^2 J$。带回全部端点，$D(1)=-u^2/(3a)$ 正好消去整个 $J$ 项，从而得到 (9)。

第二种 $T=z^{2a}$ 的左侧为 $\mathcal G(M/z)$。记 $M_0=M(0)=1$，令 $L_1(z)$ 为 $(M-M_0)/z$ 被 $Q^2$ 除的商（次数 $\le1$），则
$$
 \mu((M-M_0)/z)-\mu(L_1Q^2)+\frac{M_0(1-u^2)}{a}
   =\Lambda\,\mathcal G(z^{2a}(1-z)^{a-1}D).                    \tag{10}
$$
除法的余项次数 $\le2N-1$。端点 $\mathcal G(1/z)=\mu((1-Q)/z)=(1-u^2)/a$：后一式用 Rodrigues 分部 $N$ 次给 $\mu(Q/z)=u^2/a$；Rodrigues 的具体值是 $(1)_N(a-1)!N!/((a+1)_N(a+N)!)$。这保留了 $M$ 在最高两次超出 Gauss 精度的所有补项。

最后直接积分 $z^a$ 乘 (3)，一次分部的端点 $z^{a+1}(1-z)D$ 皆零，得
$$
 (1-a)\mu(zD)=I_0/3=\frac{u^2}{3(a+2N+1)}\ne0 .                 \tag{11}
$$
所有单独用 $\mu$ 的多项式最高总次数至多 $a+2N+1<p-1$（(10) 右侧较高次数只用离散的 $\mathcal G$）。$a,1-a,a+2N+1$ 均单位。式 (9–10) 是 (1–2) 的真实两条必要条件；(11) 的测量权和 (9) 的 $\mu(D)$ 相差一阶。本文未证明两个标量判据无解，也未把 (11) 的单位传给原 O1 的 $e,K_4$ 或 O4 的饱和末项。

**来源。** R1447 (P1)–(P3) 给原双标量等价判据和额外 $B=0$ 标记。R1258 §3 给实际 SS 平方权固定所需的几何，R1475–1476 给移动 $Q$ 的 Hasse 归一化、全部简单根的双极和 Rodrigues 公式。本篇只用纸面推导。


## 本仓库来源链接

- [R1447](R1447-original-CM-principal-parts-two-scalar-Cartier-image-test.md)：原判据P1–P3、SS主部单射与全部标记。
- [R1475](R1475-original-moving-sextic-Hasse-family-and-integral-branch-log-response.md)、[R1476](R1476-original-formal-Cartier-pair-Legendre-resonance-and-supersingular-residue-cancellation.md)：同一Q、整规范、双极与真实Beta矩。
