# A single preassigned full-image auxiliary level for the norm character

Let $r>37$ be **any fixed prime congruent to one modulo twelve**. Use the divisors $Z_A$ and functions $V_r$ of [the cuspidal norm theorem](R2119-a-growing-cuspidal-norm-character-on-an-original-small-line-divisor.md) on the normalized fibre product $Y_r$. Write $M=M_r=\mathbf Q(\mathbf P(E[r]))$ for the projective field, $G=\operatorname{Gal}(M/\mathbf Q)$, and $F_A=\mathbf Q(A)$ for a line field. Let $\Theta_w$ denote the homomorphism obtained by evaluating $u_r$ and projecting to the local norm quotient at $w$ for the real $p$-cyclotomic extension, as in (1) there. We use this notation over either $F_A$ or $M$.

**Theorem (proved).** For every sufficiently large actual exceptional prime $p$ on every non-CM $E/\mathbf Q$, with no height or reduction hypothesis,
$$
      G=\mathrm{PGL}_2(\mathbf F_r),\qquad
      \max_{A,w\mid p}\operatorname{ord}\Theta_w(Z_A)
                            \gg_r\sqrt{\log p}
               \qquad\text{over }M.
$$
One can first use an unramified place of degree at most two of the corresponding line field. The bounds hold simultaneously at every prime in any preassigned finite list of such $r$. At $\bar J=0,1728$ the lower bound is $\gg_r\log p$.

## 1. The auxiliary image

For fixed $r$ the set of non-CM rational invariants with nonfull image at $r$ is finite. Indeed the large-prime nonsplit-normalizer reduction recalled in [the cubic loss theorem](R2119-bounding-the-raw-cubic-radicals-supplied-by-all-original-torsion.md) puts them on $X_{\rm ns}^+(r)$. The latter has genus greater than one. Its index is $r(r-1)/2$, it has $(r-1)/2$ cusps, and each of the two possible elliptic stabilizer orders has at most $2(r+1)$ fixed cosets for a generator. Indeed a fixed coset count in $\mathrm{PSL}_2(\mathbf F_r)$ is at most the centralizer order, bounded by the torus normalizer because the two geometric eigenlines must be preserved as a pair. The genus formula gives
$$
  g\ge1+r(r-1)/24-(r-1)/4-2(r+1)(1/4+1/3)>1
$$
for the primes under consideration, which start at $61$. Apply G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern* (1983), Satz 7. Each such non-CM invariant has a bounded set of exceptional primes by J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques* (1972). Quadratic twisting does not change the projective image, and full projective image here implies full linear image by perfectness of $\mathrm{SL}_2$ and surjective determinant. This proves the claim.

## 2. A height-bounded lift using only this same level

First assume $\bar J\ne0,1728$. The line action at $p$ is unramified with orbits of size one or two on the good geometric reduction by [the all-reductions theorem](R2119-the-two-auxiliary-levels-detect-every-actual-exceptional-point.md). Write $B$ for the largest order in $\mathbf F_p^\times$ of an orbit product of the $\bar V_r$. Pick any one orbit. Lift its product to a root of unity $\zeta$ of the same order, of degree at most $B$, at a chosen place above $p$.

