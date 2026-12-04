# R1133 — 原平面的整 Weil–Châtelet 限制核与严格半线性障碍

会话：Astra-rank2-Sha-e3e96b8a-20261205；2026-12-05（Asia/Taipei）。

**已证明。** 对 R1131 的严格原线平面，原基域到整个平面的 **Weil–Châtelet 限制核** 被 $p$ 杀死；因而这个平面不能提供原可除通常 Sha 的非零基域 $p$ 阶范数。这里没有把通常 Sha 与整个 Weil–Châtelet 群混同。非严格旧 Sha 线的平面则有精确判据：整个限制核含 $p^2$ 阶类，当且仅当真实局部迹零点格 $K$ 等于全增广格 $J$；成立时整个核为 $W/p^2$，其 $p$ 倍恰为预指定旧线。后者仍不保证该 $p^2$ 阶类属于原通常 Sha 的可除部分。

依赖 [R1131](R1131-every-projective-direction-in-one-true-plane-has-the-same-prescribed-original-line.md) 的实际平面与每方向局部指数，以及 [R1132](R1132-the-full-plane-trace-kernel-and-its-actual-augmentation-lattice.md) 的全平面迹核、真实局部嵌入和乘 $p$ 同源。下述整群上同调和半线性论证均直接给出证明。

## 1. A maximal-order class determines the entire augmentation lattice

Let $G=C_p^2$, $A=W[G]$, $J=\ker(\mathrm{aug})$, where $W=\mathbf Z_{p^2}$ and $p\ge5$. Let $C$ be a finite free $W$-lattice with rationalization isomorphic to the rational augmentation representation. Then
$$
 H^1(G,C)\text{ has an element of order }p^2
 \quad\Longleftrightarrow\quad C\simeq J
 \quad\text{as }A\text{-modules}.                                      \tag{1}
$$

Given a $1$-cocycle $c$, define the $W$-linear map $F:J\to C$ by $F(g-1)=c(g)$ for $g\ne1$. These $g-1$ form a $W$-basis; the cocycle identity makes $F$ $A$-linear. Put $v=p^2\cdot1-N_G\in J$. Summing the cocycle identity over $G$ gives
$$
 (g-1)F(v)=p^2c(g).
$$
Since $C^G=0$, the equation $p[c]=0$ holds precisely when $F(v)\in pC$. In one direction a cobounding element $w\in C$ for $pc$ must satisfy $pw=F(v)$; in the other direction $w=F(v)/p$ is such an element.

The inclusion $J/pJ\hookrightarrow A/pA$ follows by reducing the split $W$-module augmentation sequence. The image of $v$ is $-N_G$, spanning the unique simple submodule of $J/pJ$. Indeed the augmentation ideal of $k[G]$, $k=W/p$, is nilpotent. Every nonzero submodule therefore contains a nonzero invariant, while invariants in the regular module are exactly $kN_G$. Since $|G|=0$ in $k$, that line belongs to the residual augmentation ideal.

If $p[c]\ne0$, the map $F$ modulo $p$ does not kill this unique socle. Its kernel is consequently zero. The two free $W$-modules have equal rank, so $F$ is an isomorphism. Conversely the augmentation sequence and $H^1(G,A)=0$ give $H^1(G,J)=W/p^2$; the class $g\mapsto g-1$ generates it. This proves (1).

## 2. The actual point embedding, rather than an arbitrary lattice

On the R1131 plane put
$$
 C=\ker(N_G:E(U)_p\to E(I)_p).
$$
The subscript $p$ denotes the actual $p$-completion; these point modules have no $p$-torsion. R1132 embeds $C$ by localization as the $A$-submodule $K\subset J$. Any $A$-isomorphism $J\to K$, followed by inclusion in $A$, is multiplication by an element $u\in A$: its associated $A$-valued cocycle is a coboundary, since $H^1(G,A)=0$. Conversely, if $K=uJ$, equality of rational ranks shows multiplication by $u$ is injective on $J$. Thus
$$
 C\simeq J \quad\Longleftrightarrow\quad K=uJ\text{ for some }u\in A.    \tag{2}
$$

For each order-$p$ subgroup $H$, $C^H=B_H(I)_p$, because the full norm on $H$-invariants is $p$ times the $U^H/I$ norm and the old point module has no $p$-torsion. If $K=uJ$, injectivity of multiplication by $u$ on $J$ gives $K^H=uJ^H$. In the repeated $G/H$ coordinate arrays this says
$$
 \rho_H(u)J_H=J_H^{1+\epsilon},
$$
where $\epsilon=1$ for a strict prescribed line, and $\epsilon=0$ otherwise. This is the actual R1131 local point index. Under the identification of $J_H$ with its rank-one $\mathbf Z_{p^2}[\zeta_p]$-module, it means that the evaluation of $u$ at every faithful cyclic angle has uniformizer valuation exactly $\epsilon$.

If $\epsilon=0$, reduction at $\zeta_p-1$ is augmentation modulo $p$. Hence $u$ is a unit of the local ring $A$ and $K=J$.

## 3. The nonstrict old-Sha branch

Write $M=E(U)_p$, $M_0=E(I)_p$, $V=N_GM$, and
$$
 \mathcal C=\ker\!\left(H^1(I,E)[p^\infty]\to H^1(U,E)[p^\infty]\right).
$$
Inflation–restriction gives $\mathcal C=H^1(G,M)$. To justify using the completed point lattice here, finite group cohomology commutes with flat $p$-completion of the finitely generated Mordell–Weil module; prime-to-$p$ torsion contributes zero. The trace sequence, $H^1(G,V)=0$, and the trace $p^2M_0$ on invariant points yield
$$
 0\longrightarrow V/p^2M_0\longrightarrow H^1(G,C)
 \longrightarrow\mathcal C\longrightarrow0.                          \tag{3}
