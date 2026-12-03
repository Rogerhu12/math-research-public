# R13. Compatible primitive Fourier kernels identify both original Mellin functions on the whole rational weight disk

**已证明。** 兼容的原始Fourier核给两原完整单位与固定最小标记单位的全函数恒等；归一化商在整个闭权盘下降至Q_p的亚纯函数，联合函数在每个Z_p权点精确取最小估价和最小零阶。此结论未界定中央点的共同高阶。

Let $E_d:y^2=x^3-d^2x$ for $d=137,219$, let $\lambda=(1+i)^3$, and take a sufficiently large good prime $p\equiv3\bmod4$. Put $\Phi=\mathbf Q_{p^2}$ and $N=p^2-1$. We use the original complete primitive-conductor Robert unit $g_d$, its fixed integer smoothing $u_d$, its invariant logarithm $z_d$ for $dx/(2y)$ and its primitive weight-one Mellin function $M_d$. Let $R_d$ and $R_*=R_{137}R_{219}([i]^*R_{219})$ be the actual minimal marked rational functions on $E_1$ constructed in [the fixed marked function](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md) and [the rational Coleman unit, §§1–3](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md). The marked functions retain the dyadic and odd parts of both primitive conductors as in those sources. Write $M_{R}$ for the actual primitive Mellin function of a marked unit on $E_1$ in their coordinate $Z=\bar\lambda z_1$. Let $M_J=-M_{R_*}/4$.

The cited rational-unit result already proves minimum order at zero and identifies the leading coefficient there by taking separate limits of three primitive period factors. Here compatible **primitive** Fourier kernels identify the full functions, with the variable period and conductor numerator cancelling identically. Their normalized quotient descends meromorphically to $\mathbf Q_p$. The valuation and local-order conclusions extend to every point of $\mathbf Z_p$.

## 1. The compatible periods and the exact identities

Choose $\sqrt d\in\Phi$ in the same local embedding as the marks. This is possible since a unit from $\mathbf F_p^\times$ is a square in $\mathbf F_{p^2}^\times$ and $p$ is odd. The map
$$
 \varphi_d:E_d\longrightarrow E_1,\qquad (x,y)\longmapsto(x/d,y/d^{3/2})
$$
is an isomorphism over $\Phi$. Its inverse is given by $(x',y')\mapsto(dx',d^{3/2}y')$. Both maps preserve the good formal groups integrally and commute with the chosen Gaussian endomorphisms, as is immediate for $[i]$ and for the integer multiplications. Pulling back the invariant differential gives $\varphi_d^*(dx'/(2y'))=\sqrt d\,dx/(2y)$ and hence
$$
                         Z\circ\varphi_d=\bar\lambda\sqrt d\,z_d. \tag{1}
$$

Fix a primitive generator of the dual Lubin–Tate module on $E_1$, the one defining the Fourier kernel with leading expansion $\exp(\Omega_{*,p}x Z)$. Pull its characters on each finite division group back through $\varphi_d$. These are compatible through the tower and primitive, since the isomorphism induces an isomorphism on the Gaussian division groups at every level and hence on their rank-one dual Tate modules. In particular this choice does not divide a generator by $p$. Equivalently the locally analytic character in the Fourier transform on $E_d$ is the pullback of the character on $E_1$. Its first derivative in the invariant coordinate, or (1) directly in the exponential, gives exactly
$$
                          \Omega_{d,p}=\bar\lambda\sqrt d\,\Omega_{*,p}. \tag{2}
$$
The local Lubin–Tate towers use Frobenius $[-p]$ on both sides. This construction compares the complete Fourier kernels in the stated frames; it does not require algebraicity of either individual period. The period convention and the interpolation for a general local column are in [the primitive supersingular Mellin theorem, (1)](../../../rank2-sha-infinitely-many-p/results/R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md).

For any positive integer $m$ put $n=1+Nm$. The proof of (1) in that source, namely the monomial Fourier identity and the primitive restriction to the units, gives for any of the norm-fixed units in its own frame
$$
                  M(m)=(1+p^{Nm-1})(Nm)!\,\Omega_p^{-Nm}h_n.     \tag{3}
