# Cubic labels on both sides of a single order at an original split pole

Let \(C:y^2=x^3-3S^2x+2DS^2\) be the original negative-square-pole curve, with \(S=u^2-v^2,\ D=u^2+v^2\). The positive distinct endpoints are coprime and prime to \(6p\). Suppose the original \(p>37,\ p\equiv2\bmod3\), is exceptional. Use the rationally three-marked comparator \(A_b:y^2=x^3+b^2\) at this same prime; already its residual comparison with \(C\) suffices here. A prime \(q\ge5\) with \(3\nmid v_q S\) is forward or reversed according as \(v_q b\) is \(v_q S\) or \(-v_q S\bmod3\). The prime \(p\) is forward, and \(v_3 b\equiv v_3 S\bmod3\). At every \(q\ge5\) away from \(S\) the valuation of \(b\) is a multiple of three. Thus, for some \(d_2\in\{0,1,2\}\), in \(\mathbf Q^\times/\mathbf Q^{\times3}\)
\[
                 [b]=[2^{d_2} S R^-],\qquad
                 R^-=\prod_{q\ {\rm reversed}}q^{v_q S}.                  \tag{1}
\]
This uses one set of reversed primes at every place. The CM marking and the valuation data are proved in [R2112 §5](../results/R2112-two-rational-points-in-the-original-eisenstein-CM-Selmer-group.md) and [R2114](../results/R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md).

## A local identity using the actual mark

Let \(r\mid uv\) be a pole split in \(M=\mathbf Q(\omega)\), \(\omega^2+\omega+1=0\), and fix a prime \(\mathfrak r\mid r\) of \(M\). For rational \(z\) prime to \(r\) write \([z]_r\) for its cubic residue class in \(\mathbf F_r^\times/\mathbf F_r^{\times3}\), using additive notation. At this pole
\[
              [p]_r=E\big([2]_r+[b]_r\big),\qquad
                                E=(p^2-1)/3 \pmod3.                       \tag{2}
\]
In particular \(E=1,2,0\) for \(p\equiv2,5,8\bmod9\), respectively. When \(9\mid p+1\) the independent physical class \([b]_r\) can still be read from the Frobenius on \(A_1\).

