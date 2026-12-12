# A local square test for a real conjugate of every CM point on the actual twist

**Theorem (proved).** Keep the odd level $n$, the simultaneous reversal and its imaginary quadratic twist $Y$ of the [CM orbit theorem](R2119-complex-conjugation-and-simultaneous-reversal-on-all-oriented-cm-orbits.md). Let $y$ be a geometric CM point of $Y$ of order $\mathcal O$. Move to any conjugate at the principal lattice. Use the following local notation at $\ell^r\parallel n$:
$$
 \mathcal O_\ell=\mathbf Z_\ell[\theta],\quad
 \bar\theta=-\theta,\quad\theta^2=d,\qquad
 T=\begin{pmatrix}a&b\\c&-a\end{pmatrix},\qquad a^2+bc=\nu\bmod\ell^r
$$
in the basis $1,\theta$, with $\nu$ nonsquare modulo $\ell$. Define
$$
 s=\min(r,v_\ell(2a),v_\ell(b-dc)),\qquad
 \kappa_\ell=\begin{cases}
  +1&s=r,\\
  \displaystyle\left(\frac{((b-dc)/\ell^s)^2-d(2a/\ell^s)^2}{\ell}\right)
       &s<r .
 \end{cases}                                                      \tag{1}
$$
The numerator is evaluated modulo $\ell$ after division of the individual coordinates. The symbol is always a sign. **The residue field of the closed point admits a real embedding if and only if every $\kappa_\ell=+1$.** In particular each prime dividing the order discriminant automatically passes. No maximal-order assumption or exclusion of extra automorphisms is needed.

For one prime power and $\mathcal O^\times=\{\pm1\}$, the following counts are for the actual markings at the principal lattice, before Galois orbits. Write $q=\ell$, so the total is $q(q-1)q^{2r-2}$. The numbers passing the test are
$$
\begin{array}{c|c}
\text{local algebra}&\#\text{ passing}\\ \hline
 \ell\mid \operatorname{disc}\mathcal O &q(q-1)q^{2r-2}\\
 \text{split unramified} &(q-1)^2q^{2r-2}/2\\
 \text{inert unramified} &(q(q-1)q^{2r-2}+2-(q+1)q^{2r-2})/2 .
\end{array}                                                       \tag{2}
$$

## 1. The norm refinement

A semilinear map of the free rank-one local CM module has the form $x$ times conjugation, and its square is the norm of $x$. For $x=u+v\theta$ the anticommutation equation is
$$
                           2au+(b-dc)v=0\bmod\ell^r .
$$
If $s=r$, the unit one suffices. Otherwise every unit solution reduces to the same projective pair modulo $\ell$, namely the pair in the preceding theorem after dividing by $\ell^s$. Its norm is a unit by the local calculation there. Thus a unit solution can be scaled by a rational unit to have norm one modulo $\ell^r$ exactly when (1) is positive, by odd-prime square lifting. If $\ell\mid d$, then $b$ is a unit and the symbol is a nonzero square. The existence criterion is unchanged by multiplication of the chosen basis by any CM unit, by a CM-linear or semilinear isomorphism of local lattices, and by $T\mapsto-T$. This also explains independence of the principal conjugate: transport of a CM elliptic curve and its torsion identifies CM actions up to the two field automorphisms, and the twist can add simultaneous negation.

Suppose some conjugate of $y$ is real on $Y$. On its untwisted marked CM curve complex conjugation then carries the marking to its negative up to a geometric isomorphism. Since the underlying invariant is real, take a real model of that elliptic curve. Complex conjugation acts semilinearly by the nontrivial involution of the CM order, and its square is one. The local torsion is free of rank one over the reduced order because the characteristic-zero CM lattice is a proper invertible order ideal. Composing with a geometric automorphism to identify the two markings does not change the square: such an automorphism is a CM unit of norm one and conjugation inverts it. This yields precisely the necessary solution at every level prime.

Conversely choose norm-one solutions $x$ in all the reduced local orders. After replacing $x$ by $-x$ if necessary, $1+x$ is a unit. In a local residue field one avoids $-1$ by this choice, and in the split ring the two residue components are reciprocal, so either both or neither are $-1$. Then
$$
                   x=(1+x)/\overline{(1+x)} .
$$
Thus the required semilinear involution is a conjugate of the ordinary bar map by a local unit. Equivalently, changing the marking by the inverse of this unit makes ordinary bar take it to its negative. Make these changes simultaneously by the order-unit ideles of the CM orbit theorem. They can be chosen to fix the twist field, unramified at the level. On the principal lattice ordinary complex conjugation is bar, so the resulting conjugate is fixed on $Y$. This proves sufficiency.

## 2. Counting the signs

The number of traceless markings modulo $q$ is $q(q-1)$, since $a$ is arbitrary and $bc=\nu-a^2$ is nonzero. Each has $q^{2r-2}$ lifts by freely lifting $a,b$ and solving for $c$. In the split case use a diagonal basis for the CM ring, with bar exchanging its two axes. An anticommuting semilinear matrix has the form
$$
                 \begin{pmatrix}0&u\\v&0\end{pmatrix},
                 \qquad cu+bv=0 .
$$
The square class of $uv$ is that of $-bc=a^2-\nu$. It depends only on the residue. Since $\sum_a(\frac{a^2-\nu}{q})=-1$, there are $(q-1)/2$ acceptable $a$. The sum follows by counting $(a-z)(a+z)=\nu$. This proves the second row of (2).

In the inert case write the operator in the unramified quadratic ring as
$$
                     T(z)=t\theta z+B\bar z .
$$
Here $t$ is scalar and $B$ is in the quadratic ring modulo $q^r$. Indeed linear and conjugate-linear operators give a direct splitting by reduction and lifting, and the trace condition on the linear part makes it $t\theta$. The square equation is $dt^2+B\bar B=\nu$. There are precisely two markings with $B=0$, both passing. For $B\ne0$ put $s'=v_q(B)<r$. The condition on the semilinear multiplier is
$$
                   x\bar B+B\bar x=0\bmod q^r .
$$
Modulo $q$ after dividing out the common power it makes $x$ proportional to $\theta(B/q^{s'})$. The norm square class thus changes sign if $B$ is multiplied by a unit of nonsquare norm.

For $s'>0$ both choices of $t$ lifting the two roots of $dt^2=\nu\bmod q$ exist uniquely for every $B$ by Hensel. Hence multiplication of $B$ by such a unit and relifting the same root pairs the two sign counts exactly. For $s'=0$ the sign is the symbol of $-d(\nu-dt^2)=d^2(t^2-\nu/d)$. Here $\nu/d$ is a nonzero square modulo $q$. The two roots are excluded and the sum of the symbols over the remaining residues is $-1$. For each allowed residue of $t$ there are $q^{r-1}$ lifts and exactly $(q+1)q^{r-1}$ choices of the unit $B$ per lift by the norm map. Thus among the unit-$B$ markings the excess of failures over passes is $(q+1)q^{2r-2}$.

Consequently the inert count, including the two exactly toral markings, is
$$
               \frac{q(q-1)q^{2r-2}+2-(q+1)q^{2r-2}}{2}.
$$
These are counts of markings with some real conjugate, not counts of distinct closed points.
