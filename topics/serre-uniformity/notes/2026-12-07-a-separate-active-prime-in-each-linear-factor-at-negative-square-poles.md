# Each of the two linear factors of a negative-square contact has its own active prime

Let \(u,v\) be distinct coprime positive integers with \((uv,6)=1\), and put
\[
 U=u+v,\quad V=u-v,\quad S=UV,\quad D=u^2+v^2,\quad
 J=-432S^2/(uv)^2,\quad M=\mathbf Q(\sqrt{-3}).
\]
Suppose a rational non-CM curve of this invariant has a nonsplit Cartan normalizer exception at \(p>37\), at depth \(h\ge1\). Use the actual model \(C:y^2=x^3-3S^2x+2DS^2\). Its Cartan field is \(M\), \(p\equiv2\bmod3\), and the poles give \(u=x^{p^h},v=y^{p^h}\) with positive coprime integers \(x,y\). The rational three-kernel comparison gives a positive cubefree \(b\) and a genuine isomorphism \(C[p^h]\simeq A[p^h]\) for \(A:y^2=x^3+b^2\). [Original models and rational three-kernel](2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md).

**Theorem.** Each of the two integers \(U,V\) has a prime \(q\ge5\) with \(3\nmid v_q(U)\), respectively \(3\nmid v_q(V)\). The primes are distinct. In particular if either linear factor is a signed cube outside two and three, all primes \(p>37\) are surjective on the original rational curve. The same conclusion holds if \(S\) has at most one such prime. These conclusions allow any number of poles and arbitrary exponents at two and three.

The earlier alternatives for the two contacts of the square-\(c_4\) parameter concern \(S=u^2-v^2\) and \(D=u^2+v^2\). The assertion here locates separate primes inside the factorization of \(S\). In the single-prime subcase \(v_2S\equiv1\bmod3,\ 3\mid v_3S\), the equation with cubic coefficient 1 or 2 was already excluded by BVY Theorem 8.1, as observed in the [cubic descent note](2026-12-07-the-size-and-three-descent-of-the-original-cubic-twist-at-negative-square-poles.md). For the unrestricted exponents the coefficient can be a cubefree divisor of 36. [R2106](../results/R2106-either-cubic-contact-and-all-integral-j-on-the-square-c4-locus.md).

## The two actual power equations

The primes \(5,11,17\) are inert in \(M\) and cannot divide \(uv\) by the original pole congruences. In each \(\mathbf F_q\) set \(r=u/v\), \(s=r^2-1\) and \(d=r^2+1\). If \(s\ne0\), the original equation has good reduction and scales by \(x_{\rm orig}=v^2 X,\ y_{\rm orig}=v^3Y\) to
\[
                       Y^2=X^3-3s^2X+2d s^2 .
\]
An outside-Cartan Frobenius has trace zero modulo \(p\), hence integer trace zero by Hasse. If \(s=0\), keep the parameter without making a good-reduction assertion. Testing these conditions yields, in the order \(q=5,11,17\), exactly \(\{1,4\},\{1,10\},\{1,16\}\). Thus \(u/v=\pm1\) at all three actual places. The following fixed computation also checks the reference auxiliary trace.

