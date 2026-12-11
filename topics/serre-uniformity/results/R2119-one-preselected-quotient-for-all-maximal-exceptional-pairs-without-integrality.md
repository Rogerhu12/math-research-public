# One preselected quotient for all maximal exceptional pairs without integrality

**Proved.** For a non-CM elliptic curve $E/\mathbf Q$ with at least one exceptional prime let $p(E)$ denote its largest nonsurjective prime. For each sufficiently large prime $p$ put
$$
 \mathcal R_p=\left\{r\text{ prime}:p^8\le r\le 2p^8,\
         r\not\equiv\pm1\bmod p,\quad v_p(r^{p-1}-1)=1\right\}.
$$
The set contains a proportion tending to one of all primes in the interval, also relatively within any fixed reduced arithmetic progression. Fix a $p$-adic embedding of the coefficients. For **every** $r\in\mathcal R_p$ there is a single fundamental Eisenstein newform quotient $A_{p,r}$ with the following simultaneous property for all non-CM curves with $p(E)=p$.

Let $M_r=\mathbf Q(\mathbf P E[r])$ and $F_r$ be the field of any one line of $E[r]$. Then
$$
 \begin{gathered}
           \operatorname{Gal}(M_r/\mathbf Q)=\mathrm{PGL}_2(\mathbf F_r),\\
           \operatorname{rank}_{K_{p,r}} A_{p,r}(F_r)\ge1,\qquad
           \operatorname{rank}_{\mathbf Z} A_{p,r}(M_r)
                     \ge r[K_{p,r}:\mathbf Q]\ge r\varphi(p+1)/2 .
 \end{gathered}                                                    \tag{1}
$$
Here $K_{p,r}$ is the coefficient field. The standard component is generated over the coefficient field by the actual $r$-line differences with the original $p$-mark. Its integral $\mathbf Z_p$-span coming from the augmentation has rank $r$, is saturated in the free part at the indicated Hecke component, and is already detected modulo $p$ in the product of the local multiplicative groups at $p$. It cannot be supplied by CM marked divisors. These conclusions require no bound or integrality assumption on $j(E)$.

The general uniformity question is equivalent to boundedness of these largest primes. Thus any unbounded countersequence must satisfy (1) at every indicated auxiliary prime simultaneously, including in the nonintegral double-zero case with arbitrarily deep poles.

## 1. The quantifiers and the auxiliary interval

Serre's open image theorem gives finiteness of the exceptional primes for each non-CM $E$. If a sequence of exceptional pairs has unbounded primes, replacing the prime of each curve by its largest exceptional prime preserves unboundedness. The converse is immediate. This reduction keeps the same rational curve but uses the new largest prime for its actual nonsplit marking and for all subsequent conditions. No assertion is made that an arbitrary smaller exceptional prime is itself maximal.

For such a pair every $r>p$ is surjective by definition. The two forbidden congruences remove $O(p^7)$ integers from the interval. The Wieferich condition $r^{p-1}=1\bmod p^2$ has just $p-1$ solutions modulo $p^2$ by the simple-root lifting criterion. It removes $O(p^7)$ more integers. The prime number theorem in a fixed reduced progression gives $\gg p^8/\log p$ primes there, proving the claimed proportions. In particular the choice of even a whole set of auxiliaries can be made before seeing $E$.

## 2. Local nonvanishing on the original first star

The actual marked point is potentially supersingular at $p$, as recalled in
[the unconditional supersingular detection theorem](R2119-unconditional-local-detection-at-all-large-cyclic-degrees-in-every-supersingular-disc.md).
Apply that theorem with $n=1$. Two cyclic lines of the original curve have discriminant unit ratio a nontrivial class over the local projective field. This is a first-level statement for $r$ itself. In particular it does not depend on tracing a point from any deeper $r$-tower.

