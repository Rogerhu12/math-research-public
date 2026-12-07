# A full-height bound or rank growth in every even principal series over the original cubic field

Let \(E/\mathbf Q\) be non-CM with an exceptional nonsplit normalizer at \(p>37\). Write \(J=j(E)=m/n\) in lowest terms with \(n>0\), \(H=\mathbf Q(E[2])\), and let \(F\) be the field of a nonzero point of \(E[2]\). Assume the three nonzero points form a transitive \(S_3\)-set. The quadratic Cartan field at \(p\), the signature of \(F\), all its ramified primes and the denominator of \(J\) may vary. For every even character \(\alpha\) of \(\mathbf F_p^\times\) of order \(d>4\), take any normalized weight-two new system \(g\) of conductor \(p^2\), trivial character, and principal-series inertial pair \(\{\alpha,\alpha^{-1}\}\). Denote its modular quotient by \(A_g\).

**Theorem.** There is a positive integer \(C_{p,d}\) computable from \(p,d\) alone. If even one such \(g\) satisfies \(\operatorname{rank}A_g(F)=\operatorname{rank}A_g(\mathbf Q)\), then
\[
 n^{1/p}\mid C_{p,d},\qquad C_{p,d}\le p^{(p-1)/4},\qquad
 \log^+|J|\ll p^2\log p,\qquad h(J)\ll p^2\log p .                 \tag{1}
\]
The constants are absolute and effective. The same implication holds under the weaker hypothesis that the three transported two-isogeny neighbors have pairwise torsion difference in \(A_g\).

