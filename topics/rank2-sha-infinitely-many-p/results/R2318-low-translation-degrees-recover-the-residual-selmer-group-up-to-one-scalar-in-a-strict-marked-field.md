# R2318 — Low translation degrees recover the residual Selmer group up to one scalar in a strict marked field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-low-translation-degrees-recover-the-residual-selmer-group-up-to-one-scalar-in-a-strict-marked-field.md)。以下保留全部证明正文。

# Low translation degrees recover the residual Selmer group up to one scalar in a strict marked field

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large prime splitting completely in $K(E[20])$. Choose one place $\mathfrak p\mid p$ and its CM uniformizer $\pi$. Put $k=\mathbf F_p$, $F=K(E[\pi])$ and $\Delta=\operatorname{Gal}(F/K)$. Let $\beta:\Delta\simeq k^\times$ be the action on the chosen division line, and let $e_j$ denote projection to the $\beta^j$ component, using Teichmüller lifts over $\mathbf Z_p$. For a nonzero residual strict mark $x$ in this first slot, let $M/F$ be its cyclic extension of degree $p$ and $J=M^\Delta$ for a choice of complement. Thus $M/K$ has group $C\rtimes\Delta$ with $C=\langle\sigma\rangle$ of order $p$ and $\delta\sigma\delta^{-1}=\sigma^{\beta(\delta)}$. The extension $M/F$ is everywhere unramified and splits at $p$ and the old bad places. One can choose $x$ from the integral span of the old rational points, as in [R2314](../notes/2026-12-12-a-degree-p-one-sided-ray-bound-for-the-original-corank-and-the-stable-and-transient-unit-norm-groups.md).

Let $U_L$ mean the ordinary global units and $V(L)\subset L^\times/L^{\times p}$ the everywhere virtual units, with all valuations divisible by $p$. Let $V_{\mathfrak p}(L)$ impose in addition local $p$th powers at all places over $\mathfrak p$. Use additive notation for these spaces. For $Z=U/p,V,V_{\mathfrak p}$ define
$$
 Q_h(Z)=Z(J)\cap\ker((\sigma-1)^{h+1}: Z(M)\longrightarrow Z(M)).
$$
Here $Z(J)$ is identified with $Z(M)^\Delta$ by restriction. Let $s=\dim_k\Sha(E/\mathbf Q)[p]$.

**Theorem.** Suppose $2\le b\le p-2$ and each $2\le j\le b$ satisfies $e_j\mathrm{Cl}(F)[p]=0$ and injectivity of $e_j(U_F/p)\to F_v^\times/F_v^{\times p}$, where $v$ is the unique place over $\mathfrak p$. In both orientations these hypotheses hold for $b=\lfloor\sqrt p/(\log p)^a\rfloor$ on a relative-density-one set of study primes, for any fixed $a>1/2$, by [R2299](../notes/2026-12-12-a-growing-range-of-vanishing-ordinary-and-one-prime-class-groups-in-every-cm-division-layer.md). Then there is a linear map $\lambda_x$ from the full residual Selmer group of the reflected CM line into the one-dimensional space of local units of $K_{\mathfrak p}$ modulo $p$th powers. With the chosen generator and an identification of the coefficient line one has
$$
 Q_b(V_{\mathfrak p})=Q_1(V_{\mathfrak p})\simeq\ker\lambda_x,\qquad
 \dim Q_b(V_{\mathfrak p})=2+s-\operatorname{rank}\lambda_x.       \tag{1}
$$
Testing local powers in $V(J)$ at the single ramified place over $\mathfrak p$ suffices. In particular $\dim Q_b(V_{\mathfrak p})\le2$ implies that the entire usual $\Sha(E/\mathbf Q)[p^\infty]$ is zero. This implication also holds using the larger $V_{\mathfrak p}(J)$. The parity used here is the evenness of the divisible corank for this curve together with the perfect alternating Cassels pairing on the finite quotient, so $s$ is even. Every nonzero primary group contains an element of order $p$.

There is an exact description for genuine units at *all* translation degrees. Let
$$
 c_h=\dim_k e_h\ker(\mathrm{Cl}(F)[p^\infty]\to\mathrm{Cl}(M)[p^\infty]),
 \qquad \delta_h=\dim_k e_h(U_F/N_{M/F}U_M).
$$
The capitulation kernel is killed by $p$. For $1\le h\le p-2$ one has
$$
 \dim_k Q_h(U/p)/Q_{h-1}(U/p)=1-\delta_h+c_h.                    \tag{2}
