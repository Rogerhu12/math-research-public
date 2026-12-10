# R1703 — The integral module of all relative elliptic cocycles between deep layers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-all-relative-elliptic-cocycles-between-two-deep-layers-are-locally-trivial-with-their-integral-cyclic-module.md)。以下保留全部证明正文。

# All relative elliptic cocycles between two deep layers are locally trivial, with their integral cyclic module

Let $B_a/B_t/F$ and $E:y^2=x^3+225$ be as in [the full primary capitulation calculation](../notes/2026-12-10-the-full-primary-capitulation-kernel-between-two-deep-layers-from-the-actual-mordell-weil-components.md), with $F=\mathbf Q(\sqrt{-11})$, $1\le t<a$, and $p$ odd. Keep its actual norm-kernel Mordell–Weil support $I\subset[1,a]$. Write
$$
 U=I\cap[1,t],\qquad V=I\cap(t,a],\qquad T=[1,t]\setminus I,\qquad
 l=\#U,\quad v=\#V,\quad d_T=\sum_{i\in T}\varphi(p^i).
$$
For any such index set put $P_J(X)=\prod_{i\in J}\Phi_{p^i}(X)$. The positive common Selmer line at the top is $L_a$ and $p^s=\#(L_a\cap M_F)$, where $M_F=E(F)\otimes\mathbf Q_p/\mathbf Z_p$. Define
$$
                 b=v-\min\{v,\max(0,s-l)\}.
$$
Use one cyclic generator $\sigma$ at the top, let $\Gamma=\operatorname{Gal}(B_a/B_t)$ and let $X$ act by $\sigma$. The $p$-primary kernel of restriction on the entire Weil–Châtelet group over $B_t$ belongs to its usual Tate–Shafarevich group. As a module with the cyclic action it is
$$
 H^1(\Gamma,E(B_a))[p^\infty]\ \simeq\
 \frac{(\mathbf Z/p^v)[X]}
      {\big((X-1)P_T(X),\ p^bP_T(X)\big)} .                          \tag{1}
$$
When $v=0$ the group is zero. In particular its underlying finite group is
$$
            (\mathbf Z/p^v)^{d_T}\oplus\mathbf Z/p^b.                 \tag{2}
$$
The negative reflection eigenspace has exactly $d_T/2$ of the factors of length $v$; the remaining factors are positive. If $v=1$, its reduction and the actual group agree and it is one Jordan block for $X-1$, of length $d_T+b$ if this is positive. The presentation includes the entire $p^v$-integral action for nonadjacent fields.

## The actual point lattice inside its rational representation

All point lattices in the proof are tensored over $\mathbf Z$ with $\mathbf Z_p$. There is no rational $p$-primary torsion over $B_a$. Denote the top point lattice by $M$, the base point lattice by $M_0$ and the absolute trace-zero point lattice at the top by $P$. Embed $M_0$ diagonally in $M$. On rational representations $M_0\oplus P$ has full rank. The group $P$ is free of rank one over $R_I=\mathbf Z_p[X]/(P_I)$ when $I$ is nonempty. For clarity, the dual of the divisible point group of the top norm kernel is the torsion-free quotient $R_I$ of the original free Selmer lattice. The point lattice is its $\mathbf Z_p$-linear contragredient. For any monic $P_I$ of degree $d>0$, the coefficient of $X^{d-1}$ in a product reduced modulo $P_I$ gives a perfect integral form on $R_I$. Its matrix in the increasing powers is triangular after reversing one ordering and has unit antidiagonal. The involution $X\mapsto X^{-1}$ preserves the ideal since $P_I$ is reciprocal with unit constant. This proves the asserted freeness for the original point lattice and action. If $I$ is empty all norm-zero point groups vanish, which is already covered.

