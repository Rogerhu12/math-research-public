# R1889 — The common squarefree modulus on a fixed genus and the rational Frobenius projection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-common-squarefree-modulus-on-a-fixed-genus-and-the-rational-frobenius-projection.md)。以下保留全部证明正文。

# The common squarefree modulus on a fixed genus and the rational Frobenius projection

Use the curve, cusp-cleared modular map $Y$, and squarefree $n$ from [the simultaneous prime tuples](../notes/2026-12-11-bounded-orders-on-simultaneous-prime-tuples-and-exact-differences-in-ring-class-fields.md). Choose two distinct primes from a tuple, writing
$$
            w=d_w n-1,\quad q=d_q n-1,\qquad
            w,q\equiv-1\bmod120,\qquad w,q\equiv1\bmod7.        \tag{1}
$$
Such tuples of any fixed length exist with the same roughness and dyadic lower bound, without prescribing the fields in that result. In the sieve proof put $n=7t+1$ and take slopes $d_i$ all $2\bmod7$, divisible by $120$ and by all primes up to $k$ except $7$. For admissibility take $t=0$ at small primes, including $7$. The forms are primitive also at $7$. The same square exclusion applies. The slopes can again be arbitrarily close in ratio by using a fixed large offset.

Write $R=\mathbf Z/n$, choose the additive isomorphism
$$
                       E(\mathbf F_w)[n]\ \simeq\ R
$$
once, and use $R[\mathrm i]=R[T]/(T^2+1)$ for old character values when necessary. Indeed $\#E(\mathbf F_w)=w+1$ and the group is cyclic. Its smaller invariant factor divides both $w-1$ and $w+1$, and $x^3=-225$ has only one root over $\mathbf F_w$. For a marked supersingular point $y$ at $w$ define
$$
          f(y)=[d_w]\big(Y(y)+\operatorname{Fr}_w Y(y)\big)
                 \in E(\mathbf F_w)[n] .                         \tag{2}
$$
All these marked geometric points are defined over $\mathbf F_{w^2}$, by scalar square Frobenius in the supersingular model. We give a complete coefficient with values in this one rational cyclic group, allowing the scalar extension above. It involves only a single integral quaternary form in its final version. In particular the horizontal deformation data at the prime of the supersingular graph are no longer inputs.

## A coefficient before grouping the lattices

Let $a$ be any positive integer nonsquare modulo both primes. At a marked supersingular $x$ write $L_0=(\mathbf Z+2\operatorname{End}(x))^0$, using the endomorphisms preserving the subgroup. For $A\in L_0$ put $Q_0(A)=\operatorname{Nrd}(A)$ and let $b(A)$ be the scalar on the Hodge line. Fix $\kappa^2=a$ over $\mathbf F_{w^2}$. Put
$$
 M_x=\{(A,s)\in L_0\oplus\mathbf Z:\ b(A)=\kappa s\bmod w\},
 \qquad Q(A,s)=(Q_0(A)+as^2)/w.
$$
Write $\nu(A)$ for the marking scalar modulo $60$ and $\eta$ for the odd product character matching the Atkin–Lehner signs as in [the circle calculation](../notes/2026-12-11-circle-sums-separate-the-true-logarithms-after-summing-every-prime-vector-of-a-fixed-lattice.md). Choose a surjection $\ell:\mathbf F_{q^2}^\times/\mathbf F_q^\times\to R$ and a root $\sqrt a$ there in the field extension.

At $Q(A,s)=qj$ and $q\nmid s$, use $P=\ker(A+s\sqrt a I)$ in rational torsion coordinates at $q$. Let $W(P,U)$ equal $\ell(P-U)$ for finite rational $U$ and zero for infinity. This means the logarithm of a determinant of vectors on the two lines. Put all weights zero when $q\mid s$. Write $y_U$ for the marked quotient by $U$. Define
$$
 H_j=\sum_x\ \sum_{\substack{(A,s)\in M_x\\ Q(A,s)=qj}}
       \eta(\nu(A))\,s\sum_U W(P,U)[d_w]Y(y_U) .                  \tag{3}