$$
Although the source singles out $m=p^a$ for the limiting argument, the monomial computation itself applies at every positive integer $m$ since $Nm$ is divisible by $N$ and even. For the original and minimal individual units the exact weight identities are, respectively,
$$
 h_n^{(d)}=24(\lambda d)^n(u_d^2-u_d^n)c_n(d),\qquad
 h_n(R_d)=-4d^{n/2}c_n(d),\qquad c_n(d)\in\mathbf Q^\times .     \tag{4}
$$
These use the specified $f_d=\lambda d$ and real period as in [the full primitive E137 coefficients](../../../rank2-sha-infinitely-many-p/results/R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md), [the E219 primitive conductor and original smoothing, §2](../../Astra-ShaPair-4ec5e805-20261203/results/R2-e219-integral-usual-selmer-bound-at-every-depth.md), and (8)–(12) of the cited rational-unit result. As $n>2$, the Euler product at the stated weight is absolutely convergent and nonzero. Any other associate of the chosen conductor generator must be accompanied by its original marking; (4) uses the given one.

Using (2)–(4) at $m$ yields
$$
 \frac{M_d(m)}{M_{R_d}(m)}
  =-6(\lambda\sqrt d)^n(\bar\lambda\sqrt d)^{1-n}(u_d^2-u_d^n)
  =-6\lambda\sqrt d\,(u_d^2-u_d^n).
$$
Indeed $\lambda/\bar\lambda\in\mu_4$ and $4\mid n-1$. Define
$$
 S_d(U)=u_d^2-u_d\exp\!\big(U\log(u_d^N)\big).
$$
This is an analytic unit on the closed unit disk after excluding the fixed primes dividing $u_d(u_d-1)$. Its reduction is the nonzero constant $u_d^2-u_d$. The Mellin functions are analytic on this disk as well. By the analytic identity theorem, equality at the positive integers (already at $m=p^a$) gives the full function identities
$$
 \boxed{\,M_d(U)=-6\lambda\sqrt d\,S_d(U) M_{R_d}(U)\,},\qquad
 \boxed{\,M_J(U)=\sum_{d=137,219}
   \frac{t_d\,M_d(U)}{24\lambda\sqrt d\,S_d(U)},\quad
       (t_{137},t_{219})=(1,1+i)\,}.                             \tag{5}
$$
In the second formula, $M_{R_*}=M_{R_{137}}+(1+i)M_{R_{219}}$ follows either from the pullback by $[i]$ on the weight-one branch ($i^n=i$) and multiplicativity of units, or from (3) and analytic identity. If the initial primitive dual generator on $E_d$ is changed from the compatible one by a unit $v_d\in\mathcal O_\Phi^\times$, its period is multiplied by $v_d$, and its entire function in (5) acquires the factor $\exp(-U\log(v_d^N))$ by (3). This fully specified analytic unit leaves the valuations and orders below unchanged. On $E_1$ we always use one common kernel for its three units.

## 2. Meromorphic descent of the quotient

Put $F_d=M_{R_d}/\sqrt d$ and $Q=F_{137}/F_{219}$ over $\mathbf C_p$ on the disk. Neither factor is identically zero, by (3)–(4). At each positive integer $m$ the two common factors in (3), including the common period power, cancel. This gives
$$
 Q(m)=(137/219)^{(n-1)/2}\frac{c_n(137)}{c_n(219)}\in\mathbf Q^\times .
                                                                    \tag{6}
$$
At any $u\in\mathbf Z_p$ the quotient has a meromorphic germ, with poles and removable common zeros handled by subtracting the two individual vanishing orders. Write its Laurent series as $\sum_{j\ge k}q_j(U-u)^j$, with $q_k\ne0$. Take positive integers $m_b\ne u$ tending $p$-adically to $u$. The limit of $(m_b-u)^{-k}Q(m_b)$ equals $q_k$ and lies in the closed subfield $\mathbf Q_p$. Subtract this first term and repeat, dividing by the next power to obtain each coefficient as a limit in $\mathbf Q_p$. In particular the germ lies in $\mathbf Q_p((U-u))$ and its finite value, when defined after cancellation, belongs to $\mathbf Q_p$.