There is an integral gluing between $M_0$ and $P$. In their respective rational spaces let the torsion coordinates mean quotient by the integral lattice. The finite quotient $M/(M_0\oplus P)$ embeds with its two coordinates in these torsion groups. The coordinate maps are injective: both intersections with the two rational subspaces are precisely the original lattices. For $P$ this follows from exact vanishing of the trace, and for $M_0$ it follows from being fixed by $G$ and the vanishing of $p$-primary torsion. Equivalently the addition isogeny gives exactly the common kernel on the two divisible groups of points. By the common-line calculation in the cited source this kernel is $L_a\cap M_F\cap M_{H_a}$ in the top Selmer group. Its order is $p^u$, with
$$
                       u=\min(s,l+v).
$$
Indeed $M_{H_a}[X-1]$ is the subgroup of the cyclic $L_a$ of order $p^{l+v}$. Thus when $u>0$ the gluing requires just one additional generator, whose $P$-coordinate modulo $P$ generates the unique subgroup of order $p^u$ in $(P\otimes\mathbf Q_p/\mathbf Z_p)[X-1]$.

This coordinate is explicit in any fixed free generator of $R_I$. Let
$$
                   A_I(X)=\frac{P_I(X)-p^{l+v}}{X-1}.
$$
It has leading coefficient one and $(X-1)A_I=-p^{l+v}$ in $R_I$. The element $A_I/p^u$ modulo $R_I$ has order $p^u$ and is fixed by $X$. Thus a generator of the gluing has $P$-coordinate congruent to a unit integer multiple of $A_I/p^u$. Replacing the generator or adding integral coordinates has no effect on the resulting image ideal. For $u=0$ one can use the same formula with integral coordinate and the resulting relation is redundant.

## The relative norm and the full local comparison

For $\Gamma$ use $h=\sigma^{p^t}$. Cyclic cohomology expresses $H^1(\Gamma,E(B_a))[p^\infty]$ as the relative norm-zero point lattice modulo $(h-1)M$. This computation with completed lattices follows either by flat base change on the two cyclic operators or by projecting away the prime-to-$p$ torsion. The relative norm-zero lattice is contained in $P$, since a zero relative norm gives absolute norm zero. In $R_I$ it is exactly $P_U R_I\simeq R_V$. Indeed the relative norm acts by its nonzero degree on every component in $U$, and by zero on each component in $V$. Monic division shows that the integral elements vanishing throughout the $U$ components comprise precisely $(P_U)$. If $V$ is empty this already proves the zero assertion.

In the coordinates of $R_V$ on this kernel, the image $(h-1)P$ is generated by $(X-1)P_T$, because
$$
               X^{p^t}-1=(X-1)P_U P_T.
$$
The image of $(h-1)M_0$ is zero. On the extra gluing generator the additional relation is a unit multiple of $p^{l+v-u}P_T$, modulo the first ideal. This follows by multiplying its explicit coordinate by $X^{p^t}-1$ and dividing out the factor $P_U$ on the relative kernel. Finally $P_V\equiv p^v\bmod(X^{p^t}-1)$ since each higher cyclotomic factor is the sum of $p$ powers of $X^{p^t}$. The same congruence holds modulo $(X-1)P_T$, a divisor of $X^{p^t}-1$. The two relations in $R_V$ therefore give exactly the ring on the right of (1), since $\min(v,l+v-u)=b$. This proves the group-cohomological presentation before imposing any local conditions.

Over $\mathbf Z/p^v$, the monic first relation $(X-1)P_T$ gives a free module on the $d_T+1$ elements $1,X,\ldots,X^{d_T-1},P_T$. The last element is fixed by $X$, so its multiples generate just a single free summand over the scalars. The second relation reduces that summand to length $b$. This proves (2), also when $T$ is empty. In particular the total length is $v d_T+b$. The full usual capitulation theorem cited above independently gives the same length for the kernel of restriction on the usual Tate–Shafarevich group. Inflation identifies the present group-cohomological calculation with the entire kernel on global elliptic cohomology. The inclusion of the usual kernel in the global one is thus an equality of finite groups. The two signs follow from the same usual theorem. When $v=1$, reduction of every $\Phi_{p^i}$ is $(X-1)^{\varphi(p^i)}$. Formula (1) then gives the stated single block directly.
