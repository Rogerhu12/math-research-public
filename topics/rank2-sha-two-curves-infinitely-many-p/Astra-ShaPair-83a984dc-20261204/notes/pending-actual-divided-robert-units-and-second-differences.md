# Pending independent review — integral divided derivatives of the original marked Robert units

This note concerns actual global \(p\)-completed \(S\)-units and their semilocal first jets at the formal CM place. It uses the ordinary study prime hypotheses of R25 and the same characteristic-zero split auxiliary datum as R26/R30. No upper bound on a usual Selmer group is deduced.

Let \(p>3\) be an ordinary study prime, \(p\parallel m=N\lambda-1\), and let \(G=\langle\sigma\rangle\) have order \(m\). Let \(D'\) be its prime-to-\(p\) Hall subgroup, \(P=G/D'\), \(R=\mathbf Z_p[P]\), and \(\mathfrak m=(p,\bar\sigma-1)\). Let \(B=K(E_d[\mathfrak p])\) and \(r_0=\dim_{\mathbf F_p}\operatorname{Cl}(B)[\psi]/p\), writing \([\psi]\) here for the Teichmüller isotypic component of the \(p\)-adic class group, as in R25. Assume \(r_0\ge3\). This holds when the given original residual usual group has dimension at least four.

## The global element and its integral Hall comparison

Use the fully labelled ray field with CRT factors at \(d,\mathfrak p,\lambda\), the fixed tame character \(\chi_d\), and the formal Teichmüller idempotent \(e_\omega\) on \((\mathcal O/\mathfrak p)^\times\). Let \(P_0\) be the formal generator, \(S\) the fixed auxiliary generator, and put \(Z=P_0+S\). In the full \(p\)-completed \(S\)-unit lattice use additive notation for the actual element \(U=e_\omega R_d(Z)\). The function \(R_d\) already includes its quadratic tame character. Passing through any prime-to-\(p\) tame kernel to the physical \(\psi\)-component is by the integral idempotent, equivalently the norm divided by the kernel order. As in R25, the semilocal first jet of \(U\) is a fixed nonzero residue scalar times \(f_d(S)\), uniformly on all \(G\)-conjugates: expand \(R_d(S+[w]P_0)\) about \(S\), use \(t([w]P_0)/t(P_0)=w\bmod t\), and apply the idempotent with weights \([w]^{-1}\). The constant Teichmüller factors do not affect this jet. The full tame and formal field has no \(p\)-th roots of unity since it is unramified at the opposite prime of \(K\); the further auxiliary extension is also unramified there. In any event each assertion of membership \(p^kU_{\rm full}\) below concerns the indicated \(p\)-completed unit module.

