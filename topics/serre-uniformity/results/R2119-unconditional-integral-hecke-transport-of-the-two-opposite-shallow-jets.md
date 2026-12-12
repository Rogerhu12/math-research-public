# An unconditional relation on the entire integral lattice at a shallow pole

Use [the diagonal marking](R2119-a-quartic-class-number-range-for-the-diagonal-at-twice-the-attained-depth.md) at $n=1,k=2$, $h_K>1$. Let $q\mid C$ be an actual shallow pole and put
$$
 e=-v_q(j(E))/p,\qquad d\in\{1,\ldots,p-1\},\quad d\equiv e\bmod p,\qquad
                         k_q=e-1-2\lfloor e/p\rfloor .
$$
Use $W,\ell,\varpi,\varpi_0=\varpi^\ell$ of [the shallow principal-parts theorem](R2119-all-tame-principal-parts-of-the-wild-difference-at-a-shallow-pole.md), so $\varpi_0^p=q$. Fix a generator of the local inertia quotient taking $\varpi_0$ to $\alpha\varpi_0$, $\alpha$ a primitive $p$th root in $W$. Let $\sigma$ be its image on $M'$ and $s$ the corresponding last Cartan translation, so $\sigma D=sD$ for the CM trace.

**Theorem (proved).** For *every* integral differential on $Y/W$,
$$
 \boxed{\quad
   \sum_{a\ge0}\frac{q^a}{p-d+pa}L_{p-d+pa}(\omega)
                              \in q^{k_q}W .
       \quad}                                                        \tag{1}
$$
Here $L_m$ are the explicit sums at the conductor-lowered parents in §4 of the shallow principal-parts theorem. There is no assumption on $t$ or on nonvanishing of a CM projection. When $e\ge2$ the exponent $k_q$ is positive. Except if $q=2p-1$ and $d=1$, the polar parts
$$
                   b_i^{(p-d)\ell} z_i^{-(p-d)\ell}
                     \quad\text{at the respective }P_i                \tag{2}
$$
then come from a rational function on the special fibre with no other poles, adding at coincident points. In the exceptional case the corresponding necessary test on every differential modulo $q$ is
$$
        (p-1)^{-1}L_{p-1}(\omega)+L_1(\operatorname{Cartier}\omega)^q=0.
                                                                         \tag{3}
$$
There is an exact transport identity (7) below even at $e=1$.

## 1. Two equivariant divisors before the component quotient

Work on the full two-component projective frame curve modulo $U$, denoted by $\mathcal B$, before taking the involution quotient giving $Y$. Right translations by $T$ and its normalizer are defined over $\mathbf Q$ here. A chosen component gives the identification with $Y$ over $W$. We use the product of the two Jacobians on the geometric components. In evaluating a divisor class or logarithm, subtract its degree on each component times a cusp there. With rational coefficients the choices are immaterial by Manin–Drinfeld, including under changes of component. These conventions define rationalized equivariant maps on divisors.

Let $P$ be the image of an actual basis, in the lifted Cartan coordinates. Let $w$ be the reversing involution representing complex conjugation on that point, so $cP=Pw$. Indeed on the quotient by $U$ the reversing coset acts there through $T\iota$, and its representative in that coset squares to one projectively. Use the principal CM lattice of conductor $C$ and choose a compatible frame so that $cy=yw$ in $\mathcal B$. This can be done simultaneously with the local identification at $p$ in the diagonal theorem. The two reversing elements have the same determinant square class, that of $-1$, so differ by a square in $T$, and conjugation by $T$ realizes every such change without altering the chosen torus orientation. Here $w$ need not exchange components and need not be the auxiliary involution defining $Y$.

