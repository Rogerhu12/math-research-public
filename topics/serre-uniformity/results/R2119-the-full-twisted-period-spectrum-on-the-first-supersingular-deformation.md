# The first supersingular deformation has the full twisted cuspidal spectrum

**Theorem (proved).** Let $p>37$, $k=\mathbf F_{p^2}$, and use models with $p^2$-Frobenius $[-p]$ as in [the CM orbit theorem](R2119-a-supersingular-symbol-annihilating-every-inert-cm-orbit.md). Work over $k$, allowing scalar extension. At each supersingular invariant take good lifts of the marked special curve to $W_2(k)$, up to isomorphism inducing the given identification on the special fibre. Let $J_1$ consist of functions affine-linear on each of these deformation spaces and invariant under changes of marking, and $J_0$ of functions constant on each space. Act by $B_\ell$ on functions by summing values on the lifted quotients by subgroups of order $\ell$ for $\ell\ne p$. Then
$$
  (J_1/J_0,B_\ell)\ \simeq\ (S_{p+3},\ell^{-1}T_\ell^{p+3})
                  \ \simeq\ (S_{p-1},\ell T_\ell^{p-1}) .           \tag{1}
$$
Here the cusp spaces have level one and coefficients in $k$. In particular every simple Hecke system on the twisted parabolic symbol space of [the disjointness theorem](R2119-disjoint-hecke-support-of-the-shallow-symbol-and-the-supersingular-module.md) occurs on this first deformation quotient. That theorem separated these systems from $J_0$. No semisimplicity in characteristic $p$ is assumed in (1).

## 1. Tangent and Hecke normalizations

The deformation space is a torsor for the tangent line
$$
             \operatorname{Hom}(\mathrm{Fil}^1,H^1_{\rm dR}/\mathrm{Fil}^1)
$$
using $pW_2(k)\simeq k$ by division by $p$. This is the Hodge filtration description for a square-zero divided-power thickening (Grothendieck–Messing deformation theory and Serre–Tate, as in [the good lift calculation, §3](R2119-odd-class-cm-points-approximate-every-good-supersingular-lift.md)). Pick an origin and a differential $\omega$ with de Rham complement $\eta$ satisfying $\langle\omega,\eta\rangle=1$. A change of filtration is the line spanned by a lift of $\omega$ generating the original line plus $p t$ times a lift of $\eta$. A change of origin affects only the affine constant. Write $a(E,\omega)$ for the coefficient of $t$.

For a prime-to-$p$ isogeny $\phi$ of degree $\ell$ with $\phi^*\omega'=u\omega$, the cup product gives
$$
       \phi^*\eta'=v\omega+(\ell/u)\eta .
$$
The change in the target filtration pulls back to the change in the source filtration since the étale kernel lifts uniquely. Thus the tangent parameters satisfy $t'=u^2t/\ell$. In particular $a(E,u\omega)=u^{-2}a(E,\omega)$. Conversely any family of coefficients having this weight rule comes from affine functions: choose origins, then average over automorphisms on each model. Their orders are prime to $p$ and the coefficients are unchanged by the averaging. It follows that the quotient is the space of supersingular functions of weight two. The extra automorphisms at supersingular $0,1728$ force zero there, and each of the other $\lfloor p/12\rfloor$ invariants permits one independent value.

Write $A$ for the Hasse invariant and $\beta_E$ for the nonzero Cartier coefficient of weight $p+1$ in the CM orbit theorem. Send $g\in S_{p+3}$ to $a(E,\omega)=g(E,\omega)/\beta_E$. Vanishing of the evaluations implies $A\mid g$ by simplicity of the Hasse zeros. Its quotient is cuspidal of weight four, hence zero. The dimensions agree by counting monomials in the level-one weight-four and weight-six generators after removing a discriminant factor. For the normalized quotients $\phi_C:E\to E/C$ with $u=1$, the tangent map multiplies by $1/\ell$ and $\beta_{E/C}=\ell\beta_E$. Consequently
$$
         (B_\ell a)(E,\omega)=\ell^{-1}\sum_C g(E/C,\omega_C)/\beta_{E/C}
                     =\ell^{-1}(T_\ell^{p+3}g)(E,\omega)/\beta_E .
$$
This proves the first assertion of (1).

## 2. Two derivatives and the change of weight

Use the graded Serre derivative $\partial$ and $\Theta_j$ of the disjointness theorem. There is an explicit isomorphism
$$
 S_{p-1}\longrightarrow S_{p+3},\qquad
 f\longmapsto g_f=A^{-2}\Theta_{2p}\Theta_{p-1} f
                  =\partial^2 f+\frac{E_4}{144}f.                   \tag{2}
$$
Indeed $\Theta_{p-1} f=A\partial f-f\partial A$ and $\Theta_{2p}=A\partial$ in characteristic $p$. The derivation rule gives $A(A\partial^2 f-f\partial^2 A)$. The expansion of $\partial A$ is $E_2/12$, since $A$ has expansion one. The Ramanujan identity for $q\,dE_2/dq$ then gives $\partial^2 A=-AE_4/144$ by the expansion principle in weight $p+3$. This proves (2) and gives the expansion $(q\,d/dq)^2 f$ for $g_f$.

If $g_f=0$, coefficientwise also $\Theta_{p-1}f=0$. Evaluating at the supersingular points, where $\partial A$ is nonzero, gives $A\mid f$. Cuspidality forces $f=0$. The two spaces have equal dimension $\lfloor p/12\rfloor$. Finally the two terms of the Hecke formula on expansions give
$$
                     T_\ell^{p+3}g_f=\ell^2g_{T_\ell^{p-1} f}.
$$
This proves (1). The assertion about the period systems follows from the integral reduction and characteristic-zero period comparison in the disjointness theorem. It does not identify the two integral Hecke lattices of forms and symbols.

## 3. A next coefficient of the original determinants

For the rational good disk, let $\mathcal H_a(t)=G_b(t)D_a(t)-G_a(t)D_b(t)$ be the actual polynomial of [the rational lifting calculation](R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk.md), using its $p$-scaled change $(A_0,B_0)\mapsto(A_0+6pB_0t,B_0-4pA_0^2t/3)$ of short coefficients. Use $\mathcal D=6B_0\partial_{A_0}-4A_0^2\partial_{B_0}/3$ in these coordinates. There $\mathcal H_a$ has integral coefficients, and its reduction is
$$
        \mathcal H_a(0)+\Psi_a(t-t^p),\qquad
        \Psi_a=G_a\mathcal D G_b/b-G_b\mathcal D G_a/a\bmod p .
$$
By [automatic vanishing](R2119-the-isogeny-identity-and-automatic-vanishing-of-the-entire-shallow-hilbert-test.md) the constant reduces to zero on every such disk. Thus for $z\in\mathbf Z_p$,
$$
        \frac{\mathcal H_a(pz)}p-\frac{\mathcal H_a(0)}p
                                     \equiv \Psi_a z\pmod p.
$$
Only the linear coefficient contributes, by integrality. This is an actual variation of the divided expression on a deeper disk. No necessity of $\mathcal H_a/p\equiv0$ for a global source follows from the first-level Hilbert symbols, and no nonzero realization of (1) by higher-level symbols is assumed.
