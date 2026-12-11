# A quadratic class extension with every small nonpole split over a field of degree at most ninety-six for arbitrary rotation field

Let $E/\mathbf Q$ be non-CM with an actual nonsplit-normalizer prime $p>37$ and rotation field $K$. Write $J=j(E)$ and let $S$ be the set of true poles of $J$. We assume $p$ sufficiently large only to ensure full projective image at the two fixed auxiliary primes $r=19,23$. This holds by [the fixed auxiliary level result](R2119-uniform-complete-splitting-from-one-coefficient-prime-at-any-fixed-auxiliary-level.md), §1. Equivalently one can impose that fullness directly with $p>37$.

Choose any $E[r]$-line with field of definition $D_r$ and put
$$
                      F_r=D_r(\sqrt{-r},\sqrt{10}).
$$

**Theorem.** For at least one of $r=19,23$ the extension $F_rK/F_r$ is quadratic and everywhere unramified. Every prime of $F_r$ above every rational prime
$$
                      q<p^2/4,\qquad q\notin S                      \tag{1}
$$
splits completely, with no restriction on the residue degree. In particular for integral $J$ we have
$$
 \operatorname{Cl}(F_r)/
        \big\langle[\mathfrak q]:\mathfrak q\mid q,\ q<p^2/4\big\rangle
                \ \twoheadrightarrow\ \mathbf Z/2,\qquad
                    [F_r:\mathbf Q]=4(r+1)\le96.                   \tag{2}
$$
The admissible choice of $r$ only needs $K\ne\mathbf Q(\sqrt{-r}),\mathbf Q(\sqrt{-10r})$. The conclusion holds for every line at that $r$. This applies without an Eisenstein comparison, a fixed two-division sign or a restriction on any contact depth.

## 1. A fixed odd-order stabilizer

The field $K$ is imaginary since complex conjugation is split and nonscalar on $E[p]$, and $p$ is inert in $K$ by R5, as recalled in [the rotation quotient calculation](R2119-square-numerators-between-zero-and-1728-and-the-coefficient-prime-rotation-quotient.md), §1. In the full projective $r$-division field $L_r$ the sole quadratic subfield is $\mathbf Q(\sqrt{-r})$, by the determinant modulo squares and $r\equiv3\bmod4$. Its group $\mathrm{PSL}_2(\mathbf F_r)$ over this quadratic field is perfect, so every abelian quotient over $\mathbf Q$ factors through this sign.

The field $D_r$ corresponds to a line stabilizer of order $r(r-1)$, containing both determinant square classes. Its intersection with $\mathrm{PSL}_2(\mathbf F_r)$ has odd order $r(r-1)/2$. Thus $D_r(\sqrt{-r})$ has degree $2(r+1)$, and the projective image at $r$ of $G_{F_r}$ has odd order. Also $\sqrt{10}\notin L_r$, giving the degree in (2). The only imaginary quadratic subfields of $L_r(\sqrt{10})$ are the two listed for the choice of $r$. The two lists are disjoint, so one may choose $r$ with $K\not\subset L_r(\sqrt{10})$.

At $r$ we already have complete splitting after base change to $F_r$, because $10$ is nonsquare modulo both $19$ and $23$. Each completion contains the unramified quadratic extension and the ramified quadratic from $\sqrt{-r}$. Their compositum contains every quadratic extension of $\mathbf Q_r$.

## 2. The trace test at every small nonpole

Let $\chi$ be the sign of $K$. Every $g$ with $\chi(g)=-1$ has trace zero modulo $p$, since it acts by a multiplier composed with the field involution in the nonsplit normalizer. We prove that for $q\ne r$ in (1) every such element of a decomposition group at $q$ has trace zero also on $E[r]$.

First let $q\ne p,r$ and $q\notin S$. On prime-to-$q$ Tate modules, any inertia element and any arithmetic Frobenius lift have integral traces bounded by $2$ and $2\sqrt q$, respectively, independent of the Tate prime. Indeed after passing to good reduction they act by automorphisms or by the Frobenius morphism followed by a descent isomorphism. The traces and bounds follow from their degrees one and $q$, as detailed in [the five-torsion calculation](R2119-a-real-cyclic-quartic-class-extension-over-the-five-torsion-pair-field.md), §1. Thus a negative sign forces integer trace zero for inertia at every such $q$, and also for every Frobenius lift at $q<p^2/4$.

To pass to the entire decomposition group at a small nonpole, take one lift $\phi$ and an inertia element $i$. If $\chi(\phi)=1$ and $\chi(i)=-1$, both $i$ and $i\phi$ have zero trace, so all $i\phi^n$ do by Cayley–Hamilton. If $\chi(\phi)=-1$ then $\phi^2$ is scalar by the zero trace. Hence the zero traces of $i$ or $i\phi$, when the respective sign is negative, already give all the required parities. Density and reduction at $r$ prove the assertion.

At $q=p$ the source has potentially good supersingular reduction. Indeed a pole is excluded by the original Tate conditions, and the inertia calculation of [the two-torus estimate](R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori.md), §1, gives an inertia group of order at least $(p^2-1)/6$ in the nonsplit Cartan, excluding a formal line from potentially ordinary reduction. Since $p$ is inert in $K$, the negative sign means odd Frobenius parity. Geometric inertia on prime-to-$p$ torsion is cyclic of order $e=1,2,3,4$ or $6$. For $e\le2$ a quadratic twist has good supersingular reduction over $\mathbf Q_p$, with trace zero, proving the assertion for every odd parity. For $e=3,6$ the special invariant is zero, and for $e=4$ it is $1728$. Supersingularity forces $p\equiv-1\bmod e$ in either case. Hence Frobenius inverts a generator of inertia and swaps its two distinct eigenlines, giving trace zero again for every odd parity.

A nonsingular trace-zero matrix in odd characteristic has projective order two. The odd-order stabilizer from §1 cannot contain such a matrix projectively. Therefore $\chi$ takes value one throughout the decomposition groups over $F_r$ at the primes in (1). The inertia argument also gives unramifiedness at every larger nonpole.

## 3. True poles

At each true pole $q$ the Tate description up to quadratic twist gives trivial projective inertia on $E[p]$, since the nonsplit normalizer has order prime to $p$ and a unipotent has order one or $p$. In particular $K$ is unramified there. If a rational Frobenius has negative sign, the trace of the Tate representation forces $q\equiv-1\bmod p$. This proves unramifiedness everywhere, including the infinite places since $F_r$ contains $\sqrt{-r}$, and ordinary class field theory now gives (2).