Consequently if \(h(J)>Cp^2\log p\) for an absolute \(C\), **every** even principal system as above has new Mordell–Weil rank over this one \(F\). The same conclusion holds under the explicit finite-place inequality \(n>p^{p(p-1)/4}\). For \(J>1728\) these alternatives imply \(\operatorname{ord}_{s=1}L(g/F,s)\ge3\) for each of the \(\gg p^2\) complex systems in all these types, for sufficiently large \(p\). At least \(\gg p^{4/3}/\log p\) of them have \(L'(g,1)\ne0\) and \(\operatorname{ord}_{s=1}L(g\otimes{\rm Std}_H,s)\ge2\). All statements use one original curve. A nonintegral original point of true depth at least two at \(p\), or with a second exceptional prime greater than \(p\), satisfies the explicit finite-place inequality.

## The same two neighbors and one integral differential

Write \(Y=X_{\rm ns}^+(p)\). For each two-kernel \(L\subset E\), put \(P_L=(E/L,\text{transported }p\text{-mark})\in Y(H)\). The differences define a rational Galois-equivariant map from the augmentation representation of the three letters to \(A_g(H)_{\mathbf Q}\). This irreducible representation has a one-dimensional fixed space under the subgroup fixing \(F\) and no fixed space under \(S_3\). A rank equality in (1) therefore makes every difference torsion. This applies to all embeddings of the coefficient field of the same rational quotient.

At each \(q\mid n\), Zywina's denominator theorem gives \(p\mid v_q(n)\), \(q\equiv\pm1\bmod p\), and \(q\ge2p-1\). Let \(Q\) be the local Tate parameter for \(J\). The two transverse neighbors at this place have the same marked cusp and coordinates \(t,-t\) on \(Y\), with \(t^{2p}=Q\) and \(s=v_q(t)=v_q(n)/(2p)\ge1/2\). Indeed their Tate parameters are \(Q^{1/2},-Q^{1/2}\); taking the indicated \(p\)-th roots keeps the transported diagonal two-isogeny frame. The identical choice works in the complex Tate uniformization at any sufficiently large \(|J|\). The pair can vary from place to place, and torsion holds for all three differences. [Two transverse neighbors and their full marking](2026-12-07-rank-three-over-the-original-totally-real-cubic-two-division-field.md).

Fix a nonsquare \(d_0\in\mathbf F_p^\times\) and a primitive \(\zeta_p\). Set
\[
 S_\alpha(a)=\sum_{x\in\mathbf F_p}\alpha^{-1}(x^2-d_0)\zeta_p^{a x},\qquad a\ne0 .
\]
In each common cusp frame the normalized Cartan differential has first coefficient \(S_\alpha(a)\) up to a \(q\)-unit. A different nonsquare is \(c^2d_0\); changing \(x\) by \(c\) only changes \(a\) and a root of unity. For clarity, in the finite induced model the Cartan vector has affine entries \(\alpha^{-1}(x^2-d_0)\). Its pairing with the integral nontrivial unipotent vector \(w_\psi=\sum_x\psi(-x)e_x\) is the displayed sum up to orientation. Identify this vector with the unipotent projection of the full-level form normalized at that cusp with first coefficient one. The unipotent eigenspace has dimension one, so the resulting invariant form has first coefficient \(S_\alpha(a)/p\) up to the unit marking phases. Integrality of this choice follows also by reconstructing the Cartan vector \(v\) as
\[
 \frac{\dim V_\alpha}{|G|\|w_\psi\|^2}\sum_{b\in G}
    \langle v,bw_\psi\rangle\,bw_\psi,\qquad G=\mathrm{PGL}_2(\mathbf F_p).
\]
The pairings are algebraic integers, \(\|w_\psi\|^2=p\), and these denominators are prime to \(q\). The full-level slash translates have integral expansions away from \(p\), allowing the standard determinant transport between components. Thus higher coefficients are \(q\)-integral, and all complex coefficient embeddings on the circle of radius \(1/2\) satisfy the \(p^{O(1)}\) bound of R1928 §6. These statements concern a characteristic-zero differential in one new summand; there is no division by a Hecke congruence ideal at \(q\).

## A single integer for the entire denominator

For a torsion difference the local Abelian logarithm vanishes. Subtract the two primitives in the same cusp disk. The term of degree \(k\) has multiplier \(1-(-1)^k\), so after the linear term only odd \(k\ge3\) remain. For \(q\mid k\) one has \((k-3)s\ge v_q(k)\), since \(s\ge1/2\) and \(q\ge2p-1\); for \(q\nmid k\) this is automatic. Every term of the remaining integral has valuation at least \(3s\). Hence
\[
 v_q(S_\alpha(a))\ge 2s=v_q(n)/p .                                  \tag{2}
\]
For the same \(q\), the same \(a\) and the same extension of its valuation, (2) holds for every \(\alpha^u\), \(u\in(\mathbf Z/d)^\times\). Indeed the rational quotient is the full Hecke orbit. One can extend \(u\) on \(\mu_d\) fixing \(\zeta_p\), because \(p\nmid d\), and apply the differential calculation to the conjugate system on the original marked points.

Let \(L_d=\mathbf Q(\mu_d)\), \(L=L_d\mathbf Q(\zeta_p)^+\). Reflection \(x\mapsto-x\) gives \(S_\alpha(-a)=S_\alpha(a)\), so \(S_\alpha(1)\in\mathcal O_L\). It is nonzero: \(\Phi_p\) is irreducible over \(L_d\), and the coefficients of \(\sum_x\alpha^{-1}(x^2-d_0)X^x\) (using \(0\le x<p\)) are not constant. The \((p+1)/2\) distinct nonzero values of \(x^2-d_0\) cannot lie in a single coset of the kernel of \(\alpha\). Define
\[
 B_{p,\alpha}=N_{L/L_d}S_\alpha(1)
   =\prod_{a\in\mathbf F_p^\times/\{\pm1\}}S_\alpha(a),\qquad
 C_{p,d}=\max\{c\in\mathbf Z_{>0}: B_{p,\alpha}\in c\mathcal O_{L_d}\}.
\]
Changing \(\alpha\) among characters of order \(d\) gives conjugate integers; changing the nonsquare multiplies the norm by a unit. Each factor is integral. For \(q\mid n\), (2) for the actual \(a\) gives \(v_q(B_{p,\alpha^u})\ge v_q(n)/p\) for every \(u\), at one chosen extension of the valuation. The conjugates test every prime of \(L_d\) above \(q\), which is unramified there. This proves the divisibility in (1), with all pole exponents retained.

At any complex embedding put \(w(x)=\alpha^{-1}(x^2-d_0)\). Parseval gives \(\sum_a|S_\alpha(a)|^2=p^2\). Also \(|S_\alpha(0)|^2=p\): counting square roots gives, up to a unit, a Jacobi sum of the quadratic character and \(\alpha^{-1}\); both and their product are nontrivial. The constant term from the root count sums to zero. Hence the mean square over \(a\ne0\) is exactly \(p\). Pair \(a,-a\) and apply the arithmetic–geometric mean inequality to obtain \(|B_{p,\alpha}|\le p^{(p-1)/4}\) at every embedding. The nonzero algebraic integer \(B_{p,\alpha}/C_{p,d}\) has norm of absolute value at least one. This proves the numerical bound.

## The complex place of the same rational point

Assume the differences in one rational packet are torsion. Write \(s_0\) for the number of complex systems in the fixed (unordered) principal type. Twisting from \(S_2(\Gamma_0(p),\alpha^2)\) gives \(s_0\ll p\). Apply the rational finite-type trace and the integral Hecke construction of [R1928 §§3–6](../results/R1928-one-torsion-projection-full-j-height.md) and [R1947 §3](../results/R1947-short-integral-hecke-operators-and-near-linear-original-height.md) on \(Y\), with the ordinary \(N_{\rm ns}\)-fixed line and all embeddings of this type. The central character is trivial; evenness gives the plus line and its dimension is one. The fixed-type trace of the full arithmetic group-ring projector, cleared by \(|\mathrm{PGL}_2(\mathbf F_p)|\) and pull-push to \(Y\), isolates its orbit with operator norm \(p^{O(1)}\). All systems in that orbit have Euler factor one at \(p\); the good \(T_j\), \(j\le Cp^2\), separate their coefficient columns by the weight-two Sturm bound at level \(p^2\). If there are \(D'\) complex systems in the type orbit, the number in the packet(s) known to be torsion is at least \(D'/s_0\) by coefficient conjugacy. Integral operators formed from a basis of these \(T_j\) and the trace projector have the following pigeonhole property. Distinct vectors of complementary eigenvalues are separated by at least one in sup norm, since they are algebraic integers with every conjugate in the same vector. Integer coefficients of size \(\exp(C s_0\log p)\) therefore suffice to kill the complementary components while retaining at least one torsion packet, as in R1947. This gives a nonzero rational integral correspondence \(V\) with \(\log(2+\|V\|)\ll p\log p\) and torsion image of every difference.

At both 5 and 7, \(Y\) has good reduction. The residue degree in \(H\) divides 6. Put \(D_0(X;\ell)=2,\ D_1(X;\ell)=X,\ D_{i+1}=XD_i-\ell D_{i-1}\). Eichler–Shimura and reduction injectivity on prime-to-\(\ell\) torsion show that \(D_6(T_\ell;\ell)-1-\ell^6\) kills the prime-to-\(\ell\) part of the resulting torsion point. The equality used here is \(D_6(\mathrm{Fr}+\ell/\mathrm{Fr};\ell)=\mathrm{Fr}^6+\ell^6/\mathrm{Fr}^6\); the scalar diamond is trivial. The product at 5,7 kills the full torsion. By Deligne, on each surviving system \(|D_6(a_\ell;\ell)|\le2\ell^3<1+\ell^6\). Denote the composite with \(V\) by \(T\); it has the same logarithmic norm bound and retains a whole rational packet.

In the complex Tate chart of the original point use the short Abel path from \(-t\) to \(t\). Its dual Hodge norm is \(O(|t|)\) on the embedded cusp disk, by the disk mean-value estimate of R1928 §4. Its image under \(T\) is an integral period of the *whole* Jacobian of \(Y\). R1928 §5 bounds the shortest such nonzero period below by a constant times the reciprocal of the degree of the modular covering; here the degree is \(p(p-1)/2\). Thus for \(0<|t|<\exp(-C'p\log p)\) that image vanishes as a vector. Every differential in a surviving summand integrates to zero on this path.

For the actual archimedean \(a\), the product \(\prod_u S_{\alpha^u}(a)\) is a nonzero algebraic integer in \(\mathbf Q(\zeta_p)^+\). Its norm is a nonzero integer, and each of its other conjugates has absolute value at most \(p^{\varphi(d)}\). There is therefore a coefficient embedding \(u\) of the surviving packet with \(|S_{\alpha^u}(a)|\ge p^{-(p-3)/2}\), on this very cusp. The selected differential has first coefficient of that size divided by at most \(p^{O(1)}\). Its uniform Cauchy bound on the circle of radius \(1/2\) makes its linear integral on \([-t,t]\) strictly larger in absolute value than the remaining terms when \(|t|<\exp(-C''p\log p)\). This contradicts vanishing of the path integral. As \(J=t^{-2p}+O(1)\), (1) follows. In particular the fixed-\(p\) possible rational invariants under (1) can be enumerated effectively without specifying a denominator set or a cubic field.

For the final claims, if a pole occurs at true depth two then \(v_q(n)\ge p^2\); with a second larger exceptional prime \(r\), \(pr\mid v_q(n)\). In either case \(\log n\ge p^2\log(2p-1)\). Over a totally real \(F\) apply the cubic base change and the derivative moment of the two-neighbor reference to each type that now has new rank in every system. R1928 uses a quadratic sign difference; [R1932](../results/R1932-original-four-isogeny-monomial-full-height.md) uses the three-dimensional representation from the four-kernels. The present bound applies to the augmentation representation of the three actual *two*-kernels. Uniform nonvanishing of the two required central data for an arbitrary varying \(F,p\) is still open.


## How many systems can lose the original cubic rank

Write \(L_\infty=1+\log^+|J|\). For an unordered even type \(\{\alpha,\alpha^{-1}\}\), let \(b_\alpha\) count the complex systems for which all three actual neighbor differences have torsion image. This includes every system with no new rank over \(F\). With \(d=\operatorname{ord}\alpha>4\), whenever
\[
                  d\ge 8\sqrt p\,2^{\omega(d)}
\]
one has, with an absolute constant,
\[
                    b_\alpha L_\infty\ll p^2\log(2p).                 \tag{3}
\]
In particular the bound varies with the number of systems that fail to detect these particular two-kernels. It applies for all rational \(J\), and makes no assumption on \(k=\mathbf Q(\sqrt{J-1728})\).

The physical cusp fixes a single complex additive frequency \(a\ne0\). Put \(e_p(x)=e^{2\pi i x/p}\) and average \(|S_{\alpha^u}(a)|^2\) over the invertible exponents \(u\bmod d\), keeping \(a\) fixed. If \(b=(x^2-d_0)/(y^2-d_0)\) has order \(e\) modulo the common kernel of the characters, its normalized weight is \(\mu(e)/\varphi(e)\). The total absolute weight summed over \(b\in\mathbf F_p^\times\) is \((p-1)2^{\omega(d)}/d\), by counting the \(\varphi(e)\) elements of each order in the quotient. At \(b=1\) the sum along \(x=y\) and \(x=-y\), with their common origin counted once, is \(p-1\).

For \(b\ne1\), write \(s=x-y\). The number of pairs over \(s\) is \(1+\eta(bs^2+c)\), where \(\eta\) is the Legendre symbol and \(c=d_0(1-b)^2\ne0\). The constant contributes zero. Expanding \(\eta\) with its quadratic Gauss sum and completing the square gives the remaining sum exactly as
\[
                 \eta(b)\sum_{z\ne0} e_p(cz-a^2/(4bz)).
\]
Both coefficients are nonzero, hence its absolute value is at most \(2\sqrt p\). Thus, at this same \(a\),
\[
 \left|\frac1{\varphi(d)}\sum_u|S_{\alpha^u}(a)|^2-(p-1)\right|
             \le 2\sqrt p\,(p-1)\frac{2^{\omega(d)}}d .              \tag{4}
\]
In the stated range some embedding of every surviving rational packet has \(|S_{\alpha^u}(a)|\ge\sqrt{p/2}\). This use of (4) is archimedean. [Weil, *On some exponential sums*, PNAS 34 (1948), 204–207](https://doi.org/10.1073/pnas.34.5.204).

When \(b_\alpha>0\), the union of the torsion packets occupies exactly the fraction \(b_\alpha/s_0\) of the entire type orbit. Indeed scalar conjugacy bijects the systems above any two conjugate unordered types and preserves the condition on the rational quotients. The pigeonhole construction above therefore produces the integral correspondence with
\[
             \log(2+\|T\|)\ll (s_0/b_\alpha)\log(2p).
\]
Its image of each difference is zero. As \(b_\alpha\le s_0\ll p\), a Tate path of length \(\exp[-C(s_0/b_\alpha)\log(2p)]\) beats both the period lower bound and the polynomial Cauchy constants. Equation (4) supplies the first coefficient on the very same surviving system orbit and cusp. Comparison with \(J=t^{-2p}+O(1)\) proves (3). For bounded \(|J|\), (3) follows from \(b_\alpha\ll p\).

Across all even types of order \(>4\), the number of complex systems for which the two-neighbor augmentation is zero over \(\mathbf Q\) is consequently at most
\[
              p^{3/2+o(1)}+O\!\left(\frac{p^3\log(2p)}{L_\infty}\right).       \tag{5}
\]
Indeed the orders omitted by (3) have \(d\le p^{1/2+o(1)}\), and their types number at most \(\sum_{d\mid p-1,\ d\le p^{1/2+o(1)}}\varphi(d)\le p^{1/2+o(1)}\). Each has \(O(p)\) systems. There are \(\asymp p^2\) systems in total. For integral \(J\), write \(D=|\operatorname{disc}K|\). The [principal CM period bound, (2)](2026-12-07-mixed-periods-at-the-principal-cm-lattice-for-a-varying-original-cartan-field.md) substitutes into (3) to give
\[
 b_\alpha \ll \sqrt D\,\log^2(2D)\log(2p),\qquad
 b_\alpha\ll h_K^2\log(2p)/\sqrt D\quad(D\le p^2).                   \tag{6}
\]
The same holds if \(L_\infty\) is a fixed positive proportion of \(1+h(J)\), with the corresponding dependence in the constant. Thus for \(D\le p^{2-\delta}\) and any fixed \(\delta>0\), all but \(o_\delta(p^2)\) systems have actual new rank over \(F\) in this archimedean range. For \(J>1728\) each of these has analytic order at least three over the same totally real cubic field, by the two-neighbor base change theorem. For \(D\le p^{2/3-\delta}\), (6) also gives \(b_\alpha=o_\delta(p^{1/3}/\log p)\) separately in every type satisfying (3). Subtracting from the \(\gg p^{1/3}/\log p\) systems with \(L'(g,1)\ne0\) in that type leaves \(\gg p^{4/3}/\log p\) systems in total with a zero of order at least two in the individual factor \(L(g\otimes{\rm Std}_H,s)\). The denominators covered independently by (1) still have their explicit integer obstruction even when \(L_\infty\) is small.