~~~python
for q in (5, 11, 17):
    squares = {i*i % q for i in range(1, q)}
    def symbol(a):
        a %= q
        return 0 if a == 0 else (1 if a in squares else -1)
    good = []
    for r in range(1, q):
        s, d = r*r-1, r*r+1
        trace = -sum(symbol(X**3-3*s*s*X+2*d*s*s) for X in range(q))
        if s % q == 0 or trace == 0:
            good.append(r)
    ref = -sum(symbol((3*X+(q+1)//2)**2+4*X**3) for X in range(q))
    assert good == [1, q-1] and ref == 0
~~~

If the universal assertion fails, write \(F=u+\epsilon v=C_0z^3\) for \(\epsilon=\pm1\), signed integer \(z\) and positive cubefree \(C_0\mid36\). This gives the primitive BVY equation \(a^p+b_0^p=C_0z^3\), with \(a=x^{p^{h-1}},\ b_0=\epsilon y^{p^{h-1}}\). Its three terms are pairwise coprime, \(p\nmid C_0\), and \(|ab_0|>1\) because \(u\ne v\). Simultaneous negation and term exchange give the prescribed normalization at 3. BVY Corollary 3.3 and Lemma 3.4 give the same \(\Gamma_0(N)\) new spaces of weight two with trivial character and \(N\mid4\cdot3^5=972\) as in R2106. This uses the actual Frey curve
\[
                 Y^2+3C_0zXY+C_0^2 b_0^pY=X^3 .
\]
At each of the three test primes its reduction is good since \(q\nmid6uvC_0\). If \(q\mid F\), then \(q\mid z\); the reduced equation is \(Y^2+kY=X^3\) with \(k\ne0\) and has trace zero, since cubing permutes \(\mathbf F_q\). If \(q\nmid F\), the two original summands are equal and nonzero in the residue field. After scaling by the unit \(C_0z\) the third coefficient is \(b_0^p/(C_0 z^3)=1/2\), giving \(Y^2+3XY+Y/2=X^3\). The fixed computation above gives zero at each \(q\). These two computations allow the term exchange and simultaneous sign normalization of BVY without a change in the list of traces. [BVY, §§2–4](https://doi.org/10.1112/S0010437X04000983).

Consequently the three Hecke eigenvalues at 5, 11 and 17 of the true residual newform must all vanish at the same prime above \(p\). This is exactly the \(d=-3\) row of the first [executed 972 certificate](2026-12-07-the-level-972-certificate-for-square-c4-and-a-numerator-cube-away-from-six.md). Its 35 orbits include all nonrational forms. All its nonzero eigenvalue-norm gcds have prime factors at most five. In that row the nine zero orbits are identified through their exact Sturm bounds with elliptic curves of invariant zero and CM by \(M\). For a primitive solution with \(|ab_0|>1\), BVY Proposition 4.3 excludes every one of these residual CM transfers: 2 is inert in \(M\) and \(p>37\). This proves the theorem. Since \((U,V)\mid2\), their active prime sets are disjoint.

## Consequences for a matched two-division field

Put \(R=\prod_{q\ge5,\,3\nmid v_q S}q\). If the two genuine two-division fields of \(A,C\) agree, the [matched-field comparison](2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md) supplies one fixed \(W\in\{U,V\}\) such that \([b/S]=[W]\). Here brackets denote a rational cube class. Every active prime of \(W\) is reversed, in the sense \(v_q b=-v_q S\bmod3\), whereas every active prime of the other factor is forward. The theorem proves that both directions actually occur on this branch. A reversed prime is distinct from \(p\), is a quadratic residue modulo \(p\), and if split in \(M\) satisfies \(q\ge3p^{2h}/4\). All conditions refer to that one prime. In particular if there is no active prime having these properties, the fields differ and the [effective fourth-power bound](2026-12-07-a-fourth-power-positive-contact-bound-from-the-two-actual-two-division-fields.md) gives \(p^{2h}\ll_\epsilon(10+R)^{1/2+\epsilon}\).

If \(p\) and \(\ell\) are the only two active primes, they necessarily divide different factors. On the matching branch \(\ell\) is the reversed prime. On the other branch the effective bound reads \(p^{2h}\ll_\epsilon(10+p\ell)^{1/2+\epsilon}\). For example, if \(\ell\) splits in \(M\), these two alternatives give \(\ell\ge3p^{2h}/4\) for all sufficiently large \(p\), uniformly in \(h\): if \(\ell<3p^{2h}/4\), the estimate in the nonmatching case contradicts \(p^{2h}\ll p^{(2h+1)(1/2+\epsilon)}\) on taking \(\epsilon<1/6\). If \((\ell/p)=-1\), the matching case is impossible and the fourth-power bound applies. These statements leave the two-prime case possible when its actual bounds are met.

## The positive dyadic orientation for every valuation when 2 is a quadratic nonresidue

Write \(w=v_2S\); the original local table gives \(w\ge5\). In the original full-depth comparison the symplectic type of any global isomorphism is positive, by the degree-one triadic Frobenius in the [symplectic-type proof, §1](2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md). If \(p\equiv5\) or \(11\bmod24\), then at every such \(w\)
\[
                             v_2 b\equiv w+1\bmod3.                    \tag{1}
\]
Indeed \(D/2=v^2+S/2\equiv v^2\bmod16\); take \(b'=2S\sqrt{D/2}\in\mathbf Q_2\). Apply \(x_{\rm orig}=\lambda^2X,\ y_{\rm orig}=\lambda^3(Y+1/2)\), \(\lambda^3=2b'\), to both \(C\) and \(A_{b'^2}\). The second gives \(Y^2+Y=X^3\). The sole extra coefficient in the first is \(-3S^2/\lambda^4\), of valuation \((2w-8)/3>0\). The models have the same smooth special fibre, origin, and descent action. Their prime-to-two torsion identification preserves the Weil pairing.

Use \(A_{4^2}:y^2=x^3+16\) as good dyadic reference. It scales to \(Y^2+Y=X^3\) over \(\mathbf Q_2\), with three points over \(\mathbf F_2\). The cubic twists giving \(A_{b^2},A_{b'^2}\) are labelled by \([b/4]\) and \([b'/4]\). Rational dyadic units are cubes. If one character is trivial on inertia then both are; otherwise their common local representation identifies their inertia characters either directly or inversely. In the inverse case, using the symplectic identifications with the good reference over the algebraic closure, this isomorphism modulo \(p\) is \(a\sigma\) on the nonsplit CM line, where \(\sigma(z)=z^p\). On the reference an arithmetic Frobenius is \(c\sigma\) with \(N(c)=-2\bmod p\). The two cubic twists multiply \(c\) by elements of \(\mu_3\), so the intertwining equation gives \(a^{p-1}\in c^{p-1}\mu_3\). Since \(3\mid(p+1)/2\), this gives \((N(a)/p)=(-2/p)\). The determinant of \(\sigma\) is \(-1\); the symplectic type in this inverse case would be \((2/p)=-1\), contrary to the global type. Thus the local orientations agree, giving (1).

Let \(R^-=\prod_{q\ge5,\ v_q b=-v_q S\not\equiv0\ (3)}q^{v_q S}\). The fixed orientation at \(p\), and the triadic and split-prime comparisons in the fourth-power bound, now give \([b/S]=[2R^-]\) for both congruence classes of \(p\) **at every \(w\ge5\)**. Therefore \([R^-]_q=[v]_q\) at each split \(q\mid S\) with \(q<3p^{2h}/4\), including \(7,13,37\). At 3 one has \([2R^-]_3=[\sqrt{2D}]_3\), and \([R^-]_3=[v]_3\) if \(v_3S\ge2\). In particular when \(p,\ell\) are the only active primes and the fields match, the unique nonempty reversed product is \(\ell^{v_\ell S}\), so it must meet all of these cube-class constraints simultaneously. The other inert prime progressions retain the unrestricted two-orientation table when the dyadic character is nontrivial.
