# R4059 — The first global division of the actual old Eisenstein vector and a nonzero fixed Cartier image on the original CM curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-first-global-division-of-the-actual-old-eisenstein-vector-and-a-nonzero-fixed-cartier-image-on-the-original-cm-curve.md)。以下保留全部证明正文。

# The first global division of the actual old Eisenstein vector and a nonzero fixed Cartier image on the original CM curve

Let $E:y^2=x^3+225$, $\omega=dx/(2y)$, $D=d/dz$ dual to $\omega$, $\Phi=[\pi]$ the ordinary geometric Frobenius lift, and $h=\bar\pi=p/\pi$. Let $F_p=-D^{p-2}x/(p-1)!$ and $J_U$ be the [fixed old torsion zeta coordinates](../notes/2026-12-14-the-first-power-map-trace-is-a-fixed-old-cartier-pencil-and-is-nonzero-for-all-but-square-root-many-ordinary-primes.md). Use the actual pole positions $U$ of the original $G$, their residues $r_U$ in $\alpha=G\omega$, and $g_e=[z^{p-1}]G(\exp_E z)$. Work in $R$, the $p$-adic completion of the integral coordinate ring of $E\setminus\{O\}$ at the ordinary mark. Fixed old unramified coefficients can be adjoined without changing the argument.

Take a division function with divisor $\sum_{T\in E[\pi]\setminus O}(T)-(p-1)(O)$. After a scalar normalization it has the form
$$
                        \Psi_\pi=1+\pi B,\qquad B\in\mathcal O[x],
       \qquad \deg B=\deg\overline B=(p-1)/2.                         \tag{1}
$$
Indeed the function may be taken to be the product of $1-x/x(T)$ over pairs $\{\pm T\}$ of nonzero kernel points. Each $1/x(T)$ has valuation $2/(p-1)$ since a primitive connected point has invariant-parameter valuation $1/(p-1)$. The polynomial coefficients are defined over the study base and all its nonconstant coefficients have positive integral valuation. The top coefficient has valuation exactly one. This proves (1). In particular $1+\pi B$ is invertible in $R$.

There is an exact genuine Frobenius correction on the affine curve,
$$
  Z=\pi^{-1}D\log\Psi_\pi=\frac{DB}{1+\pi B}
       =\zeta(\pi P)-h\zeta(P),\qquad DZ=h x-\pi\,\Phi^*x .            \tag{2}
$$
The zeta difference is elliptic by the CM quasi-period identity and agrees by its principal parts and oddness. Equivalently use the [CM division formula](../notes/2026-12-13-the-native-quadratic-moment-uses-one-etale-point-three-fixed-old-functions-and-cm-division-polynomials-of-linear-degree.md). The difference is also the difference of the completed zeta values, since the antiholomorphic linear terms cancel. Thus $Z(U)=J_{\pi U}-hJ_U$ exactly at the old points. Its translated average over $E[\pi]$ is identically zero: the zeta distribution has multiplier $\pi$ and the normalization in (2) gives $p-h\pi=0$. This identity can also be proved by canceling the simple poles inside each orbit and using oddness.

On the whole integral completion one has
$$
 U_p=(F_p-Z)/p\ \in R,\qquad
               g_e=-p\sum_U r_U U_p(U).                               \tag{3}
$$
The reduced $F_p$ has derivative $a_p x$ by the fixed Cartier pencil calculation; $\bar h=\bar a_p$. By (1) and (2), $\bar Z=D\bar B$ has only the possible pole $O$ of order at most $p$. The same bound holds for $\bar F_p$. Their difference has derivative zero and is therefore a $p$th power geometrically; its $p$th root has at most a single simple pole, and is constant. Oddness forces zero. This proves integrality on $R$, not just at torsion sections. For (3), the exact residue identity on $E$ gives $g_e=-\sum_U r_U F_p(U)$, since the sole principal part of $F_p$ is $z^{-p}$ at $O$. The original completed-zeta trace satisfies $\sum_U r_UJ_U=0$ by $G(O)=0$. Multiplication by $\pi$ permutes the primitive marks with a single finite character scalar on the residues, hence also $\sum_U r_UJ_{\pi U}=0$. This proves the stated equality in characteristic zero.

A fixed nonzero differential can be recovered from the first divided comparison. The integral rational differential $(dF_p-hx\omega)/p$ satisfies
$$
 \frac{dF_p-hx\omega}{p}+h^{-1}(\Phi^*x)\,\omega=dU_p,\qquad
       \mathcal C\left(\overline{\frac{dF_p-hx\omega}{p}}\right)
                                 =-x\omega.                             \tag{4}
$$
The first identity is (2). For the second, the Cartier operator kills the exact reduction $d\overline U_p$. Also $\overline{\Phi^*x}=x^p$ and $\mathcal C(\omega)=a_p\omega$, so the remaining coefficient is $-\bar h^{-1}a_p=-1$ over $\mathbf F_p$. At $O$ the reduced derivative $D\overline U_p$ has pole order exactly $2p$: the term $h^{-1}x^p$ has this order and $(DF_p-hx)/p$ is an integral polynomial in $x$ of pole order at most $p+1$. In particular this is a genuine first divided vector with a nonzero global reduction. Its fixed old residue functional in (3) is divisible by $p$ because $g_e\in p^2\mathcal O_p$ in the original normalization. The remaining nonvanishing question concerns the next digit of that old functional.
