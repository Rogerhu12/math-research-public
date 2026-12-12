# Prime-to-$p$ isogenies and the zero-digit symbols

Let $p>37$ and use the supersingular functions $F_a$ of [the theorem on CM vectors](R2119-a-supersingular-symbol-annihilating-every-inert-cm-orbit.md), including its extension to geometric supersingular invariants. Write $\mathscr S$ for those invariants, $B_\ell$ for the Brandt action on $\mathbf F_p[\mathscr S]$ by summing over cyclic subgroups of order $\ell$, and
$$
 F([x])=\Phi(P_x),\qquad P_x(X,Y)=\sum_{a+b=p+1}F_a(x)X^aY^b,
$$
where $a,b\ge4$ are even. Here $\Phi$ is the determinant transform into restricted even period polynomials of weight $p-1$. As in [the explicit nonsplit injection](R2119-a-corrected-shallow-symbol-on-the-original-nonsplit-normalizer-curve.md) write
$$
     J:H^1_{\rm par}(\mathrm{SL}_2(\mathbf Z),V_{p-3})^+
                  \longrightarrow H^1_{\rm par}(\Gamma_N,\mathbf F_p)^- .
$$
We identify the period polynomials with the source of $J$.

**Theorem (proved).** For distinct primes $n,\ell>5$ different from $p$, put $D_n=(n+1)-B_n$. Then
$$
           \boxed{\quad T_\ell^N J F D_n=J F D_n B_\ell .\quad}       \tag{1}
$$
In particular the source Hecke action on the period polynomials in this identity is $\ell T_\ell^{p-1}$ by the nonsplit injection theorem. The equality does not require any multiplicity-one statement for a residual Hecke module.

**Consequence (proved).** The map $F$ is identically zero. In particular on every rational good supersingular lift the first-level Hilbert symbols of all coordinate-difference ratios vanish, with no global hypothesis. This also holds on the quadratic-twist branch. We prove the consequence in §5.

## 1. The integral cocycle and specialization at independent labels

