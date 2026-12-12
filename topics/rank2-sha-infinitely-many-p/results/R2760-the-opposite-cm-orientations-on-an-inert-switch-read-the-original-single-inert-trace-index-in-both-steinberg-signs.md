# R2760 — The opposite CM orientations on an inert switch read the original single-inert trace index in both Steinberg signs

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-opposite-cm-orientations-on-an-inert-switch-read-the-original-single-inert-trace-index-in-both-steinberg-signs.md)。以下保留全部证明正文。

# The opposite CM orientations on an inert switch read the original single-inert trace index in both Steinberg signs

Let $K=\mathbf Q(\sqrt{-3})$ and keep $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $C:y^2=x^3+25$, the old $\Omega$ and the bounded integral $B$ vector $f$ of [the cubic Brandt comparison](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md). Use the actual $A$ trace $T_A$ at an inert prime $q\equiv-1\bmod120p$, its index $\nu_A$ with infinity for torsion, the exchange reference $Q=(-9,36)$ on $B$, and the real norm kernel $V$ of [the exact trace index theorem](../notes/2026-12-12-the-exact-index-of-the-original-inert-trace-and-the-whole-primary-of-the-real-norm-kernel.md). Assume $p$ sufficiently large and $Q\bmod q$ nonzero in $B(\mathbf F_q)/p$. Choose a prime $\ell\equiv-1\bmod120p^h$ as a probe in that theorem, with $h$ arbitrarily large: it detects the exchanged residual row and, for nontorsion $T_A$, the primitive divided $A$ row. Let $G_q=C_p$, $G_\ell=C_{p^h}$ be the chosen angular quotients and use the original-field switched Jacobian $J_\ell$ of [the two Steinberg signs theorem](../notes/2026-12-12-two-steinberg-signs-of-exact-rank-one-on-original-angular-characters-through-the-full-inert-component-period.md). Write $e=p-1$.

The old $\Omega$-weighted component period at $q$ alone is identically zero on its odd angular quotient. Nevertheless the two original CM orientations give a connected torus reading on the *same* $q$ orbit. For every primitive $\chi$ of $G_q$, the reading of the $\chi$-sum, on each $W_\ell$ sign, has uniformizer valuation exactly
$$
                                  1+\nu_A                              \tag{1}
$$
as soon as $2\nu_A<he$ and $1+\nu_A<he$ in the nontorsion case. The uniformizer is $\chi(\sigma_q)-1$, and the reading is modulo $p^h$. In the torsion case its valuation is at least $\min(he,1+\lceil he/2\rceil)$. Thus this measurement to unbounded precision detects nontorsion of the actual single-inert $A$ trace, and in the nontorsion case gives $1+\frac12\log_p|\Sha(V/\mathbf Q)[p^\infty]|$.

In particular the optimal original inert flags in [the minimum and density theorem](../notes/2026-12-12-the-exact-minimum-and-the-law-of-the-first-nonzero-single-inert-trace-on-the-original-curve.md) give valuation $k=\frac12\dim\operatorname{Sel}_p(A/\mathbf Q)$ in both signs. At every sufficiently deep probe for any nontorsion $T_A$, for each such $\chi$ each sign has a classical old-congruent Steinberg constituent with simple central Rankin zero for the old cubic character times this **single inert angular character**, rank one on the indicated Mordell–Weil character space, and finite Tate–Shafarevich character subgroup. Here the ordinary old component comparison sees zero for every character, including these.

## The inert table and its two forced factors

Let $T$ denote the original old-cubic-weighted integral table with a spherical neighbor at each of $q,\ell$ and all fibers summed onto $G_q\times G_\ell$. Use $X=\sigma_q-1$, $Y=\sigma_\ell-1$, full norm elements $N_q,N_\ell$, and let
$$
         R=O[G_q\times G_\ell]/(N_q,N_\ell)
$$
for one unramified CM coefficient slot $O$. Summing over either full local circle gives the old spherical Hecke operator at that inert place. It has eigenvalue zero for $B$; the fixed enlarged old conductor can be taken with units only $\{\pm1\}$, so the entire neighbor trace is used. Consequently $T=XYV$ in the full integral group ring, with $V$ unique in $R$: the two augmentation ideals intersect in their product by the split constant and augmentation decompositions. The annihilator of $XY$ there is the sum of the two norm ideals.

The single-inert table vanishes even on its primitive odd characters. Its absolute square is given by the two central factors $L(\psi_A\chi,1)L(\psi_C\chi^{-1},1)$. Each has sign minus at a single inert ramified angular letter, by the inert sign and Gauss calculation in [the divided central value theorem](../notes/2026-12-12-the-divided-central-value-identity-for-the-two-inert-companion-points-in-the-entire-norm-quotient.md). The column with trivial character is zero as well. Fourier inversion proves the asserted complete vanishing.

