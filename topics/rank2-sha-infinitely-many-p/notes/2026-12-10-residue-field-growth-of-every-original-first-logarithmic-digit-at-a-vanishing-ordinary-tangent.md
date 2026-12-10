# Residue-field growth of every original first logarithmic digit at a vanishing ordinary tangent

Use the [native fixed-stride construction](2026-12-10-fixed-stride-unit-digits-of-the-unshifted-logarithmic-directions-on-the-original-native-ray.md) with its fixed integer \(G>1\) generating \(H_s=(\mathbf Z/q^s)^\times/\mu_6\) for every \(s\), the marked degree-ninety section \(C\), and the normalized mass primitive \(B^\circ_{s,r}=(a/\eta_\pi)^s B_{s,r}\). Denote by \(\mathrm{Fr}\) arithmetic Frobenius at the native split place \(\pi\), acting on these opposite-division values in their unramified completion. With the branch \(\log_\pi q=0\) put
\[
              z_{s,r}=\overline{q^{-1}\log_\pi B^\circ_{s,r}}.
\]
This is defined even if \(B^\circ_{s,r}\) is a nonunit, by extracting the uniformizer power before taking the logarithm.

When \(m_\pi=0\), one has a constant \(c(q,G)>0\) for which, at every sufficiently large depth and every index,
\[
           [\mathbf F_q(z_{s,r}):\mathbf F_q]\ \ge\ c(q,G)s.          \tag{1}
\]
In particular every native Frobenius quotient has exactly
\[
       v_\pi\log_\pi\!\left(\frac{\mathrm{Fr}B^\circ_{s,r}}
                                      {B^\circ_{s,r}}\right)=1 .
                                                                    \tag{2}
\]
When \(m_\pi\ne0\), the valuation in (2) is at least \(s-1-v_\pi(m_\pi)\) for all \(r\) at large depth, and then every \(z_{s,r}\) belongs to \(\mathbf F_q\). This follows from the unshifted direction formula: Frobenius permutes the actual \(B^\circ_{s,r}\) by a cyclic shift, and the deep-layer estimate applies to any finite number of successive increments, even when the shift depends on \(s\).

## Frobenius, the pole at the origin and a two-step constraint

Write \(\alpha=\psi_{E_1}(\pi)\) for the CM Frobenius scalar, using arithmetic orientation. Its image in the \(a\)-adic unit group is not a root of unity, since its complex norm is \(q\). Its closed subgroup is open in the full unit group up to the finite tame factor. Fix \(e_0=e_0(q,G)\) with \(G^{e_0}\) in the closure of its image modulo \(\mu_6\). If \(f=[\mathbf F_q(z_{s,r}):\mathbf F_q]\), then on the entire stride-\(e\) orbit with \(e=e_0f\) the native valuation of \(B^\circ\) and the digit \(z\) are constant. Indeed each finite-level shift by \(G^e\) is a power of \(\mathrm{Fr}^f\), up to a sixth root which preserves the masses and the primitives. Lifts from the quotient to the full punctured theta line may add such rotations; the scalar functions used below are unchanged by them. The points \(Q\) projected onto \(E_1\) all have exact order \(q^s\) on the étale line. Their residue degrees over \(\mathbf F_q\) are at least \(c_q q^s\). In fact the order of \(\alpha\bmod a^s\) has this lower bound by the ordinary lifting law for a non-torsion local unit.

