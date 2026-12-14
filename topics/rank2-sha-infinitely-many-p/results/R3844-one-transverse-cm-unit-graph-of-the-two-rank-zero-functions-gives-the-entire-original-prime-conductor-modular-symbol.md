# R3844 — One transverse CM unit graph of the two rank-zero functions gives the entire original prime-conductor modular symbol

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-transverse-cm-unit-graph-of-the-two-rank-zero-functions-gives-the-entire-original-prime-conductor-modular-symbol.md)。以下保留全部证明正文。

# One transverse CM unit graph of the two rank-zero functions gives the entire original prime-conductor modular symbol

Let $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$ with $\omega^2+\omega+1=0$, and $f=90$. Use a common CM lattice $\Omega\mathcal O$ and its completed zeta function $Z$. For $D=5625,32400,225$ put $\eta_D=\overline{\epsilon_D}$ for $\psi_D((m))=\epsilon_D(m)m$. Use the pole convention
$$
     G_D(z)=\sum_{t\in U_f}\eta_D(t)\,
                    Z(z-\Omega t/f),\qquad U_j=(\mathcal O/j)^\times.
$$
In the second source this sum includes the actual depletion at two. Write $A=G_{5625}$, $B=G_{32400}$, $\chi=\eta_{225}$. The [two-rank-zero projection formula](../notes/2026-12-14-two-rank-zero-cm-functions-project-exactly-to-the-original-rank-two-source-with-a-nonzero-jacobi-factor-and-a-quadratic-height-trace-determinant.md) gives a fixed linear combination $\Pi$ of CM isogeny traces such that $\Pi(AB)=C G_{225}$. Its $C$ is nonzero by the explicit finite Jacobi calculation and the rank-zero central value for $E_{810000}$. These functions are algebraic in the fixed Néron normalization.

For a prime $q\nmid6f$ let $\Delta$ be any odd-order cyclic quotient of $\mathbf F_q^\times$ and use brackets for its group basis. On $\mathcal O/q$ use the determinant of the two columns in the rational basis $(1,\omega)$. There is an exact identity of group tables
$$
 \sum_{x\in U_q}[\det(x,\omega x)]\,
       \left(\Pi\big(z\mapsto A(z)B(\omega z)\big)\right)(\Omega x/q)
       = C\sum_{x\in U_q}[Nx]\,G_{225}(\Omega x/q).                  \tag{1}
$$
In both the split and inert case the determinant is $Nx$ and the graph is transverse at precisely the labels used. In fact multiplication by $x$ on the rank-two lattice takes the basis $(1,\omega)$ to $(x,\omega x)$ with determinant $Nx$. Also $Z(uz)=u^{-1} Z(z)$ and $\eta_D(u)=u$ for all six units, whence $B(\omega z)=B(z)$ as meromorphic functions. On the strict diagonal $(x,x)$ the determinant is zero. Formula (1) uses the same two true source functions while giving the actual norm angle on the nonreal graph.

## Exact Fourier transform and recovery of the augmentation

Write $R_q$ for the right hand table without the scalar $C$. For a complex character $\delta$ of $\Delta$ let $R_q(\delta)$ be evaluation of $[v]$ at $\delta(v)$. Then
$$
 R_q(\delta)=\frac{6 f q}{\Omega}\,
       \chi(-q^{-1})\,\delta(f^{-2})\,
       L_K^{(fq)}(\bar\psi_{225}(\delta\circ N),1).                    \tag{2}
$$
Here $\chi(-q^{-1})$ denotes its residue modulo $f$. At a prime of the superscript its local factor is omitted. To verify (2), write $m=fx-qt\bmod fq$. As $x,t$ vary this is a bijection onto $U_{fq}$, and $\chi(t)=\chi(-q^{-1})\chi(m)$, $\delta(Nx)=\delta(f^{-2})\delta(Nm)$. On replacing $Z(z)$ by the continued sum of $(z+\ell)^{-1}|z+\ell|^{-2s}$ the inner series becomes a single sum over the generators $m$ in the specified coset. The change of lattice produces $(fq/\Omega)|fq/\Omega|^{2s}$. The center $s=0$ is regular. Since $\chi(u)=u$ and $Nu=1$ on $\mu_6$, the six generators of each ideal have the same summand. The ideal summand is $\bar\psi_{225}((m))\,\delta(Nm)/(Nm)^{1+s}$. This proves (2) by continuation from the absolutely convergent half-plane. Conjugating ideals identifies the last series with the CM series of $E_{225}\otimes\delta$, since the Dirichlet twist of the norm is invariant under conjugation.

