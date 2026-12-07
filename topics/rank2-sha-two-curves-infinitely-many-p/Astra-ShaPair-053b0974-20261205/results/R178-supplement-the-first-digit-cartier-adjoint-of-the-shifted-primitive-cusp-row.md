# The first-digit Cartier adjoint of the shifted primitive cusp row

Use the complete R178/R181 marked affine differential $u=h+v$ on the fixed primitive curve $X=X_1(548)$, with Hodge line $\omega$ and $W=\Omega_X^1\omega^{-1}$. Take sufficiently large split good $p$ on the full old ray for which the marked curves, levels, Néron frames, residue coefficients and the tame differential data reduce over $\mathbf F_p$. The assertions commute with scalar extension, with inverse Frobenius on scalars below. Let $A=\mathrm{Ha}\in H^0(X,\omega^{p-1})$, $\Sigma=\operatorname{div} A$, $D_\infty$ the reduced primitive infinity diamond orbit and $L=lD_\infty$. Cusp index $n$ means the term $q^{-n}dq/q$ in the geometric Tate parameter; the pole divisor for cap $l$ is consequently $D_\infty+L$. Other cusps retain only the prescribed simple logarithmic parts. The allowable interior poles are precisely the fixed CM poles with their original simple charges.

Suppose that $u$ has cusp cap $pl$ and vanishes on $\Sigma$. Define
$$
                 u^\sharp=\mathcal C(u/A)\in W
$$
as a meromorphic twisted differential. Here the quotient is a differential valued in $\omega^{-p}=F^*(\omega^{-1})$, $F$ is Frobenius, and $\mathcal C$ is the Cartier trace, followed by identifying the Frobenius twist of the original curve over $\mathbf F_p$. The trace is $p^{-1}$-linear on coefficients. At each cusp $A(q)=1$ in the Tate frame; using the same tame labels or transporting them by Frobenius, the index $n$ coefficient is the $p$th root of the index $pn$ coefficient of $u$. The cusp cap of $u^\sharp$ is $l$. The quotient $u/A$ and $u^\sharp$ are regular at every supersingular point. At the original marked ordinary curves the residues of $u^\sharp$ are the original charges multiplied by $\bar\pi^{-1}$. In fact take the CM generator $\pi$ which is the true Frobenius of $E_1/\mathbf F_p$ in the fixed embedding. Its dual is $\bar\pi$; the differential of Verschiebung on the ordinary Néron frame is $\bar\pi$. This is the Hasse value in that frame. Each marked quotient is obtained by a fixed prime-to-$p$ isogeny with the indicated differential pulling back to that frame. Its reduction and differential are defined over $\mathbf F_p$ on the given ray, so it has the same Hasse value. Cartier on a simple pole reads the $p$th root of its residue. In particular all these claims concern the fixed marked frame; for a general coefficient field the $p$th-root and transport cannot be omitted.

For the true first-digit tangent use $V_pD=D^p/A$, with the labels as above and coefficients of the primitive expansion in $\mathbf F_p$. Cartier commutes with multiplication by $p$th powers and reads residues. Pairing at every geometric point, with Frobenius transporting the point when necessary, gives
$$
                  \mathcal C(u\,V_pD)=u^\sharp D.                   \tag{1}
$$
Thus the supersingular residue omitted by retaining only the finite principal part in the own-$p$ shift is computed on the actual low-window differential.

In fact the possible low differentials exhaust the affine space with these CM charges and transformed fixed simple parts at the other cusps, provided
$$
                       p(\deg\omega-\deg L)+2g(X)-2<0.
$$
We prove exactness of the range. The high affine space is nonempty for $\deg L>\deg\omega$ and all sufficiently large $p$ by Riemann--Roch with the finitely many original simple parts prescribed and with the zero divisor $\Sigma$ imposed ($\deg\Sigma=(p-1)\deg\omega$). Fix one such element. For its variations, take $u_{\rm var}=A\beta$ with $\beta\in H^0(\Omega_X^1\omega^{-p}(D_\infty+pL))$. They preserve all the prescribed CM charges and the simple parts away from $D_\infty$. The Cartier trace on these $\beta$ surjects onto $H^0(W(D_\infty+L))$. To see this, put $J=\omega(-L)$ and $B^1=\operatorname{im}(d:F_*\mathcal O_X\to F_*\Omega_X^1)$. Since reduced $D_\infty$ is étale over the ground field, the exact sequence $\mathcal O_X\to F_*\mathcal O_X\to B^1$ restricts to
$$
0\longrightarrow\mathcal O_X(-D_\infty)
 \longrightarrow F_*\mathcal O_X(-D_\infty)\longrightarrow B^1\longrightarrow0 .
$$
This follows by comparing with Frobenius on the reduced divisor. The given inequality implies $H^0(B^1\otimes J)=0$, by the injection into $H^0(\Omega_X^1\otimes J^p)$. The induced map on $H^1(J(-D_\infty))$ is injective. Its Serre dual is precisely the trace with the stated caps. The prime-to-$p$ diamond projectors commute with the construction on this ray, and finite étale old descent preserves surjectivity. Standard base change from the same high-degree lattice lifts the allowable high differentials at this first precision.

For fixed $l$ the low affine space has bounded polar degree. A member with a nonzero original CM charge cannot vanish at every supersingular point for all sufficiently large $p$, since the latter set has growing degree. Formula (1) gives its actual pairing with the supersingular part of $D$, not the value zero for that pairing. Even when the complete marked value of $D$ vanishes, a chosen low cusp contribution can be cancelled by precisely this supersingular contribution.