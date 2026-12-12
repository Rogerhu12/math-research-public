# R2660 — The integral Pfaffian of the two-source point quotient on arbitrary simultaneously regular ring class groups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-integral-pfaffian-of-the-two-source-point-quotient-on-arbitrary-simultaneously-regular-ring-class-groups.md)。以下保留全部证明正文。

# The integral Pfaffian of the two-source point quotient on arbitrary simultaneously regular ring class groups

Let $K=\mathbf Q(\sqrt{-3})$ and let $A,B,C$ be the curves $y^2=x^3+a$ for $a=225,2025,25$, respectively. Keep the two old maps and their normalizations in [the split ring class system of companion quotients](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md). Let $p$ be sufficiently large for the fixed exclusions there and in [the angular Selmer presentation](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md). At a finite set $S$ of good split rational primes $q$, require
$$
 6p\mid q-1,\qquad p\nmid\#A(\mathbf F_q)\#B(\mathbf F_q)\#C(\mathbf F_q).    \tag{1}
$$
Let $G$ be any quotient of the full ring class $p$-group $G_S=\prod_{q\in S}G_q$, where $|G_q|=p^{v_p(q-1)}$. For each such quotient take the traces of both points to its field, denoted $U_G,U'_G$, with $U'_G$ the exchanged point. Write $O$ for the completed integers of a CM component above $p$, $R=O[G]$, and $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$.

**Theorem.** The quotient $U_G=\Theta_G U'_G$ on the free common-target $B$ point module admits the identity
$$
                (\Theta_G)=(\operatorname{Pf}N_G)\quad\text{in }R,             \tag{2}
$$
where $[R^d\xrightarrow{N_G}R^d]$ is an integral minimal alternating representative of the original usual Selmer complex of $A$. In particular the genuine two-source point quotient generates a square root of the marked determinant ideal that is a Pfaffian ideal on the whole group ring. This holds for nonsimple groups and cyclic coordinates of unbounded $p$-power order. The alternating representatives in (2) may be chosen by projection from the full product to any of its quotients. The proof treats the missing-conductor characters before extracting the square root.

## The two trace operators and a unit on all conductor strata

Put $\mathcal R=\mathcal O_K\otimes\mathbf Z_p$. On the full product, the proof of the free-module assertion in the split ring class system applies with (1). The local groups for $B[p]$ and $C[p]$ at both places above every $q$ are zero by the local Euler characteristic and the two invariant vanishings. The fixed old conditions and the invariant Selmer argument therefore give base invariant spaces $(\mathcal R/p)Q$ for $B$, $Q=(-9,36)$, and zero for $C$. If $\delta\in\mu_3$ is the cubic multiplier at $\mathfrak q$ on the isomorphism $C\to A$, write $f=\psi_A(\mathfrak q)$, $g=\bar f$, so $fg=q$, $f_C=\bar\delta f$, $f_B=\delta f$. At either coefficient embedding the vanishing of $a_q(A)-\delta-\bar\delta$ modulo $p$ would make the roots of $A$ equal to $\delta,\bar\delta$, since $q=1$ in the residue field. Thus one of the three curves would have residual eigenvalue one. The same argument with $C$ in place of $A$ applies by cyclic permutation. Both trace operators below consequently are units, since their augmentations are units.

In particular the norm to $K$ of $U'_S$ is a unit multiple of $Q$. The argument using the norm socle of $(\mathcal R/p)[G_S]$ from the split ring class system gives the free point module $\mathcal R[G_S]U'_S$ and $\Sha(B/L_S)[p^\infty]=0$. To recall why it attains the full dimension, a module over a finite $p$-group in characteristic $p$ embeds in as many copies of the regular module as the dimension of its invariant space. This follows by dualizing generators of the dual. The independent norm images of $U'_S$ and $\sqrt{-3}U'_S$ already generate two full regular copies over $\mathbf F_p$. This exhausts $\operatorname{Sel}_p(B/L_S)$. There is no residual point torsion, so Kummer and Nakayama give the assertion. The norm to an intermediate quotient sends a regular generator to a regular generator of its invariant module. The quotient $\Theta_G$ is thus the group-ring projection of $\Theta_S$.

Let $\rho$ be arithmetic Frobenius on the other coordinates at $\mathfrak q$. In the full product choose its lift with trivial $q$-coordinate. Forgetting $q$ multiplies the lower-level $\Theta$ by $H_C/H_A$, where
$$
 H_C=\bar\delta f+\delta g-\delta\rho-\bar\delta\rho^{-1},
 \qquad H_A=f+g-\bar\delta\rho-\delta\rho^{-1}.                      \tag{3}