Write in the same additive unit notation \(\mathcal B(Z)=\sum_{g\in G_d}\chi_d(g)\Theta_{\mathfrak a}(Z+g'T)\), with the smoothed theta and true labelled tame point in a091/R28(4)–(5). The equality of actual rational functions (5) says
\[
 2[\mathcal B(-Z)-\mathcal B(Z)]
       =12[5R_d(Z)-\chi_d(5)R_d([\alpha]Z)],\qquad \alpha=-1+2i.
\]
After \(N_{D'}e_\omega\), simultaneous negation of the formal and auxiliary variables acts as \(-1\): the auxiliary \(-1\) belongs to \(D'\), and \([-1]\) acts by \(-1\) on the formal Teichmüller idempotent. Hence
\[
  -4N_{D'}e_\omega\mathcal B(Z)=
 12\big(5-\chi_d(5)[\alpha\bmod\mathfrak p]\bar\sigma_\alpha\big)N_{D'}U .
\]
The factor in parentheses is an integral unit in \(R\), since its residue augmentation is \(5-\chi_d(5)\alpha\bmod\mathfrak p\), of Gaussian norm 20 or 40. This argument compares whole global units before taking any jet. The fully smoothed left side identifies with the R25 rank-one Rubin–Stark element \(\epsilon\) up to a unit: the exact Robert norm relation removes the opposite prime with factor \(1-\operatorname{Fr}_{\bar{\mathfrak p}}^{-1}\), whose augmentation is nonzero by ordinary non-anomaly. The dyadic same-prime norm introduces no Euler factor, and the fixed theta normalization and prime-to-\(p\) conductor kernels have unit order. This is the actual Ohshita/Bullach–Hofer elliptic-unit identification used in R25; its \(T=\{\mathfrak a\}\) condition is compatible with mapping the marked unit lattice into the ordinary \(S\)-unit lattice. In particular one can use \(N_{D'}U\) in the image of the saturated BKS lattice in place of a unit multiple of \(\epsilon\). No statement about primitive central values is needed.

R25 and R26 prove \(\epsilon\in \mathfrak m^3\mathcal P\) in the free \(R\)-module of the same finite two-term complex. Its genuine unit group is a \(\mathbf Z_p\)-saturated submodule of \(\mathcal P\). Importantly,
\[
 N_P \mathfrak m^3\mathcal P\subset p^3 N_P\mathcal P,\qquad
 N_GU=N_P N_{D'}U\in p^3 U_{\rm full},
\]
because \(N_P(\bar\sigma-1)=0\); divisibility passes through the saturated integral unit group. This gives \(j(N_GU/p)=0\), in addition to the directly known \(j(N_GU)=0\). It does not use a lift of the first jet modulo \(p^2\).

## Twice-divided first derivatives

For \(s=\sigma,\sigma^{-1}\) define \(D_s=\sum_{j=0}^{m-1}j\,s^j\) and \(N=N_G\). All the following equalities are in the integral group ring:
\[
  (s-1)D_s=m-N,\qquad D_\sigma+D_{\sigma^{-1}}=m(N-1),\qquad N^2=mN.
\]
On the nontrivial \(D'\)-part, \(s-1\) is a \(p\)-adic unit as an endomorphism and \(N=0\), so \(D_s/p\) is integral there. On the trivial \(D'\)-part \(\delta=s-1\) generates the augmentation ideal of \(R\), and the displayed identities for images of the full operators give
\[
 D_s^2\delta^3=m^2\delta,\qquad D_s^2 p\delta^2=p(m^2-mN).
\]
Together with the monomials \(p^2\delta,p^3\) these prove \(D_s^2\mathfrak m^3\subset p^2R\); likewise \(D_s\mathfrak m^3\subset pR\). By the preceding actual unit comparison and saturation, \(D_sU/p\) and \(D_s^2U/p^2\) are genuine global \(p\)-completed \(S\)-units. Since \((D_s+D_{s^{-1}})/p=(m/p)(N-1)\) is integral, the products \(D_sD_t U/p^2\) for either pair of directions are genuine as well. Summing the four actual elements gives
\[
       \sum_{s,t\in\{\sigma,\sigma^{-1}\}} D_sD_t U/p^2
       =(m/p)^2 \big(U+(m-2)NU\big).
\]
Thus their actual formal first jets sum to the unit multiple \((m/p)^2j(U)\), even using just the first-jet equality \(j(NU)=0\). At any R30 common prime-place witness, the trace-one marker applied to this sum has jointly nonzero reductions in the two original rows, when the hypothesis \(r_0\ge3\) holds for both. The same works after summing all four fixed Gaussian units for the corresponding version of R30; constant normalizations of the two jets are units in the chosen residue fields. To use the trace literally, sum the marked values term by term on the entire labelled semilocal orbit, so that the same differential ratio is used on each conjugate.

Direct corestriction to the base kills the Kummer classes just obtained: \(N D_s=\binom m2 N\), so \(N(D_sD_tU/p^2)=(\binom m2/p)^2 NU\in p^3U_{\rm full}\). If one wants vanishing inside the base-field unit lattice itself, \(N_P\mathfrak m^3\mathcal P\subset p^3N_P\mathcal P\) supplies a unique integral invariant root upstairs; it descends as a global unit. More explicitly, \((\mathcal O_{L,S}^{\times}\otimes\mathbf Z_p)^G=\mathcal O_{B,S}^{\times}\otimes\mathbf Z_p\) since \(\mathbf Z_p\) is flat and invariants of a finite group are kernels of differences. Prime-to-\(p\) tame idempotents commute with this identification.

## The second binomial operator and its norm term

Let \(D_{2,s}=\sum_{j=0}^{m-1}\binom j2 s^j\), \(a=(m-3)/2\in\mathbf Z_p\), and \(A_s=a s-(a+1)\). Then
\[
       (s-1)^2 D_{2,s}=N+m A_s.
\]
The \(N\) term is present in the integral group ring. Modulo \(p\), the binomial weights only depend on the index modulo \(p\). Therefore the full \(D_{2,s}\) kills every nontrivial \(D'\)-component there. On the cyclic quotient \(P\) the mod-\(p\) identity \((s-1)^3D_{2,s}=0\) follows from the displayed formula; thus \(D_{2,s}\,\mathfrak m^3\subset pR\). Saturation proves that \(W_s=D_{2,s}U/p\) is a genuine global \(S\)-unit. Its actual jet obeys
\[
 j((s-1)^2W_s)=j(NU/p)+(m/p)A_s j(U)=(m/p)A_s j(U).
\]
The vanishing here requires the established global \(p^3\)-divisibility of \(NU\), not merely \(j(NU)=0\). Since \((a+1)A_s+a s A_{s^{-1}}=-(m-2)\), the two suitably marked second differences have combined jet \(-(m-2)(m/p)j(U)\). None of these operations establishes either \(B_1\) or \(B_2\) nonzero before division; they remain compatible with the same BKS rank-three condition that makes the integral divisions possible.