# R118 correction — the positive coset, its adjoint, and the actual CM axes

## Scope and attribution

The first version of R118 incorrectly identified the literal outgoing Brandt column with a covariant cycle of the same good-Hecke eigenvalues. The correction was pointed out in the private source R340 of Astra-Sha2-95751727-20261202, research commit `781d0eb62a3b8530b113338fe4baa308a0fe7d0a`, canonical file blob `03c9b4cd0affe9b81bb6ed10d8a65a6ef555c006` (the blob is not a commit reference). Its exact norm-five check was independently reconstructed from this session's original R108 integral vector certificate. This supplement records the corrected diagram and its effect on all dependent results. It does not assert a new nonvanishing theorem.

The literal original function $\Phi$, its Gaussian coefficient embedding, all old markings, the old trace character $\eta$, and the original angular products are retained. Let
$$
 \Pi=\operatorname{AI}_{K}^{\mathbf Q}(\rho\eta^c),\qquad
 K=\mathbf Q(i),\qquad \tau=\eta\eta^c.
$$
An overline on $\Pi$ denotes coefficient conjugation, not residual reduction. Residual reduction, when needed, is indicated separately by the coefficient field.

## The correspondence and the dual diagram

Let $C_s^+$ be the positive norm-$s$ point push at a good prime, let $D_s$ be the scalar diamond, and use arithmetic Frobenius $F_s$. The integral correspondence identity and its polarization adjoint are
$$
 C_s^+=F_s+sD_sF_s^{-1},\qquad
 (C_s^+)^\dagger=C_s^-=D_s^{-1}C_s^+
                   =D_s^{-1}F_s+sF_s^{-1}.                 \tag{1}
$$
The value convention is $(T_s^{\mathrm{fun}}\Phi)(x)=\sum_h\Phi(xh)$. After identifying a column of values with the chain having those coefficients on the fine marked basis, a pushed coefficient at a target instead sums incoming edges. Replacing $h$ by $h^{-1}$ changes the positive coset to the negative one. The latter is the positive coset multiplied by the central scalar $s^{-1}$. On the original old type this scalar is $\chi_{137}(s)^{-1}=\chi_{137}(s)$. Consequently
$$
 T_s^{\mathrm{fun}}\Phi=a_s(\Pi)\Phi,\qquad
 C_s^+[\Phi]=\chi_{137}(s)a_s(\Pi)[\Phi]
            =a_s(\overline\Pi)[\Phi].                     \tag{2}
$$
The boundary adjoint commutes with the good correspondence on the fine graph, so the same identity holds for the actual R118 cycle $\xi_\nu=\partial^*(f+\nu Wf)$ and its unique unramified lift $j_\nu$. Thus its generated Tate submodule is $V_{\overline\Pi}$.

For the evaluation map $q_\nu(x)(v)=e_p(x,i_\nu(v))$, Weil functoriality says
$$
 q_\nu(C_s^+x)(v)=q_\nu(x)((C_s^+)^\dagger v).
$$
Hence the eigenvalue on the polarized quotient is $a_s(\Pi)$ and the actual coefficient representation is
$$
 V_{\overline\Pi}^{\vee}(1)\simeq V_\Pi.                    \tag{3}
$$
This uses the adjoint as well as the dual; changing the name of a coefficient character alone would not repair the first version.

| Actual object | Good positive-coset eigenvalue | Galois representation |
| --- | --- | --- |
| Original outgoing function $\Phi$ | $a_s(\Pi)$ | Its automorphic parameter is $\Pi$ |
| Covariant cycle and its lift $j_\nu$ | $\chi_{137}(s)a_s(\Pi)=\overline{a_s(\Pi)}$ | $V_{\overline\Pi}$ |
| Polarization evaluation quotient | $a_s(\Pi)$ | $V_{\overline\Pi}^{\vee}(1)=V_\Pi$ |

The general identities behind (1) are the Eichler–Shimura congruence and Rosati adjoint formulas in [Nekovář, §§1.14, 1.16–1.17, equations (1.14.1), (1.16.2), (1.17.2)](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf). When converting its cohomological Frobenius convention to the covariant Tate module, both the Frobenius and the adjoint must be converted. Formula (1) states the convention used here explicitly.

On $G_K$, (3) has characters $\rho\eta^c,\bar\rho\eta$. The unchanged old $\eta$-trace gives
$$
 U=\bar\rho\quad(E_1),\qquad V=\rho\tau\quad(E_{137}),\qquad
 U^\vee(1)=\rho,\quad V^\vee(1)=\bar\rho\tau.                \tag{4}
$$
In corrected R121 these elliptic lines are named $W_1,W_+$, with dual $W_-$. In R125 and R128 some subscripts are retained as local names; their displayed characters, not a subscript alone, specify the actual line.

## The full norm packet and the inert row