$$
For every $2\le h\le b$ with $\delta_h=0$, there is a genuine global unit of $J$ whose localization at the ramified place has top nonzero tame component exactly $h$. These units are independent locally. Writing $P=\mathrm{Cl}(M)[p^\infty]$, $c=\sum_h c_h$, and $d_p$ for the generator rank of a finite abelian $p$-group gives
$$
 \dim_k\operatorname{loc}_{w_{\rm ram}}(U_J/p)\ \ge\
 \max\{b-c,\ b-2-d_p(e_2P),\ 0\}.                                \tag{3}
$$
The first lower bound only requires the norm and capitulation data in $M/F$. The second improves the bound by the *length* of $e_2P$ to one by its $p$-rank.

The three-conjugate test in a division field of a generally non-strict opposite point, with conditions at both $p$-places, occurs at all exponents in [R2247](../notes/2026-12-12-three-conjugate-values-in-one-division-point-field-recover-every-truncated-usual-primary-group.md). Here the mark itself is strict and its cyclic extension everywhere unramified. This yields exact global virtual-unit lifting, a single local scalar for the full reflected residual Selmer group, an interval containing no additional local-power classes, and the unit formula (2). The count of failures of true unit norms by adjacent class-group lengths used in (3) is the last section of [R2302](../notes/2026-12-12-three-integral-strict-marks-force-exponentially-many-central-ideal-classes-in-each-small-weight.md).

## The global first difference

In $k[C]$ put $T=\sigma-1$ and $t=e_1T$ for the conjugation action on the group ring. Then $t\equiv T\bmod T^2$, so $t$ generates $(T)$, has exact tame weight one, and
$$
                  t^{p-1}=T^{p-1}=1+\sigma+\cdots+\sigma^{p-1}.
$$
Thus $Q_h$ can be computed with $t$ and $t$ agrees with $T$ on $\ker T^2$. There are no $p$th roots of unity other than $1$ in $M$. Indeed $M/F$ splits at $v$, and $F_v$ has no $\mu_p$ by non-anomalous ordinary reduction, as in R2299. Kummer inflation-restriction therefore gives $(M^\times/M^{\times p})^C=F^\times/F^{\times p}$. The everywhere virtual condition descends across $M/F$ since it is unramified, and across $M/J$ since its degree is prime to $p$. At places over $\mathfrak p$ the same descent holds for local $p$th powers since $M/F$ splits there. Units modulo powers descend across $\Delta$ by its prime-to-$p$ order and the unit norm.

We have $V(K)=0$ since $\mathrm{Cl}(K)=1$ and $U_K=\mu_6$. Thus $Q_0(V)=0$. Every $\alpha\in V(J)$ also satisfies $t^{p-1}\alpha=0$ since the sum of its $p$ conjugates is the restriction of $N_{J/K}\alpha\in V(K)$. We claim
$$
           t:Q_1(V)\ \xrightarrow{\ \sim\ }\ e_1V(F).              \tag{4}
$$
The image inclusion is immediate from tame equivariance and $C$-invariance of $t\alpha$. Its kernel is $Q_0(V)$. For surjectivity take $u\in e_1V(F)$ and a representative with all valuations divisible by $p$. At each inert place of $M/F$ this representative is a norm since the extension is unramified and the valuation is divisible by $p$. The other local norms are automatic. The cyclic Hasse norm theorem supplies $z\in M^\times$ of norm the representative. In $M^\times/M^{\times p}$ take $a_0=t^{p-2}e_1z$. It has weight zero, $t a_0=u$ and $t^2a_0=0$. The divisor of $a_0$ modulo $p$ is $C$-invariant, since $u$ is virtual, and $\Delta$-invariant by construction. It is therefore the extension of a divisor of $K$ modulo $p$: the ramification indices of $M/K$ divide $p-1$ and are invertible modulo $p$, and the coefficients of an invariant divisor are constant on each orbit. Since $\mathrm{Cl}(K)=1$ the latter divisor is principal. Subtract its generator from $a_0$ in additive notation. This leaves the difference unchanged and makes the resulting $a$ virtual. By descent $a\in Q_1(V)$. This proves (4), including independence from the norm lift and divisor adjustment for fixed $\sigma$.

If $a\in Q_h(V_{\mathfrak p})$ has exact degree $h$, its terminal difference $t^ha$ is a nonzero class in $e_hV_{\mathfrak p}(F)$. The virtual-unit exact sequence $0\to U_F/p\to V(F)\to\mathrm{Cl}(F)[p]\to0$ and the two hypotheses on $h$ imply $e_hV_{\mathfrak p}(F)=0$ for $2\le h\le b$. This proves $Q_b(V_{\mathfrak p})=Q_1(V_{\mathfrak p})$.

## The local scalar and its reflected source