$$
These are fixed by $\dagger$, which conjugates the CM coefficients and inverts the group. For the marked Robert arrays $Z_D$ on the same antidiagonal, deleting the two Euler factors at a missing $q$ multiplies the primitive value by
$$
 E_A=(1-f\rho/q)(1-g\rho^{-1}/q),\qquad
 E_C=(1-\bar\delta f\rho/q)(1-\delta g\rho^{-1}/q).                  \tag{4}
$$
We use the arithmetic character convention $L(\psi_D\chi,1)$ at the Fourier variable of (3). Reversing the labeling everywhere gives the same ideal result. These Euler factors are units by (1). The normalized arrays here may have their fixed Betti translates, smoothing and study factors divided out, all by group-ring units as in [the integral Robert comparison, §2](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md). Its fixed scalar after period normalization is a unit outside a fixed finite set. In particular $Z_C$ is a unit at every $S$, by its fixed nonzero augmentation value with precisely the unit Euler deletions.

Form the ratio on the lower product
$$
                  V_q=(H_C/H_A)^2 E_C/E_A .
$$
It satisfies the coefficientwise congruence
$$
                           V_q=1\pmod{(q-1)}.                        \tag{5}
$$
Indeed modulo $q-1$ one has $g=f^{-1}$. For any unit $t$ the Laurent identity
$$
 (f+f^{-1}-t-t^{-1})^2
   =(1-ft)(1-f^{-1}t)(1-f/t)(1-f^{-1}/t)
$$
holds by multiplication. In the numerator substitute $f_C=\bar\delta f$ and $t_C=\delta\rho$, and in the denominator use $f_A=f$ and $t_A=\bar\delta\rho$. The common factors are $1-\bar\delta g\rho$ and $1-\delta f/\rho$. Both are units, being the two factors for the third curve in the corresponding orientation, and the surviving factors are exactly those of $E_A/E_C$ in (4) modulo $q-1$. The common-factor cancellation can equally be checked by cross multiplication before reduction. This proves (5) in the group ring, including its nonreduced residue quotients.

Writing $N_q=\sum_{g_q\in G_q}g_q$, the element
$$
             W_q=1+N_q\,\frac{V_q-1}{|G_q|}                         \tag{6}
$$
is integral on the full product by (5). It is a unit since $N_q$ has zero residual augmentation. Evaluation gives $W_q=1$ on characters nontrivial at $q$ and $W_q=V_q$ on characters trivial there. For several missing letters, (3) can be applied successively and the Frobenius labels project compatibly. The ratio of the two squared point traces consequently accumulates the product of the missing $(H_C/H_A)^2$, while the ratio of the marked arrays accumulates the product of their $E_A/E_C$. On the exact conductor, the primitive Yuan–Zhang–Zhang comparison of the split ring class system gives the point norm-squared as the fixed constant times $L(\psi_A\chi,1)/L(\psi_C\chi,1)$. Its proof uses the split downward orbit, the nonzero exchanged point in each character and the common ramified local integrals. The old sign and vector calculation applies since the characters have $p$-power order. At the empty conductor the original point and original marked $A$ value both vanish. Fourier inversion with $\prod W_q$ therefore gives
$$
                       (\Theta_S\Theta_S^\dagger)=(Z_A)
$$
on each component after the harmless unramified coefficient extension for the marking. The conjugation rule for the original map in the integral Robert comparison, §1, gives $cU_S=b\rho_0 U_S$ with a norm-one CM scalar and a translate. Indeed conjugation carries the downward tuple to another such tuple, and the independent local torus translations can be performed on all its coordinates. The old map and its scalar are unchanged. With $cU'_S=HU'_S$ and $HH^\dagger=1$ by freeness, this yields $H\Theta_S^\dagger=b\rho_0\Theta_S$. Thus $(\Theta_S^2)=(Z_A)$. The angular Selmer presentation and faithful flat descent show, on every such full product, that
$$
                  (\Theta_S^2)=((\operatorname{Pf}N_S)^2).          \tag{7}
$$

## Extraction over the original integral group ring

