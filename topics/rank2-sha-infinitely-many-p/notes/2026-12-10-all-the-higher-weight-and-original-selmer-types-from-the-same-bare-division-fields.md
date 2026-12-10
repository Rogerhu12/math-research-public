# Original and higher-weight Selmer types from the very same bare division fields

**Proved.** In the notation of the [simultaneous depth theorem](2026-12-10-one-fixed-level-higher-weight-form-realizing-whole-usual-selmer-groups-at-arbitrary-simultaneous-depths.md) choose $E=C=E_{225}$ and an allowed study prime $p$. Write $\psi$ for the marked CM character into $O^\times$, $O$ the completed CM integers, and take $n=0$ or any positive $n$ divisible by $L$ and $r_p=p-\chi_K(p)$. For $b\ge1$ set
$$
  M_b=K(E[p^b]),\quad G_b=\operatorname{Gal}(M_b/K),\quad
  \beta_n=\psi(\psi/\psi^c)^n,\quad
  J_b(n)=(O/p^b)\otimes_{\mathbf Z_p[G_b],\,\beta_n}
                    (\operatorname{Cl}(M_b)\otimes\mathbf Z_p).
$$
Use the full rational $p^b$-division group even in the split case. All weights use the **same field, same ordinary class group and same tame projector**. Denote the elementary exponents in decreasing order by $\ell_i(b,n)$, padded by zeros. Put $\mathcal B_0=\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$ and $\mathcal B_n=B_{C,n,p}$ for $n>0$. For every $b$, including $b>1+v_p(n)$,
$$
        \mathcal B_n[p^b]\simeq
            \bigoplus_{i\ge1}(\mathbf Z/p^{\ell_{2i-1}(b,n)})^2.       \tag{1}
$$
Thus in the higher-weight case these exponents stabilize to those in the [single global presentation](2026-12-10-all-elementary-divisors-of-the-higher-weight-groups-from-one-global-matrix-at-either-reduction-type.md) at the odd positions.

The norms for $d\ge b$ identify $J_d(n)/p^b J_d(n)=J_b(n)$. Moreover $J_b(n)=J_b(0)$ via the identity on the class group when $b\le1+v_p(n)$, while (1) also recovers the difference beyond that range. In particular no class field attached to an auxiliary Hecke character at a new conductor is required.

## Descent at the finite coefficient

After scalar extension to $O$, the representation over $\mathbf Q$ is induced from $\beta_n$ over $K$. This holds integrally by the lattice computation in the simultaneous depth proof; at an inert prime extension to $O$ here means the unramified splitting of the induction, not a doubling of elementary exponents. Restriction followed by the projection to $\beta_n$ identifies finite-coefficient cohomology over $\mathbf Q$ after this scalar extension with cohomology over $K$ in the one-dimensional coefficient $U_b=(O/p^b)(\beta_n)$. It identifies zero local conditions above $p$ on both sides by local Shapiro. At good primes away from the levels the unramified condition is preserved by this identification: the quadratic extension is unramified there and one uses inertia restriction or local Shapiro on the unramified quotient. At primes over $2,3,5$ all local $H^1$ groups in use vanish, first at exponent one as for the original curve and then by filtration.

For $d\ge b$ the action on $U_b$ factors through the abelian $G_d$. Some element has scalar different from one modulo $p$ since the residual character is that of the original line. By the central-element argument all higher cohomology of $G_d$ on $U_b$ vanishes. Hence restriction gives
$$
       H^1(K,U_b)=\operatorname{Hom}_{G_d}(G_{M_d}^{\rm ab},U_b).
$$

At **each** prime above $p$ the appropriate decomposition group contains an element acting by a scalar not congruent to one. At the connected place this follows from inertia. At the second split place use a lift of Frobenius, since the residual action there is the nonanomalous étale character. This argument allows the higher-weight character itself to ramify also at that second place. It follows that local restriction is injective at each such prime. A map factoring through the class group is zero locally there: the ideal class of a prime above that place is fixed by its decomposition group, so equivariance kills its image. Conversely a zero local restriction is unramified. At the other good primes $M_d/K$ is unramified, so unramifiedness is equivalent before and after restriction. At old bad primes the descended class vanishes locally as observed above, which also kills its restriction. Thus class field theory identifies the strict subgroup exactly with
$$
 \operatorname{Hom}_{G_d}(\operatorname{Cl}(M_d),U_b)
          =\operatorname{Hom}_{O/p^b}(J_d(n)/p^b J_d(n),O/p^b).
$$
This checks in particular the primes above $p$ without inverting any of their classes in the definition. Norms are dual to restriction of class field characters; all these duals identify with the same strict group. Finite duality gives the norm assertion. At $b\le1+v_p(n)$ the scalar congruence in the simultaneous theorem is an identity on this tensor product.

## Recovery

There is no global or $p$-local residual invariant. Thus the finite zero-localization subgroup is the kernel of localization in $\mathcal B_n[p^b]$ after extending scalars. The finite condition at the rational study prime is free of rank one over $\mathbf Z/p^b$, for $n=0$ by Kummer theory and for positive $n$ by propagation of the saturated central finite line. Hence the quotient by the strict subgroup is cyclic also after scalar extension. The elementary exponents of the full group occur in equal pairs by parity and Cassels–Tate at zero and Flach at positive weights. Interlacing as in the [bare odd-position theorem](2026-12-10-the-complete-usual-sha-at-every-exponent-in-the-odd-smith-positions-of-the-bare-division-class-groups.md) now proves (1).

For instance, at any depth $b$, varying $n$ over multiples of $Lr_p$ with $p\nmid L$ makes $\beta_n$ traverse all characters $\psi\langle\psi/\psi^c\rangle^u$ modulo $p^b$ for $u\in\mathbf Z_p$. Indeed choose $n\equiv u\bmod p^{b-1}$ by the Chinese remainder theorem. Any such weight may be positive. All the corresponding odd-position data can therefore be computed in a *single* truncated group ring on the original class group. At $u=0$ discarding the first pair is precisely recovery of the entire original $\mathrm{Sha}[p^b]$. This simultaneous statement does not give a horizontal bound for the third exponent.