For the two-inert table let $\dagger$ conjugate coefficients and invert the labels. In $R$ we have
$$
                      (V V^\dagger)=(D_A),                             \tag{2}
$$
where $D_A$ is the integral two-transverse determinant of the divided central value theorem, with inversion of both Artin conventions if necessary. We give the local normalization checks for this use of the Brandt integral. At each inert $v=q,\ell$ the normalized Satake eigenvalues of $B$ are $i,-i$. The $v+1$ spherical neighbors sum to zero and their matrix coefficient on two distinct neighbors is $-1/v$. On a nontrivial angular character the raw compact torus integral with total volume one is $(1+1/v)/(v+1)=1/v$. The Waldspurger normalization multiplies this by
$$
 \frac{L_v(1,\eta_{K/\mathbf Q})L_v(1,\pi_B,\mathrm{Ad})}
      {\zeta_v(2)L_v(1/2,\pi_{B,K}\otimes\Omega\chi)}
             =(1+1/v)^{-2}.
$$
Indeed the denominator Rankin factor is one on a ramified character, the adjoint eigenvalues are $1,-1,-1$, and the quadratic eigenvalue is $-1$. The normalized integral is $v/(v+1)^2$. The square of the index of the old local units in the conductor units contributes $(v+1)^2$ in the unaveraged sum. Thus the resulting multiplier is $v$, a $p$-unit, even when the character has order strictly below the available angular depth. The two normalized primitive values are the same $L(\psi_A\chi,1),L(\psi_C\chi^{-1},1)$ as in the bounded cubic table, now with the two inert letters. All old factors are fixed because odd angular characters are trivial on the old inert and ramified rational ideal generators.

To connect to the integral determinant, use the marked period-normalized CM arrays $Z_A$ and $Z_C$ and their integral study factors in the divided central value theorem. Its interpolation argument applies at every pair of nontrivial angular characters: both auxiliary Euler factors are omitted and the values there are primitive. The old translations are group elements, smoothing multipliers have fixed unit augmentation and the study multipliers are units. The same normalization can be used on the inverted $C$ labels. With a Gauss-normalized convention the Gauss sum on an inert residue field with a nontrivial odd angular character is $v$ up to the fixed additive-character translation, by summation on the rational scalar lines; these changes again multiply by $p$-units independent of the character or by a group element. The fixed old comparison constant is the one in the bounded table. It is a unit away from fixed primes. It follows by evaluating on all full-support characters that
$$
                   T T^\dagger=u\,Z_A Z_C^\#\quad\hbox{in }R,
                      \qquad u\in R^\times .
$$
Here $\#$ implements the inverse $C$ label. Indeed only the two rational moving factors just computed, the fixed old constant, and the displayed invertible marking multipliers occur. Full-support characters separate $R\otimes\mathbf Q_p$, and $R$ is torsion-free. The [two-place integral division](../notes/2026-12-12-integral-division-at-inert-auxiliaries-and-the-exact-two-place-mixed-cm-moment-at-every-depth.md) gives $Z_D=u_DXYD_D$ for $D=A,C$. The reference determinant $D_C$ is a unit for precisely the reference conditions used here, by the divided central value theorem. Cancelling $(XY)^2$ in $R$ proves (2) since $X^\dagger,Y^\dagger$ are associates of $X,Y$, which are regular in this full-support quotient.

The rational normalizer of $K$ used for $f$ takes each reference neighbor at an inert place to another in the same entire torus orbit. A unit in the local quadratic torus takes one to the other. The proof of the old reflection identity for the bounded table thus gives $T^\dagger=\epsilon[\gamma]T$ also for these two inert letters. Cancellation gives $V^\dagger=u'V$ for a signed group element $u'$. The input is the actual fixed torus and the signed old vector; this comparison of the two slots is needed at split $p$.

## Reduction of opposite orientations

At the switching place choose the two fixed CM lines $z,z^\ell$ on the same positive component, in residue notation. Neither is a rational node. At each old and $q$ label $x$ form the difference of the corresponding two CM points at the same away-$\ell$ entries. It specializes to multidegree zero at the marked place. If generic connected components need separate degree corrections, apply the fixed $U=T_s-(s+1)$ of the two-sign theorem. Over each geometric connected component this gives an integral Jacobian point. On the old reading it acts by the fixed $p$-unit $u_s$. All ensuing identities allow this unit.