We use R. Sharifi and A. Venkatesh, [*Eisenstein cocycles in motivic cohomology*](https://doi.org/10.1112/S0010437X24007322), Compositio Math. **160** (2024), 2407–2479, abbreviated SV, with numbering as in [arXiv:2011.07241v2](https://arxiv.org/pdf/2011.07241v2). We use their big cocycle over $\mathbf Z[1/30]$ before any division by a level or by a smoothing operator.

Take the universal curve $\mathcal E$ over $Y=Y_1(p)_{\mathbf Q}$. Matrices act on pairs of points by right multiplication on the row $(P,Q)$, hence act on functions by pullback on the left. By SV §§6.3–6.4, (6.9), (6.11), (6.15) and Theorem 6.4.1, there is a cocycle $\Theta_n$ with coefficients in the second $K$-group of the function field of $\mathcal E^2$ with $30$ inverted. It vanishes on the lower unipotent subgroup. At
$S=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ its value is
$$
       \{\theta(P),\theta(Q)\}-
             \operatorname{Nm}\{\theta'_C(P),\theta'_C(Q)\}.         \tag{2}
$$
Here the norm is from the finite étale cover choosing a cyclic subgroup $C$ of order $n$. On each fibre the functions have divisors
$$
    \operatorname{div}\theta=n^2[O]-[E[n]],\qquad
    \operatorname{div}\theta'_C=n[C]-[E[n]] .
$$
Brackets on a finite group denote the sum of all its points. These functions in the multiplicative groups with $30$ inverted are fixed by the trace under $[m]$ for $(m,n)=1$. The formula at $S$ follows also from the one-edge formula in SV (6.18) and invariance of the functions under negation. A simultaneous change of the convention for the basic edge only introduces a common sign.

By SV Theorem 6.5.5 the class of this cocycle satisfies
$$
                       T_\ell\,\Theta_n=T'_\ell\,\Theta_n .          \tag{3}
$$
Here the left operator is the matrix action of SV (3.5)–(3.6). The right operator is the finite étale pullback and transfer of SV (6.19)–(6.21), summing over cyclic $\ell$-isogenies and carrying both points and the auxiliary point of level $p$ to their images. Restrict to $\Gamma=\mathrm{SL}_2(\mathbf Z)$. The positive determinant representatives of (3.6) are also representatives for this group, so (3) restricts with these same formulas.

We justify the specialization of (3) that we need. It is at all ordered bases of $E[p]$ on a fibre. First work on the generic fibre $E$ over $\mathbf Q(Y)$, and use the finite $\Gamma$-stable set $\mathscr Z\subset E^2$ of the independent $p$-torsion pairs. Every matrix with determinant prime to $p$ preserves this set. By the edge formula in SV (6.18) the cocycle values are regular there, since a nonzero linear combination of an independent pair modulo $p$ does not meet $E[n]$. Equivalently use the two generators $S$ and the lower unipotent and (2). Both cochains in (3) are regular there for the same reason, using that a prime-to-$p$ isogeny carries an independent pair to one, and finite étale transfer commutes with pullback.

For the possible coboundary in (3), use the residue argument of SV Lemma 7.1.1 with $\mathscr Z$ in place of the section. If $(\gamma-1)b$ is regular at $\mathscr Z$ for all $\gamma\in\Gamma$, the irreducible divisors meeting $\mathscr Z$ with nonzero residue of $b$ form a finite $\Gamma$-stable set. Indeed the residues along such divisors commute with pullback and have finite support. There is no such orbit of divisors on $E^2$. One can see this after passage to the geometric fibre. A curve stable under powers of both elementary shears would, if its first projection is nonconstant, have infinitely many points in its generic first fibre by translating the second coordinate by multiples of the generic first point, which is nontorsion. A vertical curve cannot be stable under a nontrivial power of the opposite shear. A finite orbit over the ground field would also give a finite orbit of geometric components. By the weight-two residue exact sequence, as in SV §7.1.1, $b$ is therefore in $H^2(U,\mathbf Z[1/30](2))$ for some open neighbourhood $U$ of $\mathscr Z$ and can be pulled back at all these points. This proves the specialized equality in cohomology, including its coboundary. Only the generic fibre is needed here.

For an arbitrary $x\in\mathscr S$ take a good short lift $E$ over $W=W(\mathbf F_{p^2})$ of a model with $p^2$-Frobenius $[-p]$, choosing $j(E)$ transcendental over $\mathbf Q$. Such a choice is possible in every disk by varying a short coefficient, since the discriminant stays a unit and the invariant can be made nonconstant. This choice is permitted by the trace invariance of the supersingular functions. With
$$
      k=\mathbf F_{p^2},\qquad e=p^2-1,\qquad
      L=\operatorname{Frac}(W)(\lambda),\qquad \lambda^e=p ,
$$
the curve over $L$ with a chosen nonzero $p$-torsion point gives a point over the generic point of $Y$. All the independent pairs are rational over $L$. Every cyclic subgroup of order prime to $p$ is defined over $\operatorname{Frac}(W)$, because it is so on the good special fibre by the scalar Frobenius and the torsion is finite étale. Thus both the norm in (2) and the geometric operator in (3) become ordinary sums, with no extension factor. These specializations can be performed in motivic cohomology with the indicated coefficients and then in $K_2$ of fields. Reducing modulo $p$ and taking a local Hilbert exponent is valid since $p>37$ and the Hilbert symbol kills Steinberg relations.

The auxiliary point of $Y_1(p)$ has no effect on the resulting functions in (2). Indeed two choices give the same divisors for $\theta$ and $\theta'_C$, so the ratios are constants on the fibre. They are fixed by the trace under $[2]$ since $n>5$. On a constant this trace acts by fourth power, so the ratios are killed by $3$ and disappear. This also shows that the functions evaluated in (2) are equivariant for inertia on the labels, even though the auxiliary point used to define the specialization is not fixed by inertia.

## 2. Relations on Kummer components

Use additive notation for $\mathcal L=L^\times/L^{\times p}$ and extend scalars from $\mathbf F_p$ to $k$. Let $P_v$ be the formal label in $E[p]$ with $t(P_v)/\lambda\equiv v\bmod\lambda$ for $v\in k$, $t=-X/y$. The inertia automorphism taking $\lambda$ to $[u]\lambda$ sends $P_v$ to $P_{uv}$. Write $t_m,t'_{C,m}$ for the components of $\theta(P_1),\theta'_C(P_1)$ on which this automorphism acts by $u^m$, with $m$ modulo $e$. Their values at $P_v$ are then $v^m t_m,v^m t'_{C,m}$ for nonzero $v$, and only even exponents occur. For every quotient $\phi_C:E\to E_C=E/C$ take a normalized short equation with $\phi_C^*\omega_C=\omega$. The label of $\phi_C(P_v)$ is $v$. This follows from its first-degree term in the formal parameters.

For $m$ even outside $0,2,2p,p+1$ let $g_m=g_m(E)$ be the element of the $m$th component of $\mathcal L\otimes k$ on which the coordinate ratios have the following readings:
$$
   \operatorname{pr}_m\left(
        \frac{X(P_v)-X(P_w)}{X(P_r)-X(P_t)}\right)=I_m\,g_m,\quad
   I_m=B_m(v,w)-B_m(r,t),\qquad
   B_m(v,w)=(v+w)^m+(v-w)^m-2v^m-2w^m .                              \tag{4}
$$
The labels in each difference are nonzero and distinct up to sign. To recall the justification, a product with zero integral formal vector
$[v+w]+[v-w]-2[v]-2[w]-([r+t]+[r-t]-2[r]-2[t])$ summed with its multiplicities is a root of unity by the division-polynomial identity of [the zero-digit calculation](R2119-both-zero-digit-coordinates-and-the-divided-hurwitz-slope.md). Roots have only cyclotomic component modulo $p$th powers. The lattice of formal ratios over $\mathbf Z_p$ therefore gives a map to each indicated component. Its projection to the $m$th character over $W$ is the full rank-one lattice. Indeed for $0<m<e$ outside the exceptional exponents the digit sum is at least four. One of $2,p+1,2p$ is strictly below $m$ and digitwise bounded by it. The associated coefficient in $B_m(1,Z)$ is nonzero by Lucas' theorem. Its degree at most $m-2$ is less than the number $q-3$ of admissible labels, $q=p^2$. Translate a nonzero pair by a common scalar with $m$th power different from one to obtain a unit $I_m$. This proves (4). Put $g_{C,m}=g_m(E_C)$.

We claim
$$
 \begin{split}
 t_m&=(n^2-n^m)g_m,\\
 t'_{C,m}&=n g_{C,m}-n^m g_m,\\
 \sum_C g_{C,m}&=(n+n^m)g_m .
 \end{split}                                                        \tag{5}
$$
Here the sums run over the $n+1$ subgroups of order $n$. For an isogeny $\phi$ of odd degree $d$ with kernel $H$, let $\psi_\phi$ have divisor $[H]-d[O]$. This is principal because the sum of the elements of $H$ is zero, and a function over the base exists by normalization at $O$. The identity
$$
 \frac{\psi_\phi(P+Q)\psi_\phi(P-Q)}
      {\psi_\phi(P)^2\psi_\phi(Q)^2}
        =\mathrm{const}\cdot
                \frac{X_\phi(\phi P)-X_\phi(\phi Q)}
                     {(X(P)-X(Q))^d}
$$
follows by comparing divisors on $E^2$, using the diagonal and antidiagonal for the coordinate difference. Take the ratio between two ordered pairs to remove the constant. By (4) and the existence of a unit $I_m$, the $m$th component of $\psi_\phi(P_1)$ is $g_{C,m}-n g_m$ for the normalized quotient $\phi_C$, and $n^m g_m-n^2 g_m$ for $[n]$. One can choose each $\psi_\phi$ over $\operatorname{Frac}(W)$, so the values at other nonzero labels scale by $v^m$.

Up to constants $\theta=\psi_{[n]}^{-1}$ and $\theta'_C=\psi_{\phi_C}^n/\psi_{[n]}$. Such constants are inertia invariant modulo $p$th powers by §1 and hence irrelevant to these components. This proves the first two formulas. Since $\sum_C [C]=[E[n]]+n[O]$, one has $\prod_C\theta'_C=\theta$ up to a constant by divisors. This proves the last formula. No division by $n^2-n^m$ is involved.

## 3. Computing the specialized basic edge

Use a single $\zeta_p\in L$ to measure all Hilbert exponents and put
$$
       \Gamma_0=\overline{(\zeta_p-1)/\lambda^{p+1}}\in k^\times,\qquad
                 \Gamma_0^p=-\Gamma_0.
$$
Let $c_E$ be the specialized cocycle after taking the Hilbert exponent, with values in functions on independent pairs $(v,w)$ of $k$ over $\mathbf F_p$. Its basic edge is (2) in these coordinates. The pairing $\langle\ ,\,\rangle$ on $\mathcal L$ is extended $k$-bilinearly. It pairs only $m$ with $l=p+1-m\bmod e$ by the action of inertia on $\zeta_p$. Define the set
$$
                   \mathcal X=\{0,p+1,2,2p,p-1,p(p-1)\}.
$$
For even $m\notin\mathcal X$ both $m,l$ satisfy (5). The coefficient of $v^m w^l$ in (2) is
$$
 \begin{split}
 &\langle t_m,t_l\rangle-\sum_C\langle t'_{C,m},t'_{C,l}\rangle\\
 &\qquad=(n^4+n^3)\langle g_m,g_l\rangle
                      -n^2\sum_C\langle g_{C,m},g_{C,l}\rangle .        \tag{6}
 \end{split}
$$
Indeed the mixed terms use the last equality of (5), so the coefficient multiplying $\langle g_m,g_l\rangle$ is
$$
 (n^2-n^m)(n^2-n^l)+n n^l(n+n^m)+n n^m(n+n^l)-(n+1)n^{m+l}.
$$
It simplifies to $n^4+n^3$ since $n^{m+l}=n^2$ in $k$. These coefficient computations use the expansion on all pairs of nonzero labels, followed by restriction to independent pairs.

For a lift $E$ set
$$
  H_E(v,w)=\sum_{m\ {\rm even},\,m\notin\mathcal X}
             \langle g_m,g_{p+1-m}\rangle v^m w^{p+1-m}
$$
with exponents read modulo $e$. Write $\beta_E$ for its Cartier scalar and $x$ for its reduced invariant. With
$$
 \mathfrak d(v,w)=vw^p-v^p w,\qquad
 A_P(v,w)=\frac{P(v,w)-P(v^p,w^p)}{\mathfrak d(v,w)}
$$
one has
$$
 \frac{\Gamma_0^p}{2\beta_E\,\mathfrak d(v,w)}
             \big(H_E(v,w)-H_E(v^p,w^p)\big)= A_{P_x}(v,w)           \tag{7}
$$
up to the common sign for Hilbert reciprocity. To see this, $H_E$ is the pairing of the sums of the indicated components of (4) with formal amplitudes $v^m,w^m$. These choices are simultaneous by the inertia projectors, and descend to $\mathbf F_p$ since the choices at $pm$ are the Frobenius conjugates. The expression with both labels raised to $p$ is the negative of the expression for the coefficientwise Frobenius conjugate lift on the original labels. Indeed the unramified involution fixing $\lambda$ conjugates labels and sends $\zeta_p$ to $\zeta_p^{-1}$. Thus the difference is the sum considered in §4 of the CM vector theorem. All positive digit terms disappear there, and the surviving expression is
$$
                 \operatorname{Tr}_{k/\mathbf F_p}
                         (2\beta_E P_x(v,w)/\Gamma_0^p).
$$
This proves (7). The omitted exceptional exponents are disjoint from all the zero-digit pairs in the definition of $P_x$.

For the terms of (2) with $m\in\mathcal X$, the pair $0,p+1$ contributes a multiple of $v^{p+1}-w^{p+1}$, killed by subtracting the expression on $(v^p,w^p)$. The remaining four terms have the form
$$
        \alpha Z(v,w)+\alpha^p Z(v,w)^p,\qquad
                 Z=X^2Y^{p-1}-X^{p-1}Y^2 .
$$
Indeed this follows by alternation and descent of the pairing from $k$ to $\mathbf F_p$. Subtracting the Frobenius-transformed labels and dividing as in (7) therefore gives a scalar in $\mathbf F_p$ times $A_Z$. This is the only additional type of term we need to keep.

## 4. The normalization and the two Hecke actions

Let
$$
     \Omega=(\mathbf P^1(k)\setminus\mathbf P^1(\mathbf F_p))/
                                     \langle\mathrm{Frob}\rangle,\qquad
                 M=\operatorname{Map}(\Omega,\mathbf F_p).
$$
For functions on independent pairs use the projector
$$
       (\mathcal P f)(v,w)=
       \frac1e \sum_{u\in k^\times} u^{-(p+1)}f(uv,uw).
$$
Its coefficients are in $\mathbf F_p$. Define
$$
    \mathcal L_E f(v,w)=
    \frac{\Gamma_0^p}{2\beta_E\mathfrak d(v,w)}
              \big(\mathcal P f(v,w)-\mathcal P f(v^p,w^p)\big) .
$$
This is a map into $M$. The numerator difference scales by the norm and changes sign under simultaneous Frobenius, just as the denominator $\mathfrak d$ does. The scalar $\Gamma_0^p/\mathfrak d(v,w)$ belongs to $\mathbf F_p$. The projector is redundant for the values in (2), because inertia equivariance of the Hilbert pairing scales them by the norm, but permits this operation also on the unknown coboundary from §1.

Conjugate matrices in the source by $g\mapsto S^{-1}gS$, and use
$$
                  z_E(g)=\mathcal L_E c_E(S^{-1}gS).
$$
The original row action now acts on column labels by
$(S^{-1}gS)^t=\operatorname{adj}(g)$, and on $M$ use the left action $g\cdot f=f\circ g^{-1}$. Thus for every integral $g$ of determinant prime to $p$,
$$
       \mathcal L_E\big((S^{-1}gS)^* f\big)
                         =\det(g)\,g\cdot\mathcal L_E f .            \tag{8}
$$
This follows since $\mathfrak d$ is multiplied by $\det(g)$ under $\operatorname{adj}(g)$ and the latter acts projectively by $g^{-1}$. In particular $z_E$ is a cocycle on $\Gamma$ with coefficients in $M$. It is normalized at $T=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ since $S^{-1}TS$ is lower unipotent. Its value at $S$ by (6)–(7) is
$$
   z_E(S)= n^3 A_{P_{D_n[x]}}+\rho_E A_Z,\qquad \rho_E\in\mathbf F_p, \tag{9}
$$
up to the same common sign. Here extend $P_x$ linearly on supersingular classes. Indeed the normalized quotient at $C$ has Cartier scalar $\beta_{E_C}=n\beta_E$. Thus each term with coefficient $-n^2$ in (6) acquires a further factor $n$ in passing to (9).

Pass to $M/\mathbf F_p$ by removing the constants. In the finite-group embedding of the explicit nonsplit injection theorem, $[A_P]$ is the image of $\Phi(P)$, including for $P=Z$ where
$$
                             \Phi(Z)=X^{p-3}-Y^{p-3}.
$$
This last polynomial is the value of a boundary symbol at the basic edge. Because $z_E(T)=0$ and $S,T$ generate $\Gamma$, (9) identifies the class of $z_E$ modulo constants with the image of $n^3 F D_n[x]$. By that theorem $M\to M/\mathbf F_p$ induces an isomorphism on parabolic cohomology, so the class of $z_E$ in $M$, followed by Shapiro, is
$$
                              n^3 J F D_n[x].                        \tag{10}
$$
In particular a constant Dickson defect or its choice of correction does not survive this calculation.

It remains to compare the operators on (10). By (8), the matrix operator of (3) gives $\ell$ times the usual Hecke operator on $H^1_{\rm par}(\Gamma,M)$. Here are details of the coset conventions. After conjugating the matrices in SV (3.5), write $\gamma g_j=g_{\sigma(j)}\gamma_j$ with $g_j$ the right coset representatives of determinant $\ell$. The formula is $\sum_j g_{\sigma(j)}^* c(\gamma_j)$ before (8), hence $\ell\sum_j g_{\sigma(j)}\cdot z(\gamma_j)$ afterwards. Set $h_j=\operatorname{adj}(g_j)$, so $h_{\sigma(j)}\gamma=\gamma_j h_j$ and the $h_j$ are left coset representatives. On $M$, $g_j$ acts as $h_j^{-1}$ since scalars act trivially. For a modular symbol $m$ giving $z$, the Hecke symbol $\sum_i h_i^{-1}\cdot m(h_i D)$ evaluated on $D=[\infty,\gamma\infty]$ gives $\sum_j g_{\sigma(j)}\cdot z(\gamma_j)$ up to a coboundary. Indeed split the path from $h_{\sigma(j)}\infty$ to $\gamma_j h_j\infty$ at $\infty$ and $\gamma_j\infty$. The remaining terms give the coboundary of $\sum_i h_i^{-1}\cdot m([\infty,h_i\infty])$. This is the action corresponding to $T_\ell^N$ by the nonsplit injection theorem.

On the geometric side of (3) each normalized cyclic $\ell$-isogeny $\phi:E\to E'$ preserves the two formal labels. The reduced invariant of $E'$ contributes once to $B_\ell[x]$ and $\beta_{E'}=\ell\beta_E$. The auxiliary point is carried along, which does not affect §2 or the calculation (9). The same chosen $\zeta_p$ measures exponents on every quotient. Thus applying $\mathcal L_E$ to this side gives $\ell\sum_\phi z_{E'}$, since $\mathcal L_E=\ell\mathcal L_{E'}$. The transcendental invariant condition is preserved by isogeny. Comparing the two sides by (10) and cancelling the common nonzero $\ell n^3$ proves (1).



## 5. Automatic vanishing

Apply [the disjoint Hecke support theorem](R2119-disjoint-hecke-support-of-the-shallow-symbol-and-the-supersingular-module.md) to (1). Its degree hypothesis was proved there for this very map from the inert CM trace relations. Thus $F=0$ on the full geometric supersingular module. The determinant transform is injective on the indicated restricted polynomials by [the explicit period polynomial calculation](R2119-the-exact-parabolic-symbol-of-the-shallow-hilbert-determinants.md). It follows that
$$
                  F_a(x)=0\qquad(x\in\mathscr S,\ 4\le a\le p-3,\ a\ \mathrm{even}).
$$
By the trace and lift calculation, on a rational good supersingular lift the original determinants are $\beta_E F_a(x)$, so all of them vanish. By [the complete local symbol theorem](R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks.md) the entire first-level ordered pairing between ratios of coordinate differences is trivial. A quadratic twist preserves the ratios and the torsion-coordinate identification up to common sign, as in that theorem.

For nonrational geometric invariants we have asserted vanishing of the normalized trace. The argument does not require vanishing of the individual untraced elements there. Nor does it assert vanishing of higher-level pairings in the point fields. In the rational good branch the first-level necessary condition obtained from global reciprocity on these pairs imposes no restriction on the special fibre or lift.