$$
For now the target uses $E(\mathbf F_{w^2})[n]$. Changes of coordinates or logarithm origins have no effect since $\sum_U Y(y_U)=0$ by $a_q(E)=0$. All terms of (3) with any fixed $s,Q_0(A)$ and marking scalar can be tested together. For each prime $p\mid n$ with $\Sha(E/\mathbf Q)[p]\ne0$ **each such subtotal has zero projection at $p$**. The factor $s$ can even be omitted for this assertion.

Here is the proof, including the orders divisible by the reduction prime in the original discriminant. Write $B=Q_0(A)>0$, ignoring zero marking weights. The discriminant $-B$ is split and a unit at $2,3,5$, and is nonsquare at $q$. If $w^2\mid B$ then $A\in w L_0$ by the local division valuation. Divide by the maximal power $w^h$ doing this, with $A=w^h A_0$. This is a bijection for the fixed norm with the corresponding norm $B_0=B/w^{2h}$, and the marking scalar and assigned root at $q$ are divided by $w^h$ at their respective primes. The kernel line is unchanged. If $h>0$, $w\mid s$ and there is no remaining type condition on $A_0$.

Now use the full CM lifting bijection of [the companion calculation](../notes/2026-12-11-the-companion-inert-lattice-and-the-integral-of-the-whole-weighted-theta-series.md) and [the ramified calculation](../notes/2026-12-11-an-intrinsic-inert-logarithm-and-the-whole-harmonic-theta-series-for-the-original-primary.md) at $w$. For $w\nmid B_0$ one gets a complete old order orbit for the specified type if $h=0$, and both complete types if $h>0$. For $w\parallel B_0$ use the ramified bijection. In each case separate by the optimal order containing the prescribed element. Its conductor is prime to $wqN$. The lines give the relative orbit at $q$ with the stated logarithm up to an additive constant on each old class and a common unit on that orbit after projection at $p$. Indeed the action of a unit in the quadratic algebra on the determinant against the kernel vector is by its eigenvalue on the quotient. The selected root is fixed throughout. This is exactly the relative sum of the simultaneous test.

For ramified $w$ the same reduction proof as for inert $w$ applies: the prime of the quadratic field over $w$ has square generated by the rational $w$, so its ring class Frobenius has order at most two. The residue field still embeds in $\mathbf F_{w^2}$. Global $p$-divisibility of the full sum therefore kills its projected reduction after $[d_w]$, because $p\parallel w+1$. This proves the subtotal assertion in all cases. Conversely a nonzero projection at $p$ proves that the entire usual $p$-primary is zero.

## The two orientations and the rational coefficient

Pass now to $N=24300$, $D=4N$, $a=7D$. Use the fixed genus, normalized old functionals $\nu_M$, shells
$$
 R_M(w)=\{e:Q_M(e)=aw,\ B_M(e,M)\subset2a\mathbf Z\}
$$
and circles $C_e$ of [the single receiving vector](../notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md), with $B_M$ the polar form. Here the prime indexing the genus construction is $w$. That construction is independent of any congruence between $q$ and $w$, as are the lattice and orientation identifications of [the prime shell calculation](../notes/2026-12-11-all-supersingular-markings-and-their-hecke-graph-as-prime-shells-of-one-fixed-quaternary-genus.md). The needed congruences in (1) imply $(a/w)=(a/q)=-1$.

For an isotropic direction $P$ modulo $q$ define an $R$-linear functional, extended by zero at the zero residue,
$$
 \mathcal A_M(P)(z)
  =16\sum_{\{\pm e\}\subset R_M(w)}
       s_e(z)\sum_{U\in C_e} W_e(P,U)\, f(y_{e,U}),\qquad
 s_e(z)=B_M(e,z)/(2a).                                            \tag{4}