In fact $Q$ belongs to $\operatorname{Frac}(\mathbf Q_p\langle U\rangle)$ on the entire closed disk. Here is an elementary descent argument. At $u=0$ the preceding paragraph gives the formal Laurent series $Q\in\mathbf Q_p((U))$. Write $Q=f/g$ with $f,g\in\mathbf C_p\langle U\rangle$ and $g\ne0$. Scale both so one coefficient $g_j=1$. On the $\mathbf Q_p$-span $V$ of all their coefficients and $1$ there is a continuous $\mathbf Q_p$-linear functional $\ell:V\to\mathbf Q_p$ with $\ell(1)=1$. For a direct construction round the absolute value up to the next element of $p^\mathbf Z$ and assign size zero to zero. The resulting ultrametric norm scales by $|c|_p$ for $c\in\mathbf Q_p$. Begin with the identity on $\mathbf Q_p$ and add the countably many coefficients one at a time. At a finite stage $W$ the subspace is closed, as every finite-dimensional subspace over the complete local field is closed. For a new vector choose a nearest element of $W$ for the rounded norm: the distance is positive and the possible positive norm values are discrete away from zero. Subtract this nearest element to obtain $z$. For $w\in W$, $c\in\mathbf Q_p$, one has $\|w+cz\|\ge\|w\|$. For unequal sizes this follows from the ultrametric inequality; for equal sizes it follows from the minimizing property of $z$. Setting $\ell(w+cz)=\ell(w)$ therefore preserves the bound $\|\ell\|\le1$. This constructs the required functional on the union. Applying it coefficientwise to $gQ=f$ gives $\ell(g)Q=\ell(f)$ since every Laurent coefficient involves only finitely many terms and the coefficients of $Q$ belong to $\mathbf Q_p$. Both resulting series belong to $\mathbf Q_p\langle U\rangle$ by continuity, and $\ell(g)_j=1$. This proves the asserted descent. Equation (5) also gives meromorphic $\mathbf Q_p$-descent of $M_{137}/M_{219}$ for the two compatible original kernels, since its extra factor is $(137/219)S_{137}/S_{219}$.

## 3. Minimum valuation and minimum zero order at *each* rational weight

Set $b=(1+i)\sqrt{219/137}\in\mathcal O_\Phi^\times$. In the residue field $\mathbf F_{p^2}$,
$$
             \bar b^p/\bar b=-i\left(\frac{137\cdot219}{p}\right)\ne1 .
$$
Indeed Frobenius conjugates $i$ and acts on the square root by the listed quadratic character. Thus $\bar b\notin\mathbf F_p$. For every $v\in\mathbf Q_p$,
$$
                    v_p(v+b)=\min\{v_p(v),0\}.                  \tag{7}
$$
The equal-valuation case follows by reduction in the two residue fields.

At $u\in\mathbf Z_p$ where $F_{219}(u)\ne0$, the identity
$$ M_{R_*}=\sqrt{137}\,F_{219}(Q+b) $$
and (7) give
$$
 v_p(M_J(u))=\min_{d=137,219} v_p(M_{R_d}(u))
             =\min_{d=137,219} v_p(M_d(u)).                      \tag{8}
$$
The last equality uses the units in (5), and the factor $-1/4$ is a unit. If $F_{219}(u)=0$ and $F_{137}(u)\ne0$, (8) follows directly from the sum. If both vanish, both sides of (8) are $+\infty$.

For the exact local orders at that same $u$, write $e_d=\operatorname{ord}_u M_{R_d}=\operatorname{ord}_u M_d$, and let $A_d=[(U-u)^{e_d}]F_d$ be their normalized nonzero leading coefficients. If the orders differ, the smaller survives in the sum and its leading coefficient has exactly its individual valuation. If $e_{137}=e_{219}$, the removable value of $Q$ is $A_{137}/A_{219}\in\mathbf Q_p^\times$. Equation (7) applied to this ratio gives
$$
 \operatorname{ord}_u M_J=e_*:=\min_d e_d,\qquad
 v_p([(U-u)^{e_*}]M_J)=
 \min_{d:e_d=e_*}v_p([(U-u)^{e_d}]M_d).                         \tag{9}
$$
The same displayed conclusion holds in the unequal-order case already treated; $\sqrt d$ and the comparison factors are units. The proofs include every common zero and every pole of the quotient on $\mathbf Z_p$. They do not bound the shared order at zero: membership of both original germs in $U^4\mathbf C_p\langle U\rangle$ at a given prime is compatible with (5)–(9).