Use the following divisors on $\mathcal B$:
$$
            D=\operatorname{Tr}_{H_{Cp^2}/M'}y,\qquad
            A=\sum_{u\in T[b]}Pu .
$$
The CM trace lifts to one component by [the compensating inertia argument, §2](R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps.md). Both divisors are fixed by $T[b]$, and for $B=D,A$ we have
$$
                cB=Bw,\qquad \gamma B=B t_\gamma
                              \quad(\gamma\in G_K),                    \tag{4}
$$
where $t_\gamma$ represents its actual image in $T/T[b]$. For $D$ this follows by lifting each element of $\operatorname{Gal}(M'/K)$ by inertia at $p$, where CM and actual projective units agree modulo $T[b]$. The whole kernel $T[b]$ acts on the CM trace by permuting its terms by the same inertia argument. For $A$ it follows by construction. Any other CM seed in the same oriented orbit gives a translate of $D$, so the divisibility in (1) is unaffected by that choice: on its lifted component the translation identifies integral lattices and commutes with $s$.

## 2. The comparison includes zero projections

For a differential $\omega$ on $\mathcal B$ write $\mathcal L_B(\omega)$ for evaluation on the $q$-adic logarithm of $B$ with the cusp convention above. Fix a $T$-character $\lambda$ trivial on $T[b]$ with $\lambda(s)=\alpha^d$, acting by pullback on differentials. Work first in characteristic zero at a joint eigenvector $\omega$ for that character and all good Hecke operators. Write $w\omega$ for the pullback.

We claim
$$
       \mathcal L_D(w\omega)\mathcal L_A(\omega)
                    =\mathcal L_D(\omega)\mathcal L_A(w\omega).        \tag{5}
$$
Here the same orientation $w$ is essential. By the matched type calculation in [the separated progressions theorem, §1](R2119-separated-wild-fourier-progressions-and-a-one-sided-heegner-logarithm-bound.md), the relevant representation is the compact induction for $\lambda$ at $p$, of conductor $p^4$, and the $\lambda$-line in its full projective type is one-dimensional. This implication uses just the presence of the $U$-fixed $\lambda$-line. The rational maps from the middle-lattice construction in [the rational detection theorem, §§1–2](R2119-every-matched-wild-type-detects-a-true-pole-on-the-original-rational-quotient.md) and their translates realize the entire type at the chosen Hecke embedding. One obtains the map corresponding to $\omega$ by linear combination, projecting on $U$ and $\lambda$ and using the chosen coefficient embedding. The rational Hom injection there makes the differential identities identities of these projected maps up to constants, removed by the cusp convention.

By (4) the two evaluated points for $\omega$ belong to the same rotation space on the modular factor after coefficient extension. Those for $w\omega$ are their images by $c$ on points alone, with coefficients unchanged. If the evaluated CM point is zero, both CM terms of (5) vanish. Otherwise the rank-one theorem for the diagonal marking applies. To check descent to its connected quotient, add to the projected map its translate by the component-exchanging involution defining $Y$. The added map has the inverse weight and therefore contributes zero to the original rotation projection. The invariant sum factors rationally through $Y$ after tensoring with the coefficient field, by pull-push. Expanding in rational maps then gives a nonzero projection through a rational map as required there. The order is divisible by $p$, so [the dihedral rank argument](R2119-rank-one-even-when-the-actual-rotation-field-contains-the-cm-field.md) covers all CM possibilities as well. Consequently the actual and CM projected points are proportional and the same scalar holds after applying $c$. This proves (5) upon taking logarithms. No assertion of simultaneous nonvanishing is used.

## 3. Two Hecke series on the integral lattice

At the actual cusp take a full Tate parameter $x$ with $x^{p^2}$ the Tate parameter of the elliptic curve. Then
$$
               x=\delta\varpi_0^e,\qquad \delta\in W^\times
$$
since $p^2$-th roots of units are available over the strict unramified base. The chosen inertia acts by $x\mapsto\alpha^e x$. Its image on the projective level modulo $U$ is $s$ since the Tate transvection lies in the last kernel and $T[b]$ intersects the last Cartan line trivially. In particular the additive progressions of $\omega,w\omega$ in the full cusp parameter are $1,-1\bmod p$ respectively.

With one common normalization on the two forms, their coefficients at index $m$ in their respective progressions are $u_{\pm,m}a_m(g)$, where $g$ is the normalized newform and $u_{\pm,m}$ are roots of unity. Crucially the constants can be taken **independent of $g$** for fixed $\lambda$, cusp and $w$. Indeed the type is the same induced representation for every $g$ here. Identify it by taking its unique split diagonal fixed vector to the pullback of the normalized newform in the cusp basis, using the middle-lattice map. Its additive projections have expansions obtained by retaining exactly the indicated digits. Choose a fixed inducing vector in this abstract representation, with digit-one coefficient one in that basis. Its coefficients and those of its translate by $w$ are roots of unity on their progressions by [the common normalization, §3](R2119-separated-wild-fourier-progressions-and-a-one-sided-heegner-logarithm-bound.md). The construction uses only the finite type. The roots are in the unramified field at $q$, since $q\ge2p-1$ is prime to the projective group order. In detail the digit ratios are eigenvalues of stabilizers and unipotent translations in the monomial basis. The coefficient comparing the two lines is obtained from $w$ and a product of a split diagonal and a unipotent translation carrying the first line to the second, again by the stabilizer character.

Set $r_+=1,\ r_-=p-1$ and on the whole $\lambda$-space put
$$
       F_\pm=\sum_{\substack{m\ge1\\m\equiv r_\pm\bmod p}}
                     u_{\pm,m}\frac{x^{m-r_\pm}}{m}T_m .               \tag{6}
$$
All $T_m$ here are away from the level. They preserve the integral lattice of regular differentials and commute with the frame action. Indeed the rational Hecke endomorphisms on the product of Jacobians extend over the good base by the Néron property, including $T_q$, and one identifies the differentials by the Abel map. The weight projector is integral since $q\nmid |T|$. The series converge integrally: the scalar valuations are $(m-r_\pm)e/p-v_q(m)$, nonnegative by $q\ge2p-1$ and tending to infinity. For $F_+$ all except the first are positive, so $F_+$ is an integral automorphism by the geometric series. This inverts an operator on the whole lattice, not the change of basis to newforms.

At the actual divisor $A$ the logarithms in (5) are the integrals from the cusp, multiplied by $b$, since the weight kills $T[b]$. On the normalized eigenline they equal $b x^{r_\pm}$ times the corresponding eigenvalue of (6). Thus (5) and Hecke diagonalization in characteristic zero give
$$
       \mathcal L_D(w\omega)
          =x^{p-2}\mathcal L_D(F_-F_+^{-1}\omega)
$$
on **every** vector in the $\lambda$-space. All operators on the right are integral apart from the displayed scalar which itself has positive valuation. This avoids any denominator from congruences among distinct systems.

## 4. The coefficient in the ramified basis

For $1\le j<p$ write
$$
         \Lambda_j(\omega)=\sum_{a\ge0}
                       \frac{q^a}{j+pa}L_{j+pa}(\omega).
$$
Use the lifted CM component, restricting the differential to it. These functionals are integral on the integral lattice by the valuation of the denominators. On the $s$-space of pullback character $\alpha^j$ one has
$$
                       \mathcal L_D(\omega)=\varpi_0^j\Lambda_j(\omega).
$$
Indeed apply the series calculation of §4 of the shallow principal-parts theorem to $(s-1)D$. The left pairing gains the factor $\alpha^j-1$, while the ramified expansion at index $i$ has factor $\alpha^i-1$. Equating coefficients over $W$ in the independent ramified powers, or using inertia on the pairing for $D$ itself, shows that $\Lambda_i$ kills the other weights. More explicitly the cusp average can be chosen inertia-invariant since $q\ne p$, and inertia acts on the logarithm of $D$ by $s$. The weight assertion follows by uniqueness of the expansion. In particular $\Lambda_j$ is also zero on nontrivial $T[b]$-weights by (4).

Substitution gives the promised identity
$$
 \Lambda_{p-d}(w\omega)
       =q^{k_q}\delta^{p-2}\Lambda_d(F_-F_+^{-1}\omega),\qquad
                 \lambda(s)=\alpha^d,\quad \lambda|_{T[b]}=1.           \tag{7}
$$
Indeed $(p-2)e+d-(p-d)=pk_q$. Pullback by $w$ exchanges each pair of weight lattices, and all $T$-projectors are integral. Restriction from the two components to the CM component is surjective on integral differentials by extension by zero. This proves (1).

Finally for $a\ge2$ one has $j+pa<q^a$, so $q^a/(j+pa)$ vanishes modulo $q$. For $a=1$ the only exception is $q=2p-1,\ j=p-1$. Thus reduction gives (2) by the principal-parts duality, or (3) by the Cartier calculation of the shallow theorem. The use of a single direction in (1) is important: the opposite direction is not asserted to vanish.