Here is a justification of the lifting step on the fixed modular curves. For a singleton take $X_0(r)$ and $U=V_r(A)$. For a pair take the compactified curve with an ordered pair of distinct lines and $U=V_r(A)V_r(A')$. Both are geometrically connected, since $\mathrm{PSL}_2(\mathbf F_r)$ acts two-transitively on lines. The functions are rational over $\mathbf Q$ and nonconstant. For the last assertion let the first line be the canonical one at infinity. In the analytic expressions of the cuspidal norm theorem its $u_r$ has order $r-1$ in $q$ and any other has order $1/r-1$, with positive sum.

Thus $U$ is a finite flat morphism to the projective line. After excluding finitely many primes depending only on $r$ it extends as such over the integers with these primes inverted, by spreading out the finite locally free algebra. Its restriction to the nonelliptic open modular locus retains the displayed discriminant-ratio formula there. More explicitly, on $j\ne0,1728,\infty$ the line and ordered-pair covers can be formed from the finite étale $r$-torsion of a universal Weierstrass model over this open $j$-line, since twists by a sign act identically on the labels. The identification with the corresponding opens and the functions in characteristic zero extends after inverting finitely many primes, by finite presentation. Equivalently spread out the finite $j$-map as well, so that the opens are inverse images of this fixed open line.

Base change by the section $\zeta$ over a local integer ring at the chosen place. The resulting nonzero finite flat scheme has a point in the geometric special fiber given by our chosen orbit with an ordering. This point is a specialization from characteristic zero since flatness over a discrete valuation ring excludes vertical irreducible components. The lifted point lies over a finite extension of $\mathbf Q(\zeta)$ of degree at most $\deg U$ (use the global finite fiber and an embedding into the local algebraic closure). Its $j$-value $j_0$ therefore has degree $O_r(B)$ and height $O_r(1)$. For the height assertion take a fixed polynomial relation between $U$ and $j$ with coefficients in $\mathbf Z[U]$ having no common zero. At a root of unity the coefficient vector has bounded height, so the elementary polynomial root height bound gives the assertion. The point is noncuspidal since its $j$ specializes to $\bar J$.

## 3. The canonical line at the lifted invariant

Take any elliptic curve with this lifted invariant and identify its geometric good reduction with the given reduction, using potential good reduction at the chosen place. At a complex embedding take a fundamental period of imaginary part $y\ge\sqrt3/2$. From the product bounds in §2 of the cuspidal norm theorem we have
$$
 \begin{aligned}
 |u_r(\infty)|&\le(1.12/.89)r^{12}e^{-2\pi(r-1)y}<1,\\
 |u_r(\infty)u_r(a)|&\le(1.12\cdot .003/.89^2)r^{18}y^{-6}e^{-2\pi(r-2)y}<1
                    \qquad (a\in\mathbf F_r).
 \end{aligned}
$$
Both majorants decrease in $r\ge61$ and in $y$ and are below one at the first endpoint.

Choose the orbit of the reduction of this canonical line. If it has two members, lift its partner among the other $r$ lines. The corresponding product $v$ of one or two $V_r$ values satisfies $|v|<1$ by the displayed estimates and the normalization $V_r=u_r^{r+1}/r^{12}$. All the selected values lie in a field of degree $O_r(B)$ and have height $O_r(1)$ by the same fixed-curve argument applied now with $j$ as parameter. If the reduction has order $m\le B$ then $v^m-1$ is nonzero and has positive valuation at a place over $p$. Hence
$$
                   (\log p)/O_r(B)\le h(v^m-1)\ll_r B ,
$$
as desired. Formula (2) of the cuspidal norm theorem loses at most a factor two in passing from the orbit product to a norm class.

## 4. The special invariants and base change

In the two remaining cases use the order-three or order-four automorphism as in the all-reductions theorem. Since $r\equiv1\bmod12$, the Eisenstein or Gaussian ring contains an element of norm $r$. Indeed the corresponding polynomial $X^2+X+1$ or $X^2+1$ has distinct roots modulo $r$, and both rings are norm-Euclidean by nearest lattice point division. The element and its conjugate give endomorphisms of degree $r$ with distinct kernels, since conjugation is the dual and the two ideals are coprime. The automorphism group preserves each kernel. Frobenius interchanges the kernels since it conjugates the automorphism to its inverse. For the order-three case this was shown in the all-reductions theorem. For order four note that if $p\equiv1\bmod4$ then the coefficient of $x^{p-1}$ in $(x^3+cx)^{(p-1)/2}$ for $c\ne0$ is nonzero, contradicting trace zero by the same summation. Thus $p\equiv3\bmod4$ and Frobenius exchanges the two fourth roots of order four.

The orbit product of the two $u_r$ values reduces to $r^{12}$ by the multiplier formula. The product of the $V_r$ values therefore reduces to $r^{12(r-1)}$. The local norm order at this unramified quadratic line place is $\operatorname{ord}_p(r^{24(r-1)})\gg_r\log p$.

Finally pass in all cases to a completion of $M$ above the selected line place. Composition of restriction and norm on these local norm quotients is multiplication by the local degree, bounded by $|\mathrm{PGL}_2(\mathbf F_r)|$. Indeed norms down preserve the indicated norm subgroups by transitivity, and a norm from the lower cyclotomic extension stays a norm after base change by using the split factors of the tensor product. This gives the claimed order bound over $M$.