Multiplication by $[f^2]$ removes the moving character factor in (2). Remove the displayed old scalar and $q$, using the fixed Betti period of $E_{225}$. Use the finite additive Gauss element $\sum_{v\in\mathbf F_q^\times}\exp(2\pi i v/q)[v]^{-1}$ in the convention of $\tau(\bar\delta)L(E_{225}\otimes\delta,1)$; common inversion gives the opposite modular-symbol convention. For nontrivial $\delta$ the omission at $q$ is automatic because its rational conductor is $q$. The fixed factors omitted at $f$ may be restored by their finite Euler polynomials in the group basis, inverted if necessary. Their augmentations are nonzero rational numbers, since the local Euler factors of an elliptic curve have no pole at $1$. At $\delta=1$ both (2) and the genuine prime-conductor modular-symbol table have value zero, by $L(E_{225},1)=0$, even though the Euler factor at $q$ for that label is imprimitive. Thus after these stated calibrations and the fixed period ratio the two entire tables agree, including augmentation. This follows by complex character orthogonality. In the Néron lattice the fixed period ratio is algebraic: the weight-two CM theta series is the newform of $E_{225}$, and the real or imaginary Betti period selected by the common parity is an algebraic multiple of $\Omega$. One can alternatively calibrate the common scalar once on the [nonzero order-89 reading](../notes/2026-12-14-positive-density-unit-second-modular-symbols-at-eighty-nine-on-the-actual-identity-frobenius-branch-of-arbitrarily-high-depth.md).

For $|\Delta|=p^a$, at every sufficiently large $p$ with $q\ne p$, all the normalizing elements used here are $p$-integral units. Indeed the fixed nonzero algebraic scalars and all fixed isogeny denominators contribute finitely many exceptions, $q$ is a unit, and the Gauss element has augmentation $-1$. A group-ring element over the local integers for a finite $p$-group is a unit when its reduction at augmentation is a unit. One may extend coefficients to contain the torsion coordinates and $\zeta_q$, and then read the recovered modular symbol in its original rational lattice. Its coefficient in $I^2/I^3$ is consequently the true second coefficient, at every angular depth and for both splitting types of $q$. On the split conductors this also compares (1) with the [fixed Betti cochain with two independent elliptic arguments](../notes/2026-12-14-a-fixed-rational-betti-cycle-and-two-elliptic-dedekind-factors-for-the-actual-prime-conductor-second-modular-symbol.md) after their explicit Euler and Gauss factors. The comparison goes through the equality of all their actual character evaluations. It requires no nonvanishing assumption on a weight-four toric companion.

## Which part of a two-torus product this reads

There is a precise distinction between (1) and multiplying two scalar central values. Expand $\Pi$ as a fixed finite sum of trace operators $T_l$, absorbing scalar weights. This is possible because the isogeny traces commute and $T_aT_b=T_{ab}$. Omit the finitely many $q$ dividing any $Nl$. The preimages of $\Omega x/q$ under $[l]$ are $\Omega l^{-1}x/q+U$ for $U\in E[l]$, where $l^{-1}$ is the inverse modulo $q$. Put $a_U(x)=A(\Omega x/q+U)$ and $b_U(x)=B(\Omega x/q+U)$. There are no poles since the $q$-component is nonzero. Upon reindexing one gets, for $d=\delta\circ N$ on $U_q$,
$$
 \sum_{x\in U_q}d(x)(T_l(AB))(\Omega x/q)
  =\frac{\delta(Nl)}{|U_q|}
     \sum_{U\in E[l]}\ \sum_{\lambda\in\widehat U_q}
      \widehat a_U(\lambda)\widehat b_U(d\lambda^{-1}),              \tag{3}
$$
where $\widehat a_U(\lambda)=\sum_{x\in U_q}\lambda(x)a_U(x)$, and likewise for $b_U$. This is finite Fourier inversion on a single full group followed by a pointwise product, with both factors using the same preimage $U$. The factors with $\lambda$ outside the rational norm characters occur in the inversion. In particular the nonzero central values of the two unshifted rank-zero sources do not by themselves determine the original second moment. For $p^a\mid q-1$ the index in (3) has valuation $2v_p(q-1)$ at split $q$, and $v_p(q-1)$ at inert $q$ for odd $p$. The original trace on the left is integral up to fixed denominators. Reading individual Fourier products on the right without accounting for the common denominator would lose that precision.

Formula (1) supplies an actual fixed graph and fixed old algebraic trace operator for the analytic table. Formula (3) specifies the joint angular combinations which would have to compare with the native two-point Kummer translations. Neither formula supplies an ordinary Chern map from the quadratic analytic functional to that secondary regulator. In particular the [relative tangent symbol](../notes/2026-12-14-fixed-smoothing-of-both-elliptic-dedekind-entries-and-the-relative-gersten-symbol-in-the-original-quadratic-augmentation.md) has zero absolute finite Chern image. The arithmetic proportionality across study primes remains open.