Use the graph character $d(0,f)$ modulo $p^h$ on the connected geometric Néron torus. It is harmonic there because the vertex Laplacian is $(\ell+1)(0,f)$. An integral cycle lifting its reduction exists by the saturated image of the graph boundary (or by lifting and correcting its boundary by $p^h$). Its evaluation modulo $p^h$ followed by the additive angular logarithm is independent of the lift. On the positive vertex at $x$ the outgoing weight is $f(w_{x,t})$ up to a common sign, $t$ running over $\mathbf P^1(\mathbf F_\ell)$. Specialization of the two-point difference uses the rational function with divisor $[z]-[z^\ell]$. Its node values are
$$
                   \frac{t-z}{t-z^\ell}\quad(t\in\mathbf P^1(\mathbf F_\ell)),
$$
with the usual value $1$ at infinity. This map identifies the rational projective line bijectively with $\mu_{\ell+1}$: it takes its values there, and it is an invertible projective linear transformation. The original nonsplit torus acts in this coordinate by multiplication by $a/\bar a$ or its inverse, giving exactly its own integral angular labels up to a fixed origin and orientation. Use the markings transported by the old $K$-ideles, so that the orientation is common to the packet. An additive constant in the log at a vertex contributes zero since $\sum_t f(w_{x,t})=0$. Multiplying node values with harmonic weights is the toric gluing formula for a multidegree-zero divisor on the semistable curve. The logarithm here is the surjection from $\mathbf F_{\ell^2}^\times$ to $\mathbf Z/p^h$ restricted to $\mu_{\ell+1}$, which is surjective there as $\ell-1$ is a $p$-unit.

The $W_\ell$-translate is on the negative copy. On every such star the weights of $d(0,f)$ are constant. The two translated points still reduce to conjugate nonsplit lines: the uniformizer exchanges vertex types and transports residue coordinates by a rational projective change or residue Frobenius. The product over rational nodes of the values of their ratio function has zero angular logarithm: in a rational coordinate it is the product of all of $\mu_{\ell+1}$, hence a sign. Scaling the rational function contributes $(\ell+1)$ times a logarithm and is immaterial. Thus the $W_\ell$-translate contributes zero to this reading. Projection to either $(1\pm W_\ell)/2$ gives one half of the same reading, also after localization at $\mathfrak m$ by good Hecke equivariance.

Weight the differences by the fixed old $\Omega(x)$ and collect their $q$ labels. The toric logarithm in either sign now gives, up to a unit and label convention, exactly
$$
          \left.\frac{\partial T}{\partial Y}\right|_{Y=0}
             = X V(X,0)\quad\hbox{in }(O/p^h)[G_q]                     \tag{3}
$$
where the right side means multiplication by $X$ from the norm quotient; $V(X,0)$ itself is canonical modulo $(N_q,p^h)$. This equality follows by summing each neighbor with its additive $\ell$ logarithm. The derivative is well defined modulo $p^h$ since the cyclic relation has linear coefficient $p^h$. The harmonic character retains this genuine moving coefficient even though the old ordinary component reading on the $q$ orbit is identically zero.

## Index and visible Selmer spaces

Specialize $X=\chi(\sigma_q)-1$ and $Y=0$ in (2). In the DVR $O[\zeta_p]$ with $v_X(X)=1$, the congruence is to precision $he$. For the prescribed inert probes the specialized $D_A$ has truncated valuation $\min(he,2\nu_A)$ by the bordered determinant calculation (5)–(6) in the exact trace index theorem. The reflection identity implies equal valuations of $V$ and $V^\dagger$ on this character, so
$$
            \min(he,2v_X(V(\chi,0)))=\min(he,2\nu_A).
$$
All primitive choices have the same valuation because their cyclotomic evaluations are conjugate over the unramified coefficients. Equation (3) proves (1), the stated torsion bound, and the positive-density optimal index assertion. Arbitrarily deep choices exist separately for each original $q$ as in the exact trace index theorem.

When the reading is nonzero, the torsion-free localized point argument of the two-sign theorem makes the actual signed global combination nontorsion. The two orientations may carry inverse Artin actions. Their weighted difference lies in the sum of the $\Omega\chi$ and inverse-character spaces; at least one of the two single-orbit character sums has a nontorsion modular projection. Its simple constituent is non-CM since it is Steinberg at $\ell$, and is old-congruent by localization. The Gross–Zagier formula and [Nekovář, Theorem 3.2](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf#page=19) give the exact analytic rank and the rank-one/finite-primary conclusions for that character and its inverse, as in the two-sign theorem. Finiteness is for the entire indicated character subgroup of the usual Tate–Shafarevich group. The realization uses the original $K$, the original strict-flag trace and both classical signs. It leaves open the existence of infinitely many study primes at which the original index or primary has the required small size.