Here are the sign and orientation in (2). Let \(\pi_1\) be arithmetic Frobenius on \(A_1:y^2=x^3+1\). Its norm is \(r\); its prime ideal is \(\mathfrak r\), since the reduction of Frobenius has zero differential in the action \([\omega]:(x,y)\mapsto(\omega x,y)\). Over \(M_{\mathfrak r}=\mathbf Q_r\) the twist \(A_1\to A_b\) sends \((x,y)\) to \((t^2x,by)\), \(t^3=b\), using a cubically equivalent \(r\)-unit representative of \(b\). Thus on the first CM line the Frobenius is \(\pi_1\chi_b^2\), where \(\chi_b=(b/\mathfrak r)_3\). At either endpoint the nodal multiplicative reduction has the quadratic splitting sign \(\varepsilon_r=(3/r)\), as seen on the reduced equation \(Y^2=(X-1)^2(X+2)\). The original Tate line is primitive, and the Cartan action preserving a rational residual line must be scalar, acting on the Tate quotient by \(\varepsilon_r\). Therefore
\[
                         \pi_1=\varepsilon_r\chi_b\bmod p .
\]
The nonzero two-torsion of \(A_1\) is all rational over \(M\), so \(\pi_1=1\bmod2\). If \(\pi=\mu\pi_1\equiv-1\bmod3\) is the primary generator, the full cubic symbol at the inert prime 2 gives \(\mu=\pm(2/\pi)_3\). Applying cubic reciprocity to \(\pi,p\) with the full residue field \(\mathbf F_{p^2}\) gives
\[
                  (p/\pi)_3=(\pi/p)_3=(2/\pi)_3^E\chi_b^E .
\]
The exponent \(E\) is even, so the tangent sign introduces no factor. This proves (2). For the cubic-symbol convention see [Friesen, Spearman and Williams, p.395 and §2(a)](https://people.math.carleton.ca/~williams/papers/pdf/141.pdf). This use of the fixed \(A_1\) is valid even when the two-division fields of the source and the comparator differ.

## A test at the first prime, with no common cubic power hypothesis

Take \(u=1,\ v=r^p\), where \(r\) is a rational prime satisfying
\[
 p\equiv2\bmod9,\quad r\equiv1\bmod 3p,\quad 3\mid v_p(r-1),\quad
 [2]_r=[3]_r=0,\quad [p]_r\ne0.                                    \tag{3}
\]
The four integers
\[
              1-r,\quad 1+r,\quad\Phi_p(1,r),\quad\Phi_p(1,-r)        \tag{4}
\]
have product \(S=1-r^{2p}\). At least one of the four must contain **two different active primes \(q_1,q_2\ge5,\ q_i\ne p\), both noncubes modulo \(r\), one forward and one reversed**. Every reversed prime must be a quadratic residue modulo \(p\). At a split reversed prime the fixed Frobenius \(\pi_1(q)\) additionally satisfies \((\pi_1(q)/\bar\pi_1(q))^3=1\bmod p\), by the actual exchange of the two cubic inertia labels. These give a test on the four factored integers, including arbitrarily large active support: if after these necessary local filters no factor has an eligible reversed noncube and a distinct active noncube, \(C[p]\) is surjective. The pole exponent \(v_r J=-2p\) then rules out every other exceptional prime \(>37\) by the original Tate condition. This statement does not require an upper bound for the radical of \(S\).

Indeed, away from \(2,p\), every prime divisor of (4) belongs to exactly one factor with precisely its exponent in \(S\). This follows from the distinct simple roots of the four cyclotomic factors in residual characteristic prime to \(2p\). In \(\mathbf F_r^\times/\mathbf F_r^{\times3}\) every entire factor has class zero: they take the values \(1,1,1,1\bmod r\). On removing the primes \(2,3,p\), the four classes become, in their displayed order,
\[
                  -v_p(r-1)[p]_r,\quad0,\quad-[p]_r,\quad0 .
\]
Here \(r\equiv1\bmod p\) and \(v_p(\Phi_p(1,r))=1\). At inactive primes all valuations already vanish modulo three. If within each factor its active noncubes have one common label, the reversed contribution of that factor is either the entire displayed class or zero. By (3) the product of all reversed contributions then has class zero or \(-[p]_r\). But \(S=1\bmod r\), and (1), (2), (3) require \([R^-]_r=[b]_r=+[p]_r\). These three classes are distinct. This proves the two-label assertion. Two-division matching forces each whole factor to have only one label, because each one is entirely on one of the two sides \(1\pm r^p\) away from \(2,p\). The conclusion thus also recovers the unequal-field fourth-power lower bound for \(R\) on (3), together with the extra same-factor constraint when \(R\) is large.

More generally take \(u=a^p,\ v=c^p\) and any set of original split poles. For a pole dividing \(a\) put \(c_r=c\), and for one dividing \(c\) put \(c_r=a\). Each whole factor \(\Phi_n(a,c)\), \(n=1,2,p,2p\), has class \(\varphi(n)[c_r]_r\), since its constant and leading coefficients are signs. Strip \(2,3,p\) and use their actual valuations in each factor. If no factor has a mixture of labels among its active primes, (1) requires the vector \(([b]_r)_r\) to be the vector of \(2^{d_2}S\) plus one common subset sum of the resulting four column vectors. Even if some factors have both labels, failure of this subset test forces a mixture already among the primes whose column is nonzero on the indicated poles. Each \([b]_r\) uses the true local scalar above, independently of two-division matching. Testing at one pole at a time with a new subset or a new sign for every row would lose this condition.

## Compatibility of the pole data

For example fix any prime \(p\equiv11\bmod36,\ p>37\). Infinitely many \(r\) meet (3) with the known local pole condition on the Gaussian mark, the Eisenstein Frobenius equal to a nontrivial cube root modulo \(p\), and 432 a \(p\)-th power modulo \(r\). Over \(F=M(i)\) the prime \(p\) has two places, both unramified quadratic over \(\mathbf Q_p\). Normalize their residue identifications so that the two relative local norm products to \(M,I=\mathbf Q(i)\) are \(xy,xy^p\). At the two places take the same Teichmüller unit \(x=y\) of order three. The first product has order three, the second is one, and the norms to \(\mathbf Q_p\) are one. The good CM local Artin characters at \(p\) on \(A_1[p]\) and the Gaussian reference identify these unit products with their actions, up to the common inverse convention. The two local units act trivially on the cubic splitting fields of 2 and 3 over \(F\), which are unramified at \(p\). Their order-three action over the cyclotomic base is trivial on the splitting field of \(432^{1/p}\), whose relative degree divides \(p(p-1)\). In particular the prescribed element is compatible on all intersections. One may equally realize this by the relative ray norm construction in [the oriented pole comparison](../results/R2109-oriented-cubic-pole-consumers.md): over \(F(\mu_p)\) the last Kummer layer is a \(p\)-group; after the common restriction take a lift of order three in the preimage of the prescribed order-three subgroup. The rational norm-one condition fixes \(\mu_p\).

Any fixed rational cyclotomic condition of conductor prime to \(p\) asking for identity can be imposed as well, using the same local-inertia elements. To obtain \(3\mid v_p(r-1)\) exactly, first adjoin a sufficiently large \(p\)-power cyclotomic layer to the fixed fields with identity action there. For a sufficiently large multiple \(m\) of three, the next degree-\(p\) layer \(\mathbf Q(\mu_{p^{m+1}})\) is not contained in the fixed finite field composed with \(\mathbf Q(\mu_{p^m})\). This follows from stabilization of its intersection with the cyclotomic tower, or by disjoint ramification degrees in the prime-to-\(p\) part here. Choose the lift which acts nontrivially on that last relative cyclotomic group. Its restriction to the fixed fields is unchanged. Chebotarev over \(\mathbf Q\) gives infinitely many \(r\) with \(v_p(r-1)=m\); conjugation can invert the nontrivial cubic Frobenius without affecting nontriviality. Equation (2), or cubic reciprocity applied directly to the prescribed \(\pi_1(r)\), now yields \([p]_r\ne0\) since 2 is a cube and \(E=1\). Choosing auxiliary congruences at 7,13,37 ensures that their divisibility conditions on \(S\) also hold. This construction proves compatibility of the specified pole readings. It makes no assertion that the resulting integers lack the required two differently labelled active primes.