Let \(X=(\mathcal L^\vee)^\times\) be the punctured theta line, \(F=[G]^\sharp\), \(\phi\) the cubical Frobenius lift, and set \(J=(\phi^*C-C^q)/(q C^q)\bmod\pi\) as a rational function. Both terms in the numerator have fiber degree \(90q\), so \(J\) is a rational function on \(E_1\). It has a pole of order exactly \(q-1\) at \(O\). To check this, trivialize the line integrally there, using a parameter \(t\) defined over \(\mathbf Z_q\). The coefficient of \(C\) is \(t^6 u(t)\) for an integral unit \(u\). The Frobenius lift acts by \(\phi^*t=t^q+qv(t)\), where \(v(0)=0\) and \(v'(0)=\alpha/q\) is a unit. The fiber multiplier is an integral unit; after combining with \(\phi^*u/u^q\) the unit factor in \(\phi^*C/C^q\) reduces to one, by the correctly normalized Frobenius congruence on \(X\). Its first correction is therefore regular at \(O\). The remaining factor \( (1+qv(t)/t^q)^6\) contributes \(6\bar v(t)/t^q\) to \(J\). This proves the pole assertion.

For the stride \(e\), let \(C_0=\sum_{j<e}(F^*)^j C\) and \(C_1=(F^*)^e C_0\) on the special fiber, with the summation starting at zero. Let \(J_i\) denote the respective reductions of \((\phi^*C_i-C_i^q)/q\), using the integral lifts of these same sums. On a marked point of our orbit, if \(B^\circ\) is everywhere a nonunit, \(C_0=0\). Otherwise all endpoints are units. With \(b=\bar B^\circ_{s,r}\) and the constant \(c=z_{s,r}^q\in\mathbf F_{q^f}\), the two successive Witt equations hold:
\[
   J_0=cC_0^q+\mathcal D(b,C_0),\qquad
   J_1=cC_1^q+\mathcal D(b+C_0,C_1),\qquad
   \mathcal D(U,V)=((U+V)^q-U^q-V^q)/q \bmod q .                    \tag{3}
\]
Here \(C_i=0\) is allowed, since (3) is polynomial. All quantities are evaluated on the actual punctured line.

For each constant \(c\) these equations cut out a proper locus on \(X\) after eliminating \(b\). On its generic fiber use a coordinate \(t\) and its valuation at infinity, trivial on \(\overline{\mathbf F}_q(E_1)\). Both \(J_i/C_i^q\) are bounded at infinity, with respective leading residues
\[
               ([G]^{(i+1)e-1})^*J,\qquad i=0,1 .
\]
Indeed the highest fiber term in \(C_i\) is \((F^*)^{(i+1)e-1} C\), all its other terms have strictly smaller degree, and \(\phi,F\) commute by their cubical multiplication isomorphisms. Applying the Frobenius subtraction does not increase the other terms to the top degree. In an extension of this valuation the first equation forces \(b/C_0\) bounded, since \(\mathcal D(U,1)\) is monic of degree \(q-1\). The fiber degree of \(C_1\) exceeds that of \(C_0\), whence \((b+C_0)/C_1\) has positive valuation at infinity. The second equation would force \(c=([G]^{2e-1})^*J\) in the residue field. This is impossible for a constant, by the pole just proved. Therefore the resultant in \(b\) is nonzero.

## Bounding the étale order of any orbit in this locus

Compactify \(X\) by the two boundary sections of its ruled surface. Choose a fixed very ample divisor as a degree scale. Each of \(C_i,J_i\) is regular off infinity on the total line and has a pole there of order at most \(90qG^{4e}\). The two equations (3) have degrees at most \(q-1\) in \(b\); each coefficient has pole order \(O(qG^{4e})\). The Sylvester determinant of the two polynomials therefore defines a divisor of degree \(O_q(G^{4e})\), with constants independent of \(c,e,s\). Including the divisor \(C_0=0\) takes care of the nonunit case. We obtain a proper closed locus \(Z_e(c)\) of degree \(M\le C_qG^{4e}\) defined over \(\mathbf F_{q^f}\) and containing the whole marked orbit under \(F^e\).

If any point of that orbit lies on a vertical component of \(Z_e(c)\), its base point has degree at most \(O(fM)\) over \(\mathbf F_q\), since the full finite set of bases of vertical components is defined over \(\mathbf F_{q^f}\). Otherwise track the horizontal components that contain successive orbit points. No horizontal component is periodic under \(F^e\), by the complete-curve argument on the punctured line in the fixed-stride source. There must therefore be a transition from a component \(T\) to a component \(T'\) with \(F^e(T)\ne T'\): otherwise successive image components in this finite set eventually repeat, producing a periodic one. At such a transition the orbit meets the finite part \(T\cap(F^e)^{-1}T'\). The union of these finite parts over all horizontal component pairs is defined over \(\mathbf F_{q^f}\) and has size \(O(M^2G^{2e})\). For the degree bound, the pullback of a fixed ample numerical class by \(F^e\) is \(G^{2e}\) times that class: this holds on a fiber class by \(\deg[G]^e=G^{2e}\), and on the boundary section by the fiber power map. Bézout on the ruled surface then bounds the sum of proper intersections by a constant times \(M^2G^{2e}\). One can remove any boundary components from \(Z_e(c)\), since all marks are in \(X\).

In both cases some base point of order \(q^s\) on the original orbit has degree at most \(C_q f G^{10e}\) over \(\mathbf F_q\). The Frobenius lower bound consequently gives
\[
                         c_q q^s\le C_q f G^{10 e_0 f}.
\]
Taking logarithms proves (1). For sufficiently large \(s\) it gives \(z_{s,r}^q\ne z_{s,r}\) at every index. Since unramified Frobenius acts on the logarithm and induces \(q\)-th power on residues, (2) follows. The constants concern one study prime and do not give a bound on the number of study primes realizing the vanishing case.