A square equality of principal ideals over a finite group ring does not by itself give (2). Fix the old full product and put $R_0=O[G_S]$. For each positive integer $n$ append a fresh regular conductor and retain a cyclic quotient of order $p^n$ at that prime. Use [the joint prescription of tame depths](../notes/2026-12-12-all-tame-depths-on-one-optimal-prime-and-a-canonical-free-summand-measuring-the-original-selmer-corank.md) and [the construction of the alternating first obstruction](../notes/2026-12-12-the-minimum-degree-of-the-genuine-joint-toric-period-equals-the-full-original-selmer-dimension.md). One prescribes residual Frobenius $-1$ on $A[p]$, trivial cyclotomic action modulo $p^n$, and an invertible alternating obstruction. The latter two prescriptions are compatible by the commuting scalar and central commutator argument of the cited results. At this prime the residual eigenvalues on $B,C$ are $-1$ times cube roots, so neither has eigenvalue one. This ensures (1) on the enlarged support. Its $p^n$-quotient inherits (7) by projection with an alternating presentation by derived base change. The obstruction remains invertible on the first-order quotient. The unit in (7) is an actual unit multiplier since equality of two principal ideals in a local ring gives associate generators (including the case when both vanish).

Set $D=R_0[[T]]$. On the rings $D/((1+T)^{p^n}-1)$ let $\theta_n,M_n,v_n$ denote the two-source quotient, alternating minimal matrix, and unit satisfying $\theta_n^2=v_n(\operatorname{Pf}M_n)^2$. Lift their finitely many entries to $D$, with the matrix lifted alternately. Their coefficients range in compact $R_0$. A common diagonal subsequence converges coefficientwise to $\theta,M,v$. Coefficientwise convergence here implies convergence in the maximal-ideal topology of $D$. The relations $(1+T)^{p^n}-1$ tend to zero in that topology: each fixed positive binomial coefficient tends to zero $p$-adically, and the terms of large degree are in arbitrarily large powers of the maximal ideal. The lift errors are arbitrary multiples of these relations and hence also tend to zero. The limit satisfies
$$
                           \theta^2=v(\operatorname{Pf}M)^2
$$
with $v$ a unit. Modulo the maximal ideal of $R_0$, $M$ has zero constant term and invertible linear coefficient. Invertibility passes to the limit since the residue field is finite and the set of invertible matrices there is closed. Hence $\operatorname{Pf}M$ has initial $T$-degree $d/2$ over this residue field, and the squared identity gives the same degree for $\theta$.

Apply Weierstrass preparation over the complete local ring $R_0$. The monic distinguished factors of $\theta$ and $\operatorname{Pf}M$ have degree $d/2$ and their squares agree by uniqueness of preparation. Two monic polynomials of the same degree with equal squares have equal coefficients here: descend from the leading term, with each next coefficient multiplied by the unit $2$. Thus $\theta$ and $\operatorname{Pf}M$ are associates in $D$.

At $T=0$ the extra prime's trace relation gives $\theta_n(0)=v_n'\Theta_S$ with $v_n'\in R_0^\times$, also on its order-$p^n$ quotient since the omitted subgroup has already been traced. Extracting a further subsequence of these units yields $\theta(0)=v'\Theta_S$ with $v'$ a unit. Fix one ordinary minimal matrix $M_0$ for the old complex. The matrices $M_n(0)$ give the same minimal complex by derived base change, so $M_n(0)=P_n M_0 Q_n$ with $P_n,Q_n$ invertible. This follows by lifting a derived isomorphism of the two minimal bounded free complexes and reducing modulo the maximal ideal. By compactness, pass to convergent subsequences of both invertible matrices in $\operatorname{GL}_d(R_0)$. We obtain an alternating $M(0)$ giving the actual old complex, and $\Theta_S$ is associate to $\operatorname{Pf}M(0)$. This proves (2) for $G_S$. On an arbitrary quotient project the relation, the unit and this matrix. The auxiliary places are residually acyclic, and the compact Selmer complex commutes with this derived projection as in the angular presentation. This proves (2) in the asserted generality.

For example one may further reduce (2) on a mixed infinitesimal subscheme or throughout the full nonprincipal augmentation ideal. If a cyclic direction at depth $n$ has invertible first obstruction, reduction modulo the maximal ideal of $O$ gives order exactly $d/2$ for the true point quotient whenever $p^n>d/2$. The matrix entries then start at degree one, its $d/2$-fold Pfaffian has nonzero leading coefficient, and multiplication by a unit preserves that degree. At cyclic order $p$ the one-prime short-conductor proof instead extracted the root in a DVR. The present result includes every missing-conductor branch and arbitrary finite $p$-group order. It places no upper bound of two on $d$, which is the additional assertion required to force the absence of original residual classes.