Let $V$ be the augmentation of $\mathbf Z_p[\mathbf P^1(\mathbf F_r)]$. The group order $r(r-1)(r+1)$ is prime to $p$ and the action is doubly transitive, so $V/p$ is absolutely irreducible of dimension $r$. The map from $V/p$ to the product over the places above $p$ of $M_{r,v}^\times/M_{r,v}^{\times p}$, given by the actual ratios, is equivariant and nonzero. It is therefore injective.

## 3. The fixed characteristic-zero system and its integral test

Use the normalized product $Y_r=X_{\rm ns}^+(p)\times_{X(1)}X_0(r)$ and its Jacobian $J_r$. For a line $C$ let $P_C$ be the point with the rational original normalizer mark and that line. The divisor class
$$
                  D_r=\operatorname{div}_{Y_r}
                       \big(r^{12}\Delta(rz)/\Delta(z)\big)/p
$$
is rational of exact order $p$. Its Tate evaluation on $P_C-P_{C'}$ is the ratio in Section 2. It is supported at the good-Hecke ideal $\mathfrak m$ of $T_\ell=1+\ell\bmod p$. These assertions are proved in Section 2 of
[the integral first-star theorem](R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md)
by cusp ramification and perfection of the geometric projective-$p$ cover. They use $p\nmid r-1$, not an upper bound on $r$.

The
[unique fundamental system theorem](R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md)
applies with the exact congruence conditions defining $\mathcal R_p$. Section 6 of the integral first-star theorem identifies **all** the $\mathfrak m$-support with this type; its finite-group and weight argument uses only $r\not\equiv0,\pm1\bmod p$ and the non-Wieferich hypothesis for uniqueness. The bounds on $r$ relative to $p$ in the earlier integral-point construction were used to guarantee surjectivity and nonzero evaluation. Sections 1 and 2 supply these here. The resulting system has exact level $rp^2$, $a_r=1$, $w_{p^2}=1$, fundamental finite cuspidal type, and completed good-Hecke image $\mathbf Z_p$.

Take the corresponding optimal quotient $A_{p,r}$. The embedded dual contains $D_r$ by the polarization argument of Section 7 of the integral first-star theorem. In detail the connected kernel of the optimal projection has no rational Tate space at $\mathfrak m$, so neither does its dual. Its integral $p$-adic Tate module has zero $\mathfrak m$-summand as well by torsion freeness. The image of $D_r$ in that dual is therefore zero. Functoriality of the Tate evaluation on $A_{p,r}$ retains the injective local test.

The $\mathfrak m$-primary torsion over $M_r$ cannot have a constituent $V/p$. By Section 5 of the same theorem, on its socle each elementary unipotent $g$ satisfies $(g-1)^2=0$ by Chebotarev at good primes $\ell=1\bmod p$ and Eichler–Shimura. Such $g$ has order $r$ prime to $p$, so it acts trivially. These elements generate a transitive subgroup, whereas $V/p$ has no invariants there. This also excludes the constituent from the torsion modulo $p$ by the Hecke filtration and semisimplicity for the finite group. The local test therefore gives an injection of $V/p$ after passage to the free part. The elementary divisor theorem proves the claimed $\mathbf Z_p$-saturation of the image of $V$.

The rational standard representation is absolutely irreducible, hence its nonzero image generates a copy over $K_{p,r}$ as well. Taking line-stabilizer invariants gives the first rank assertion. The fundamental type has field of rationality containing $\mathbf Q(\zeta_{p+1})^+$, giving the second. Finally the main theorem of complex multiplication places finite marked CM curves in solvable extensions. Any such finite collection projects trivially to this standard component because the perfect subgroup $\mathrm{PSL}_2(\mathbf F_r)$ acts transitively on lines and trivially on every solvable quotient. This completes (1).

The theorem removes the need for an integral invariant in selecting one common first-level quotient for the maximal-prime problem. It still permits the actual standard components to have positive rank. A uniform contradiction on these components, or another global exclusion, is needed.