$$

A class of order $p^2$ in $\mathcal C$ forces such a class in $H^1(G,C)$, so (1)–(2) and the nonstrict index force $K=J$. Conversely suppose $K=J$ and the original line projects to the nonzero prescribed old class $a\in\Sha(E/I)[p]$. The cyclic old-Sha construction gives $M^H=M_0\oplus C^H$. A generator of $H^1(G/H,C^H)=W/p$ therefore maps to the nonzero common old line $Wa$ in the Weil–Châtelet group.

Its inflation to $H^1(G,C)=W/p^2$ is $p$ times a generator. This follows directly from augmentation: a quotient basis vector repeats to $N_H\in A$, with augmentation $p$. Thus $pW/p^2$ survives in the quotient (3). Every nonzero $W$-submodule of $W/p^2$ contains $pW/p^2$, so the kernel in (3) is zero. We obtain
$$
 \mathcal C\simeq W/p^2,\qquad p\mathcal C=Wa,\qquad
 N_GE(U)_p=p^2E(I)_p.                                                 \tag{4}
$$
Together with R1132, this says that a $p^2$-capitulation class exists if and only if two independent first augmentation coefficients occur in the actual nonstrict point lattice. A $p^2$-division inside the entire Weil–Châtelet group is not, on its own, a division in the maximal divisible subgroup of the usual Sha.

## 4. Semilinear conjugation excludes maximal order in the strict branch

Suppose $\epsilon=1$ and that $H^1(G,C)$ has an element of order $p^2$. By (1)–(2), $K=uJ$ with every faithful cyclic evaluation of $u$ of exact uniformizer valuation one. Modulo $p$ put
$$
 k[G]=k[X,Y]/(X^p,Y^p),\qquad X=g_1-1,\quad Y=g_2-1.
$$
The constant term of $\bar u$ is zero. Write $\ell=aX+bY$ for its linear part. At the cyclic angle $g_1\mapsto\zeta_p^r$, $g_2\mapsto\zeta_p^t$, the first angular coefficient is $ar+bt$. Multiples of $p$ have angular valuation at least $p-1>1$. Therefore
$$
 ar+bt\ne0\quad\text{for every }(r,t)\in\mathbf F_p^2\setminus\{0\},
 \qquad [a:b]\notin\mathbf P^1(\mathbf F_p).                           \tag{5}
$$

The extension $U/I$ is anticyclotomic. Choose a prime of $U$ over the inert rational $p$. Its decomposition group over $\mathbf Q$ is generated by a reflection $\tau$, because $p$ splits in $U/I$ and $I_p/\mathbf Q_p$ is unramified quadratic. On $G$, $\tau$ acts by inversion; on $W$, by its nontrivial automorphism. In a rank-one $W$-basis of the completed local point group, this action is coefficient conjugation times a scalar unit. Since the chosen prime is fixed by $\tau$, the corresponding action on the local arrays is coefficient conjugation and inversion times that scalar. The actual global localization lattice $K$ is stable.

The degree-two image of $K=uJ$ modulo $p$ is
$$
 \ell\,\langle X,Y\rangle_k
 \ \subset\ (X,Y)^2/(X,Y)^3.                                        \tag{6}
$$
There is no truncation relation in degree two since $p\ge5$. Conjugation sends this plane to the one with linear factor $\bar aX+\bar bY$; inversion is minus on each degree-one variable. In the ordinary degree-two polynomial space the gcd of $\ell X$ and $\ell Y$ is $\ell$. Thus the common linear factor of the plane is unique up to scalar. Stability of (6) forces $[a:b]$ to be fixed by Frobenius, contradicting (5).

Consequently
$$
 pH^1(G,C)=0,\qquad p\mathcal C=0                                    \tag{7}
$$
for every R1131 strict plane. This applies to either an original point line or an original Sha line.

## 5. The original divisible norm on this same plane

The isogeny
$$
 E\times B_U\longrightarrow\operatorname{Res}_{U/I}E
$$
adds diagonal restriction and trace-kernel inclusion. Its rational inverse is a homomorphism after multiplying by a nonzero integer. Since $\Sha(B_U/I)[p^\infty]$ is finite by R1132, it follows on maximal divisible subgroups that
$$
 \operatorname{Div}\Sha(E/U)[p^\infty]
 =\operatorname{res}_{U/I}\operatorname{Div}\Sha(E/I)[p^\infty].
$$
For completeness, the image of the old divisible group is divisible; the isogeny and a rational inverse show its quotient in the new divisible group is finite. A divisible $p$-primary group of finite corank has no proper divisible subgroup with finite quotient, so that quotient is zero.

In the strict case take $\xi\in\operatorname{Div}\Sha(E/U)[p]$ and write $\xi=\operatorname{res}b$ with $b$ old and divisible. Then $pb\in\mathcal C$, so (7) gives $p^2b=0$. Therefore
$$
 \operatorname{cor}_{U/I}\xi=p^2b=0.                                 \tag{8}
$$
This is an equality on the same actual source and target; it closes the strict-plane norm route without changing fields.

## 6. What remains

The principal objective is still unproved. To pursue an integral-plane construction one must change the uniformly strict local-index condition, or prove full localization for a genuine nonstrict old-Sha plane and then identify the resulting order-$p^2$ class inside the original divisible usual Sha. Even that deeper capitulation is not by itself a contradiction to a positive old corank. An independent bound on that same old subgroup, or a direct cross-prime nonzero original certificate, is still needed.
