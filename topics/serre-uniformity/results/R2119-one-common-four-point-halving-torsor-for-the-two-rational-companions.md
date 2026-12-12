# The two rational companions have exactly the same four halves

Use [the two rational companions](R2119-two-independent-mordell-points-and-a-rational-third-from-the-three-odd-marks.md), [the fixed minus descent](R2119-one-fixed-cubic-extension-in-all-the-rational-minus-companions.md) and [their common cubic surface](R2119-one-cubic-surface-of-small-height-for-both-actual-mordell-twist-parameters.md). We write $B=B_{-1728\Delta}$, $B'=B_{-1728k^3\Delta}$ and view the Galois modules of order-two points as identified by the quadratic twist.

**Theorem (proved).** Let $\iota:B'\longrightarrow B$ be the twisting isomorphism over $K$, with $\iota(P')=P-\bar P$ and $B[2]=\iota(B'[2])$ canonically as rational Galois modules. The full multiplication-by-two Kummer classes of $P'$ and $Q_0$ agree under this identification. In particular their four halves form isomorphic Galois sets equivariantly for translations by the common two-torsion. This applies to every profile of the companion theorem, including coincident sign fields and rational two-torsion.

Indeed for $2U=Q_0$ attach $V=U+Q_0-\bar P$. Then $2V=P-\bar P$ by $P+\bar P=3Q_0$. An element fixing $K$ commutes with the map. For $\sigma$ outside $G_K$ the twisted action is
$$-\sigma V=-\sigma U-Q_0+P=\sigma U+Q_0-\bar P,$$
since $2\sigma U=Q_0$. It follows that $U\mapsto\iota^{-1}V$ is the asserted equivariant bijection; differences of all halves identify via $\iota$. With $P+\bar P=(2m+1)Q_0$ the same assertion holds using $V=U+mQ_0-\bar P$ on any elliptic curve and quadratic extension.

There is also a single explicit binary quartic for these common halves. Put
$$t=(A+C)/h,\qquad c=(t^2-d)/4,\quad b=(t^3+3dt)/4,\quad L=3t^2+d,$$
where $h=(A-C)/\sqrt d$ and $d=k\delta_0$. Orient $\lambda=h^3L$ as necessary; its sign does not affect the models. The good-profile hypotheses $\Delta\ne0$, $AC=S+3\ne0$ imply $cL\ne0$. Write
$$W(g)=c^2g^4-4bg^3+18cg^2-27.$$
The common halves are isomorphic as rational Galois sets to the roots of $W(g)$. In particular the following three conditions are equivalent: $Q_0\in2B(\mathbf Q)$, $P'\in2B'(\mathbf Q)$, and $W$ has a rational root.

To check this, consider the smooth projective model $C_t$ of $kz^2=W(g)$. Its point $(g,z)=(h,(s-\bar s)/\sqrt k)$ is rational. Indeed $A,C=g(t\pm\sqrt d)/2$ at $g=h$, and the identities in the companion theorem give $S=cg^2-3$, $V=bg^3-6cg^2+9$, $S^2-4V=W(g)$. The binary quartic invariants are $I=0$ and $J=11664(b^2-4c^3)=729dL^2\ne0$, by substitution, so the four branch points are distinct and finite.

Over the function field of $C_t$, set $s=(S+\sqrt k z)/2$, $\bar s=(S-\sqrt k z)/2$, use the same $X$, $Y$ and $P=(X,Y)$ as in the companion theorem, and $\Delta=d g^6L^2$. The normalized quadratic twist of the difference defines a rational morphism to $B_t': y^2=x^3-1728k^3 d L^2$ via
$$f(g,z)=\left(k\,x(P-\bar P)/g^2,\ k\sqrt k\,y(P-\bar P)/g^3\right).$$
The formulas are rational over $\mathbf Q$ by their conjugation signs. Rational maps between smooth projective curves extend at every point. On the original rational point $(h,z)$, the image is $P'$ after the rational scaling by $(h^{-2},h^{-3})$. Direct expansion gives
$$Y+\bar Y=16cg^3W'(g),\qquad X-\bar X=16cg^2\sqrt k z,\qquad (X+\bar X)/g^2=16(c^2g^2-2bg+3c).$$
Consequently the first coordinate equals
$$k\left(W'(g)^2/W(g)-16(c^2g^2-2bg+3c)\right).$$
The two highest powers cancel in the numerator over the common denominator $W$. It has exactly the four simple poles in the variable $g$ at the roots of $W$, since $W'$ is nonzero at each. On $C_t$ these are four double poles. The morphism $f$ therefore has degree four with zero fibre exactly the four branch points. Relative to any geometric branch as origin the hyperelliptic involution is negation, so these four points are the translates of $J(C_t)[2]$. The induced rational homomorphism $J(C_t)\to B'_t$ factors as twice a rational isomorphism by its kernel and degree. Using the actual rational point as a basepoint identifies the zero fibre of $f$ with the halving torsor of its image, up to sign. This proves the quartic characterization with full Galois equivariance.

The associated degree-four map on the rational parameter line has a second expression. At a root $g$ put $A=g(t+\sqrt d)/2$, $C=g(t-\sqrt d)/2$. The discriminant of $Z^3-A Z^2+C Z-1$ equals $W(g)$. It has a unique double root $v$, since $A^3-C^3\ne0$ excludes triple roots. Its roots are $v,v,v^{-2}$, giving
$$A/C=(2v^3+1)/(v(v^3+2)).$$
If $g$ is rational we have $v\bar v=1$ in the quadratic algebra defined by $d$, since conjugation interchanges $A,C$ and reciprocal roots. Conversely such $v$ with the required ratio and $A C\ne0$ yields rational $g=(A-C)/\sqrt d$ using the displayed root sums. This includes square $d$ via $\mathbf Q\times\mathbf Q$. In the rational coordinate $w=\sqrt d(v-1)/(v+1)$, direct substitution gives
$$t=(w^4-6dw^2-3d^2)/(8w^3),\qquad L=(3w^2+d)\big((w^2+3d)/(4w^2)\big)^3.$$
Here $v=\pm1$ cannot occur on these profiles because $A=C$. Since $L\ne0$ and $w\ne0$ both factors on the right are nonzero. These are exactly the duplication formulas for the coordinates of the plus third: if $L=\xi u^3$ then $Q_0=(12\xi u,-72\xi t)$ on $B_\xi:y^2=x^3-1728d\xi^2$ after rational rescaling. The coordinate $w$ similarly gives a half on $B_\xi$ using the second identity. There is no claim that the actual $t$ always lies outside this degree-four image.