At the chosen place $\mathfrak p$, the decomposition group in $M/K$ is a complement $\Delta$. Choose the place $w_0$ of $M$ whose decomposition group is the chosen complement; conjugation by $C$ is transitive on complements. Thus
$$
 J\otimes_K K_{\mathfrak p}=K_{\mathfrak p}\times F_v,
$$
since $\Delta$ has the two orbits $\{0\}$ and $k^\times$ on the affine line. Here $F_v/K_{\mathfrak p}$ is totally ramified of degree $p-1$. For a virtual $a\in V(J)$ its norm to $K$ is zero modulo powers. Consequently the class at the degree-one factor is the negative norm of its class at the ramified factor. A zero at the ramified factor is equivalent to both local zeros.

If $u\in e_1V_{\mathfrak p}(F)$ and $a$ is its unique lift in (4), the localizations of $a$ at the $p$ places of $M$ over $v$ are the same after transport to $M_{w_0}=F_v$. Indeed $Ta=u$ vanishes at all these places. The common value is $\Delta$-invariant and hence descends uniquely to $K_{\mathfrak p}^\times/K_{\mathfrak p}^{\times p}$. Its valuation is zero modulo $p$ because $a$ is virtual and $F_v/K_{\mathfrak p}$ has degree prime to $p$. This is the scalar $\lambda_x(u)$ in the stated local unit line. Conversely if $a\in Q_1(V_{\mathfrak p})$ then $ta$ lies in $e_1V_{\mathfrak p}(F)$ and its scalar vanishes. This identifies the kernel exactly.

For completeness, the source is the usual residual Selmer group over $K$ of the opposite line $W=k(\bar\beta)$, where $\bar\beta=\chi_{\rm cyc}\beta^{-1}$ modulo $p$. After trivializing the factor $k(\beta)$, the Kummer projection $e_1H^1(F,\mu_p)$ is $H^1(K,W)$ by prime-to-$p$ descent. At good finite places away from $p$ the virtual-unit condition is the unramified Kummer condition, and $F/K$ is unramified there. At the old bad places over $2,3,5$ the local cohomology in this slot is zero by the vanishing of the invariants of both $W$ and its Tate dual and the local Euler characteristic, as in [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md). At $\mathfrak p$ the opposite line is étale and non-anomalous, so its finite local condition is zero; restriction to $F_v$ is injective. At $\bar{\mathfrak p}$ the opposite line is connected, its dual is étale non-anomalous, and its finite local Kummer condition is the full one-dimensional $H^1$. The valuation condition there is automatic: the decomposition subgroup in $\Delta$ acts nontrivially by $\beta$ by the same non-anomalous unit root, so the permutation module of primes over $\bar{\mathfrak p}$ has zero $e_1$ component. This proves the asserted identification. Finally, restriction in the quadratic extension $K/\mathbf Q$ identifies the rational residual Selmer group with the invariants of the direct sum of the two CM-slot Selmer groups. Conjugation exchanges them, so projection onto either one is an isomorphism. The rational Kummer sequence, rank two and absence of rational $p$-torsion give dimension $2+s$. This finishes (1).

## All translation degrees of the genuine units

Complete the unit groups at $p$ where integral additive notation is used. They have no $p$-torsion. Multiplication by $p$ gives the equivariant exact sequence
$$
 0\longrightarrow U_F/p\longrightarrow(U_M/p)^C
 \xrightarrow{\partial}H^1(C,U_M)[p]\longrightarrow0.            \tag{5}
$$
In the last group the $\Delta$-action includes its conjugation on $C$. Hilbert 90 and the principal ideal sequence identify this $H^1$ with the capitulation kernel: invariant principal ideals of $M$ which are extended base ideals are taken modulo extended principal ideals of $F$, and all invariant ideals are extended since $M/F$ is unramified. After $p$-completion this gives the same group since it is killed by $p$.

The terminal map $a\mapsto t^h a$ embeds $Q_h(U/p)/Q_{h-1}(U/p)$ into $e_h(U_M/p)^C$. We determine its intersection with the left term of (5). For $h\ge1$, if a genuine $u\in U_F$ modulo $p$ occurs as such a terminal value, then $u$ in the completed unit lattice of $M$ has an expression
$$
                          u=(\sigma-1)b+pd,\qquad b,d\in U_M\otimes\mathbf Z_p .
