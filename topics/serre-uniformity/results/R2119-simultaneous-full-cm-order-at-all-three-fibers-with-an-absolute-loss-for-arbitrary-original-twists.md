# Simultaneous full CM order at all three fibers with an absolute loss for arbitrary original twists

Let $E/\mathbf Q$ be non-CM with sufficiently large exceptional prime $p$, actual rotation field $K$, and
$$
       J=A/B,\quad T=A-1728 B,\quad (A,B)=1,\quad B>0,\quad H=h(J).
$$
Use the original mark $R=(c_4,c_6)$ on $C:y^2=x^3-1728\Delta$ and the rational sixth-power scaling to a sixth-power-free integer coefficient $D$ in $C_D:y^2=x^3+D$. Suppose
$$
                  R=[p^t]G,\qquad G\in C_D(\mathbf Q),\quad t\ge1
$$
in the scaled coordinates. As in [the prime-to-six index estimate](R2119-the-prime-to-six-divisibility-of-the-original-mark-and-the-denominator-of-j.md), divisibility in the free group suffices. Set $M=\mathbf Q(\omega)$ with $\omega$ a primitive cube root of unity, $\mathcal O=\mathbf Z[\omega]$. Put $f=1$ if $p$ splits in $M$, $f=2$ if it is inert.

**Theorem.** Outside a set of rational primes of total weight
$$
                \sum_{\rm excluded} v_q(|AT|B)\log q
                                  \ll H/p^f+\log p ,                  \tag{1}
$$
all prime factors of $|AT|B$ satisfy the following conditions simultaneously. The constant is absolute, independent even of $t$ and $D$.

* We have $q\nmid6pD$. The three valuations on $A,T,B$ are respectively multiples of $3,2,6$. The point $[6]G$ in geometric reduction has exact $\mathcal O$-annihilator $(p^t)$. In particular its two values $[6]G,[6\omega]G$ form a basis of $C_D[p^t]$ there over $\mathbf Z/p^t$. The exact integer order of $G$ is $3p^t,2p^t,p^t$ at $A,T,B$ respectively.
* One has $q\equiv\chi_M(q)\bmod p^t$. If $q$ is split in $M$, the entire $C_D[p^t]$ is defined over $\mathbf F_q$ and $q\ge(p^t-1)^2$. If $q$ is inert, Frobenius acts by conjugation in the basis over $\mathcal O/(p^t)$ given by $[6]G$.
* At both $A$ and $B$ one has $\chi_K(q)=\chi_M(q)$. At $A$ with $q$ split in $M$, the projective Frobenius of the original curve at $p$ has order dividing three. If also $p$ splits in $M$ it is scalar projectively, i.e. its projective class is the identity.

In particular **at least two** of the three integers $|A|,|T|,B$ individually have weight $H-O(H/p^f+\log p)$ on the retained primes. No elliptic logarithm estimate for the moving division point, or size assumption on the denominator or on $H$, is used. Compare [the primitive good-reduction contacts](R2119-primitive-good-reduction-contacts-of-every-large-divisor-of-the-original-mark.md) and [the separate split annihilators at poles](R2119-global-division-of-the-original-mordell-point-at-a-split-prime-forces-distinct-poles.md). Here the assertion concerns the full mass at all three fibers with the same division point and the full scalar modulus, including when $p$ splits in the CM field.

## 1. One small point detects all losses

Scale by a sixth root of $D$ to $C_1:y^2=x^3+1$, writing $P,Z$ for $G,R$. Thus
$$
            -1728x(Z)^3=J,\qquad -1728y(Z)^2=J-1728,\qquad
                [p]Y=[6]Z,\quad Y=[6p^{t-1}]P .
$$
All comparisons are now on this single good-away-from-six curve. In particular
$$
          \widehat h(Y)=36\widehat h(Z)/p^2,\qquad
                       6\widehat h(Z)=H+O(1).
$$
Use a fixed finite Galois extension over which $C_1$ has good reduction everywhere, with $M$ included, further enlarged by a sixth root of $D$. Its degree is absolutely bounded. Such fixed models and the following good-model depth estimate are given in [the split denominator calculation](R2119-split-denominator-mass-and-all-exceptional-primes-when-the-original-mark-has-a-split-divisor.md). With $v_w(q)=1$ write $\delta_w$ for the positive formal depth at the identity, zero outside that residue disc. For every nonidentity point $V$ in this field,
$$
                  \sum_q\sum_{w\mid q}\lambda_w\delta_w(V)\log q
                            \le\widehat h(V)+O(1),
$$
where $\lambda_w$ are normalized local degree weights. Each is bounded below by an absolute positive constant.

For $q\nmid6$ dividing $ATB$, the depth of $[6]Z$ is exactly
$$
         v_q(A)/3,\qquad v_q(T)/2,\qquad v_q(B)/6
