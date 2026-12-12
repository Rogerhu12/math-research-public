# At most two pole depths under a single rank-one condition

Let $p$ be sufficiently large. Work at $n=1,k=2$ of [the diagonal quotient](R2119-a-quartic-class-number-range-for-the-diagonal-at-twice-the-attained-depth.md). Compare actual non-CM rational sources with the following data fixed.

* Fix $K$, the torus coordinates and the actual character $G_K\to T/T[b]$ with its identification at $p$. Thus $M'$ and its conductor away from $p$ are fixed.
* Fix the reversing representative $w\in T\iota$ of complex conjugation on the basis modulo $U$, and a full Tate cusp chart at a given prime $q$ which is a pole for the sources being compared. This fixes the measured additive digits. We work in a common algebraic closure with a place over $q$ chosen.

Write $e=-v_q(j)/p$. Call a system matched if it consists of a weight $\lambda$ on $T/T[b]$ nontrivial at the last step, and a newform with the local type induced by $\lambda$ at $p$ as in [the separated progressions theorem](R2119-separated-wild-fourier-progressions-and-a-one-sided-heegner-logarithm-bound.md). Use the corresponding rotation character $\theta$ of $M'/K$ and the chosen joint coefficient embedding. The point space is the $\theta$-space of $A_g(M')$ after rationalizing and extending along that embedding of the Hecke field. One can equivalently use the field cut out by the character.

**Theorem (proved).** If just one matched system has one-dimensional point space, then there are at most **two** possible $e$ for all these sources. There is at most one with
$$
                         e>(3/4+o(1))p .                             \tag{1}
$$
The error is uniform in the fields, forms, prime $q$ and chart. In particular there is at most one depth at a pole not dividing $C$. The conclusions hold whenever any actual full-wild CM projection is nonzero, in particular if $h_K>1$ and $t<\gamma(Y)$ by [the full vanishing theorem](R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps.md), or under the sufficient size condition in the diagonal theorem.

Conversely if three different depths occur, or two above (1), **every** matched system has point spaces of dimension at least two in both directions, with all the corresponding CM projections zero. For $h_K>1$ this forces $(s-1)D$ principal. These are statements for the fixed data above. They do not give an absolute bound on the largest depth.

## 1. The residue of the depth is fixed

The tame action of inertia at $q$ on a full parameter $x$ with $x^{p^2}$ the elliptic Tate parameter is through multiplication by $\zeta_p^e$ on choosing the generator corresponding to the fixed chart. Indeed $v_q(x)=e/p$ and roots of units of order $p^2$ are unramified. Its projective matrix is the corresponding upper unipotent in the last kernel. Projection to the last Cartan line gives an isomorphism on this unipotent subgroup by the nonzero nilpotent argument in [the cusp cover, §1](R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps.md). It is unchanged on passing modulo $T[b]$. Thus $e\bmod p$ is common to the sources, including the residue zero.

## 2. The first nonzero index in the opposite progression

Start with any matched system. Choose a simultaneous conjugate so that the $\lambda$-line has first progression $1\bmod p$, as in the separated progressions theorem. Point-space dimensions are unchanged by joint conjugation. In the expansion of the opposite line let
$$
       m=\min\{j\ge1:j\equiv-1\bmod p,\quad a_j(g)\ne0\}.
$$
Then
$$
                     p-1\le m\le 1+(p-1)p^2/6.                       \tag{2}
$$
Indeed the opposite differential is a nonzero $U$-invariant eigenvector for $T$ on the two-component curve. It is nonzero on each component as $T$ exchanges them. On the component of the cusp it descends to $Y_{\overline{\mathbf Q}}$ by the identification used in the diagonal theorem, with no ramification of the map modulo $U$ at that cusp. The translation orbit of the cusp under the square-determinant part of $T$ has size $(p+1)/2$: the last line fixes it and the residual nonsplit torus has trivial intersection with the projective unipotent stabilizer. The differential vanishes to order $m-1$ on each point of this orbit. The modular index of $Y$ is $(1-p^{-2})p^4/2$. Its twice-genus-minus-two is at most one sixth of this index by the modular genus formula. This gives (2) by taking the degree of the differential divisor.

## 3. Saving a factor two by keeping the unordered pair

There is a further joint choice still giving positive progression one and the same opposite index $m$, such that
$$
             v_q(a_m(g))\le
             \frac{p-1}{2}\frac{\log(\tau(m)\sqrt m)}{\log q}
                                  \le (3/4+o(1))p .                  \tag{3}
$$
Here $\tau(m)$ counts divisors. To prove this, use a finite Galois coefficient extension containing the coefficients and the character values. The average valuation of the conjugates of the nonzero algebraic integer $a_m$ at a fixed $q$-adic embedding is at most $\log(\tau(m)\sqrt m)/\log q$ by the absolute norm and the weight-two Ramanujan bound (P. Deligne, *La conjecture de Weil I*, 1974, applied at primes away from $p$, and the Hecke recurrence). All valuations are nonnegative. The subgroup acting on $\mu_p$ by $1$ or $-1$ has index $(p-1)/2$, so some element in it satisfies the first inequality. If it acts by $-1$, **exchange** the two inverse lines after conjugation. The additive digit is measured with the original root, so this choice restores progression one. The newform is the same for either line at that conjugate, and vanishing of individual algebraic coefficients is preserved. Complex conjugation on points alone exchanges the two point spaces. Thus both the rank hypothesis and the first nonzero index are preserved. Finally $q\ge2p-1$ and $\tau(m)=m^{o(1)}$ give the second inequality by (2).

## 4. One affine valuation formula above the cutoff

Use the normalized pair $\omega,w\omega$ for this joint choice and evaluate on $A$ of [the integral transport theorem, §1](R2119-unconditional-integral-hecke-transport-of-the-two-opposite-shallow-jets.md). In this paragraph $A$ can come from any source being compared. The Tate expansions and their termwise logarithms apply at deep poles too. The positive evaluation always has valuation $e/p$, since $b$ is a $q$-unit and the first coefficient is one. In particular the projected point is nonzero. For
$$
          e>B=4+\frac{p-1}{2}\frac{\log(\tau(m)\sqrt m)}{\log q}
$$
the negative evaluation has valuation exactly $me/p+v_q(a_m(g))-v_q(m)$. In fact every later possible index $m+pi$, $i\ge1$, loses at most $v_q(m+pi)\le 3+i$ in the denominator. For instance $m+pi<q^{3+i}$ by (2) and $q\ge2p-1$. Its valuation exceeds that of the term of index $m$ by at least
$$
                      ie-v_q(m+pi)-v_q(a_m(g))>0 .
$$
Thus for these $e$ the difference of the two valuations is
$$
                  (m-1)e/p+v_q(a_m(g))-v_q(m).                        \tag{4}
$$
The bound $B$ is $<p$ for all sufficiently large $p$, uniformly.

If the point space is one-dimensional, any two positive projected points are proportional over the coefficient scalars. By (4) of the integral transport theorem applied to $A$, their opposite points are proportional by the **same** scalar, since $cA=Aw$ and $c$ acts on points alone. Hence the difference of logarithmic valuations in (4) is common to all $e>B$. This comparison uses the same rational maps with coefficient projectors for each source, and requires no CM reference point. Strict increase proves uniqueness above $B$. At most one positive integer in the prescribed residue class is at most $B$, giving the theorem.

For the converse each matched space has dimension at least one by the nonzero positive evaluation after conjugation and invariance of the dimension. If a space were a line the preceding bounds would hold. Finally a nonzero full-wild CM projection would force just such a line by the diagonal theorem, including the possible CM forms. This proves the stated alternative.