$$
Applying $N_C$ gives $pu=pN_Cd$, so $u=N_Cd$. Since $U_F/NU_M$ is killed by $p$, the conclusion is a true norm condition on ordinary units and is independent of lifts. Conversely for any class from an actual unit norm $u$ in $e_h(U_F/p)$ choose $z\in e_h(U_M/p)$ such that $N_Cz=u$. Then $a=t^{p-1-h}z$ has weight zero, $t^ha=u$ and $t^{h+1}a=0$. Thus the intersection is exactly the image of true norms inside $e_h(U_F/p)$, of dimension $1-\delta_h$, since each nontrivial weight has global unit rank one. This rank follows from the regular permutation representation of $\Delta$ on the complex places over the single complex place of $K$, with its trivial summand removed.

The induced map from this terminal subspace to (5)'s last term shows
$$
            \dim \operatorname{gr}_h(U_J/p)\le 1-\delta_h+c_h .
$$
Now sum these inequalities. All of $U_J/p$ has degree at most $p-2$, since its norm to $K$ is a $p$th power; its degree-zero part is zero. Its total dimension is $p-1$ by Dirichlet. The unit Herbrand quotient for $M/F$ is $1/p$: rationally the $C$-module of units is the regular representation repeated $p-1$ times with a trivial summand removed, by the action on complex places. A regular lattice has quotient $1$, the trivial lattice has quotient $p$, and finite index does not change this quotient. Consequently
$$
            c=1+\dim_k(U_F/NU_M)=1+\sum_{h=1}^{p-2}\delta_h .
$$
Here the trivial components of $U_F\otimes\mathbf Z_p$ and of $\mathrm{Cl}(F)[p^\infty]$ vanish by prime-to-$p$ descent to $K$. The sum of all the right sides is exactly $p-1$. Every individual inequality is therefore an equality. In particular (5) maps the degree-$h$ terminal subspace surjectively to the *entire* $e_h$ capitulation kernel with the genuine norm line as its kernel when $\delta_h=0$, and with zero kernel otherwise. This proves (2).

## Reading independent genuine units at the ramified place

If $a\in V(J)$ put $f(i)=\operatorname{loc}_{w_0}(\sigma^i a)$ for $i\in k$, using the semilocal identification above. Then $T$ acts on $f$ by the ordinary forward difference, and $f(\beta(\delta)i)=\delta f(i)$. The values are in the unit quotient of $F_v$. A function on $k$ has a unique interpolating polynomial of degree at most $p-1$ with these vector coefficients. Its $l$-th coefficient has tame weight $l$. Because $N_Ca=0$, its leading coefficient in degree $p-1$ vanishes, or equivalently the $(p-1)$-st difference is zero. Therefore the weights $0,\dots,p-2$ are distinct and the local value at $i=1$, viewed in the ramified factor $F_v$ of $J$, has its $e_l$ projection equal to the coefficient of $i^l$.

For every $2\le h\le b$ with $\delta_h=0$, use the norm lift in the proof of (2) for a generator $u_h$ of $e_h(U_F/p)$. By hypothesis $\operatorname{loc}_v(u_h)\ne0$. The resulting $a_h$ is a class of an ordinary unit of $J$ of degree $h$. Indeed at the local level its interpolating polynomial has degree at most $h$, and its coefficient in degree $h$ is $\operatorname{loc}_v(u_h)/h!$. This follows from $t^ha_h=T^ha_h$ on $\ker T^{h+1}$. It is nonzero. The ramified local values for all such $h$ are therefore independent by their different highest nonzero weights. There are at least $b-1-\sum_{h=2}^b\delta_h\ge b-c$ of them.

For the other estimate, use the integral eigenoperator $t_0=e_1(\sigma-1)\in\mathbf Z_p[C]$ and (4)–(5) of R2302. There is a surjection $t_0^{b-2}:e_2P\to e_bP$, and the length of its kernel is $\sum_{h=3}^b\delta_h$. Also $e_2P\subseteq(\sigma-1)P$, since $e_2\mathrm{Cl}(F)[p^\infty]=0$ and $P/(\sigma-1)P$ maps isomorphically under norm to the Artin kernel in the base class group. On $(\sigma-1)P$ the cyclic norm is zero, so this is a $\mathbf Z_p[\zeta_p]$-module. The image of $t_0$ is a uniformizer and $p$ is a unit times its $(p-1)$-st power. The kernel of $t_0^{b-2}$ in $e_2P$ is consequently killed by $p$, as $b-2\le p-1$. Its length is at most $d_p(e_2P)$. Discarding just these failed weights among $3,\ldots,b$ proves (3), including $b=2$ with the empty interval.

The local map in (1) and the independent ordinary units in (3) are realized inside the same degree-$p$ marked field. The estimates leave open whether the kernel in (1) has dimension at most two at infinitely many distinct $p$. A growing supply of independent ordinary units in (3) alone does not bound that kernel: high translation degrees and the ordinary ideal classes of $J$ both enter the full virtual-unit space.