$$
in the respective cases. Indeed these are the depths from the order-three points with $x=0$, the order-two points with $y=0$, and the identity. Multiplication by six preserves depth on those translated discs. At $q=2,3$ the bound $v_q(|AT|B)\le 6\delta_w([6]Z)+O(1)$ suffices. To see it, if $v_q(J)$ or $v_q(J-1728)$ is large positive, then $x(Z)$ or $y(Z)$ respectively has large positive valuation. The equation then puts $Z$ within that coordinate valuation up to a fixed loss of one of the indicated fixed torsion points, by factoring the other coordinate equation at its simple roots in characteristic zero. The fixed change to a good model and multiplication by six lose at most fixed constants in these local coordinates. For a pole use $-x/y$ at infinity. Finally the overlap between $A$ and $T$ costs at most $v_q(1728)$ in the smaller valuation.

For every contact at $q\ge5$, the reduction of $Y$ is killed by $p$. Exclude it if it does not generate a free $\mathcal O/(p)$ inside geometric torsion. At $q=p$ this exclusion is automatic, since the geometric $p$-torsion in characteristic $p$ has order at most $p$. At $2,3$ include both primes among the exclusions; whenever $[6]Z$ is formal the reduction of $Y$ is zero there for large $p$ by bounded residue degree.

In every excluded case with positive depth, $[\alpha]Y$ is formal for one of at most two fixed choices of $\alpha$. Use $\alpha=1$ for an inert $p$ (the residue field $\mathcal O/(p)$ has no nonzero proper module quotient, so the reduction is zero) and the two conjugate prime generators of norm $p$ in the split case. Indeed a proper quotient of $\mathcal O/(p)$ is killed by one of these elements. The remaining multiplication by $p/\alpha$ preserves formal depth away from $p$ because it is an isogeny of degree a power of $p$. At $p$ the depth increases by at most one, since the ramification index is absolutely bounded and the formal logarithm is isometric for $p$ sufficiently large. The tangent multiplier divides $p$ in the local integers. Thus the sum in (1) costs at most an absolute multiple of
$$
         1+\log p+\sum_{\alpha}\widehat h([\alpha]Y)
                          \ll 1+\log p+ H/p^f .
$$
The implied constants are absolute by the single-model height comparison and the formula for $\widehat h(Y)$. This proves (1).

## 2. Exact Frobenius at the retained primes

If $q\mid D$ with $q\ge5$, inertia on the scaling by $\sqrt[6]D$ contains a nontrivial sixth-root automorphism of the good reduction. It fixes the reductions of the scaled rational points up to the scaling action, so in particular $\bar Y$ is fixed by that automorphism. Its difference from the identity is an isogeny of degree at most four, impossible on a point of order $p$. Thus the retained primes are good for $C_D$ itself. The asserted valuation multiples now follow directly from the two coordinate identities on $C_D$ with denominators $D$.

Reduction identifies the analytic CM module of $p^t$-torsion with its geometric special fiber since $q\ne p$. It is free of rank one over $\mathcal O/(p^t)$, by the complex CM lattice or the principal ideal property. The point $[6]G$ in that module generates, since its multiple by $p^{t-1}$ generates the full $p$-torsion by construction. This proves the basis and annihilator assertions. The order of $G$ follows since $[p^t]G$ has order $3,2,1$ at the three kinds of contacts. Frobenius fixes the rational generator $[6]G$ and acts on $\mathcal O$ by identity or conjugation according to $\chi_M(q)$. Taking determinants gives the congruence modulo $p^t$. In the split case $p^{2t}\mid\#C_D(\mathbf F_q)$, so the size bound follows by Hasse.

At a pole the actual Tate sign gives $q\equiv\chi_K(q)\bmod p$, hence the two signs agree. At a zero of $J$ the original curve may be quadratically twisted to good reduction with special invariant zero. Indeed write the scaled coordinates of $R$ as $c'_4,c'_6$. Scaling the Mordell model by a rational factor $s$ replaces the invariants by $c_4/s^2,c_6/s^3$, the invariants of a quadratic twist. The resulting discriminant is $-D/1728$, a unit, and $c'_4,c'_6$ are integral by the coordinate identities. At an inert $q$ in $M$ this special curve has trace zero by bijectivity of cubing. Since $q\equiv-1\bmod p$ its Frobenius has two distinct rational eigenvalues modulo $p$, so is outside the nonsplit Cartan.

At split $q$ the two special curves of invariant zero are sixth-power twists. On $p$-torsion the Frobenius on $C_D$ is the identity, hence the original Frobenius up to the quadratic twist acts by a sixth-root automorphism in compatible coordinates. Its projective order divides three, so it is in the Cartan. If $p$ splits in $M$, a nontrivial projective class of this kind has two distinct rational eigenvalues, impossible inside that Cartan. This proves the claimed signs and the further scalar assertion.

Finally at least two of $|A|,|T|,B$ have logarithms $H+O(1)$ by the triangle inequality in $A=T+1728B$. The height bound on the fixed curve and a positive lower bound for degree-at-most-six nontorsion heights give $H\gg p^{2t}$, so (1) is a vanishing relative error. The theorem does not force divisibility of the original mark and it does not bound the number of primes satisfying these simultaneous congruences.