$$
Here $W_e$ uses the chart given by $A=P_e z$ and $s=s_e(z)$ for a lift of the direction; the simultaneous scaling invariance makes it a function of $P$. It is zero on $C_e$. The quotient $y_{e,U}$ uses one ternary orientation and endpoints normalized by $\nu_M$. The evaluation reduces the **integer** $s_e$ modulo $n$. The rational projection $P_e z=z-s_e(z)e/w$ is used at $q$, where it is integral. We have
$$
 H_j=\sum_{[M]}\frac1{|\mathrm O(M)|}
       \sum_{Q_M(z)=qj}\eta(\nu_M(z))\mathcal A_M([z])(z).         \tag{5}
$$
Denominators are units by roughness.

Indeed at fixed $e$ the eight endpoint choices have the same weighted contribution by the local signs, since the cusp differences have been cleared. Opposite ternary orientation replaces $A$ by its negative transported through Frobenius, fixes $s$, negates the marking character and negates $W$ up to a constant. The target becomes the Frobenius conjugate. This gives exactly the **plus** in (2). The change to $-e$ doubles the result: at the corresponding opposite input $-z$ both $\eta$ and $s$ change sign, while the kernel stays fixed. Equivalently at the same input the root and $s$ both change sign with Frobenius transport of the residue orientation. These checks give the factor $16$ and show directly that (5) belongs to the rational group. The same local decoration rule applies to arbitrary $a$ on grouping actual isometric marked lattices with their distinguished vector, using the true local vector orbit and the transported marking scalar.

## One integral form

For $M_*=\langle1\rangle\perp D(X^2+Y^2+YZ+2Z^2)$, $b=(1,0,0,0)$, take all affine directions $P_v=[(1,v)]$ with $D L(v)=-1$, where $L$ is the displayed ternary form. Let $M_v$ be its neighbor and $P_v^*$ the reverse line. Then
$$
              H_q=\frac{q\eta(q)}8\sum_v\mathcal A_{M_v}(P_v^*)(b). \tag{6}
$$
To verify this use [the full neighbor reversal](../notes/2026-12-11-one-fixed-lattice-map-for-the-full-neighbor-trace-and-its-exact-overlap-at-every-index.md) at $u=1$. The argument with $z=qb$ and the reverse direction is integral at every prime of $n$. For a vector belonging to both lattices, the perpendicular circle has zero total for a disjoint circle or tangency by the logarithm product identity, valid modulo $n$ since $n$ is odd and divides $q+1$. For two intersections it gives the difference of the two horizontal quotients times a scalar fixed by the norm, $s$, and ordered eigenvalues. Those quotients permute each full orbit separately, also after dividing out $w^h$ as above. The two contributions thus cancel. The single-class and stabilizer calculation for norm one gives (6).

In particular, exactly as in [the signed shell bijection](../notes/2026-12-11-one-integral-quaternary-shell-at-p-times-q-squared-and-the-exact-number-at-every-direction.md), (6) is
$$
 H_q=\eta(q)
 \sum_{\substack{a s^2+7x^2+7y^2+c^2=wq^2\\ y\equiv c\bmod2,\ q\nmid s}}
        s \sum_{U\in C_e} W_e(P_v^*,U) f(y_{e,U}),\qquad
           e=(as,7x,7y-c,2c)/q.                                   \tag{7}
$$
Use the indicated $e$ itself for each signed tuple, and $P_v=[qe\bmod q]$. Indeed $s_e(b)=s/q$, so the exterior $q$ cancels. There is no condition $q\gg w^3$ here, which was used only for a separate directional count.

The additive order of (7) divides the product of those $p\mid n$ with $\Sha[p]=0$. Thus unboundedly many $n$ giving a nonzero (7) suffice. The reduction to a rational cyclic group, including the change of the linear functional to $s_e$, does not by itself prove this last nonvanishing.