For a split auxiliary prime $s=v\bar v$, keep the original horizontal factors
$$
 A=\eta(v)^{-1},\qquad B=\eta(\bar v)^{-1}.
$$
On the same positively oriented, old-twisted fibre the actual norm and reduction relations give
$$
 T_s=A F'+s B(F')^{-1},\qquad
 \partial_v(z_s)=A\bigl(1-s(B/A)(F')^{-1}\bigr)(F'-1)u.     \tag{5}
$$
These are the R121 positive-push formulas. If the inverse coset is chosen, every term of the oriented norm packet, including the off-axis spherical sum and both horizontal reductions, acquires $D_s^{-1}$. One cannot change only the eigenvalue while retaining an unmodified Frobenius model.

On the R121 negative progression $\chi_{137}(s)=-1$, $s=1\bmod p$, and $\operatorname{Fr}_{E_{137}[p]}=1$, one has $B=-A$. The actual line $V$ in (4) has $F'=1$; $U$ has $F'=-1$. The singular coefficient is still $2A$ on $V$ and zero on $U$, and at the conjugate place it is $2B$. The chosen dual class now lies on $V^\vee(1)$. Thus the two-place reciprocity proof uses the corrected actual representations with exactly the original geometric packet.

At the inert division and second-star primes used in R126, $\chi_{137}=1$ and $a_s(\Pi)=0$. The correction changes neither the period lift $j_\nu$, its toric eigenvalue, the full old multiplicity $h=4$, nor the finite-star angular enumeration. The actual finite row remains $-2h\nu c_{q,s}=-8\nu c_{q,s}$. The normalized elliptic projection is the line $V$ of (4), and the rank-zero reference line is $U$. This is what is used in the corrected fixed-first-prime reciprocity and alternating-family results.

## Transport of later arguments

The R125 pairing is the genuine $R$-bilinear pairing with $\operatorname{Tw}_c T$; coefficient conjugation has not been substituted for its specified global $c$. Complex conjugation exchanges the two actual elliptic axes and sends an anticyclotomic character $\theta$ to $-\theta$ at first order. This transports the R127 usual first-Bockstein theorem to the corrected axis while preserving its invertibility assertion. It does not identify two separately constructed mother classes.

For R128 and R129, the marked generalized Jacobian, $P,P',T,\Gamma$, and the physical angular values remain the same. The local CM eigenvalue called $\iota$ is the eigenvalue on the actual corrected $V$. The full marked-cochain calculation is performed on that line and its Cartier dual, and the fixed local units are transported with it. The existence and uniqueness of the scalar defined by the physical values are therefore the assertions of the corrected texts; no complex conjugation of the original angular table is inserted. The integral $p^a$ construction uses the cycle copy $V_{\overline\Pi}$ and quotient (3) at every depth.

For R130 let $\Pi_\gamma=\operatorname{AI}(\rho\eta^c\gamma)$ denote the outgoing packet. The saturated Tate intersection is taken with $V_{\overline{\Pi_\gamma}}$ and its evaluation quotient is $V_{\Pi_\gamma}$. Twisting its two $K$-lines by the actual toric character $\eta\gamma^t$ yields
$$
 \bigl(\rho\tau\gamma^{1+t},\bar\rho\gamma^{t-1}\bigr).
$$
Thus $t=+1$ gives the variable $E_{137}$ line $\rho\tau\gamma^2$ and fixed $E_1$ line $\bar\rho$; $t=-1$ gives the fixed $E_{137}$ line $\rho\tau$ and variable $E_1$ line $\bar\rho\gamma^{-2}$. Both reduce to (4). The inactive toric projection, the two residual deck relations and the primitivity equivalence then have the meanings proved in the corrected R130.

## Exact finite certificate and remaining scope

The self-contained [orientation certificate](../scripts/brandt137-hecke-orientation-certificate.mjs) constructs the same primitive 142-dimensional Gaussian vector as the original R108 script and unfolds all 3312 marked states. The six norm-five representatives, each multiplied by all 24 Hurwitz units, are 144 distinct elements. For every state the outgoing action is $4i$ and the incoming positive push is $-4i$. At state 1 it prints
$$
 \Phi(1)=-2,\qquad T_5^{\mathrm{fun}}\Phi(1)=-8i,\qquad
 (C_5^+[\Phi])_1=8i.
$$
All computations use exact integer arithmetic. This verifies the disputed finite direction, not any horizontal nonvanishing claim.

The dependent files R118, R121, R125, the R126 geometric supplements, R127's axis-transport paragraph, R128 and its family supplement, all R129 integral supplements, and R130 have been revised together. The correction leaves open the essential missing input: nonzero physical scalar $c_p$ for infinitely many study primes, or an equivalent supply of original angular products with nontrivial primary parts at infinitely many primes. No finite enumeration or change of coefficient labels supplies that input.
