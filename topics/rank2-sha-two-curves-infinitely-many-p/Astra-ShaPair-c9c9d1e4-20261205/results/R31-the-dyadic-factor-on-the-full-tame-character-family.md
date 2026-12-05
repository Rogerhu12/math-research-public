# R31 — The dyadic factor on the full tame character family

**Proved intermediate result.** The real-Hilbert open-orbit calculation and the multi-prime initial-form calculation can be made on the complete indicated tame family. The single-prime central-value comparison there also has a separate shorter proof from the old definite torus, recalled below. The hypotheses $\nu(2)=1$ in R20, R23 and R26, the simultaneous splitting of $\sqrt[p]{2}$ in the subfamily of R27, and the individual hypotheses $\nu_i(2)=1$ in R29 can all be omitted, outside one fixed finite set of study primes. The signed local test and the normalized global period are the same ones. The new dyadic correction is the value of a fixed algebraic rational function regular and nonzero at $1$, whose ratio to its value at $1$ reduces to $1$. The normalized local Waldspurger factor is exactly constant. Cross-prime attainment of the minimal valuation or local index remains open.

Write $k=\mathbf Q_2$, $E=k(\sqrt{219})$, $T=\iota(E^\times)$, $G=\mathrm{GL}_2(k)$. Let $\xi_z$ be the unramified character of $k^\times$ with $\xi_z(2)=z$, where $z$ is the value at 2 of the unramified local character of the rational tame product $\nu$. In the arithmetic ideal convention $z=\nu(2)$. Use $\tau=\sqrt{219}$, $d=2\tau$ and $y=(1+\tau)^{-1}$ for R20's actual component. We take local compact and torus measures as there. For the local formulas at a unitary specialization $z$ is a $p$-th root of unity, so at every chosen study embedding it reduces to 1.

## The rational cusp test and toric character

The Gaussian constituent $\theta$ is unramified at $1+i$. Since $(1+i)^2=2i$, $\theta^2(1+i)=\nu(2)$. Thus on $K\otimes k=k(i)$ one has the exact character identity $\theta^2=\xi_z\circ N_{k(i)/k}$. Local induction and contragredience give, in R20's convention,
$$
              \pi_z=\pi_1\otimes(\xi_z^{-1}\circ\det),\qquad
              \Omega_z=\Omega_1(\xi_z\circ N_{E/k}).
$$
Here $\pi_1$ is the fixed supercuspidal conductor-32 CM representation in its contragredient realization. The unit-character transformation law of its primitive newvector $v$ is unchanged; in the Whittaker-model realization $W_z(g)=\xi_z(\det g)^{-1}W_1(g)$ keeps the normalized value at 1. A fixed nonzero toric functional $\ell$ on $\pi_1$ obeying $\ell(\pi_1(t)v')=\Omega_1(t)^{-1}\ell(v')$ is also the correct functional on $\pi_z$ on the common vector space. The fixed R20 rational translate $g_2$ therefore has
$$
          \ell(\pi_z(g_2)v)=z^{-v_2(\det g_2)}\ell(\pi_1(g_2)v)\ne0.
$$
This exact monomial will be kept in the open-orbit denominator.

With the unitary twists the normalized matrix coefficient of $\pi_z(t)$ on the $g_2$-translated vector differs from that for $\pi_1$ by precisely $\xi_z(Nt)^{-1}$. The $\Omega_z(t)$ factor of the local Waldspurger torus integral cancels it. The adjoint $L$-factor does not change under twisting, and $\operatorname{BC}_{E/k}\pi_z\otimes\Omega_z=\operatorname{BC}_{E/k}\pi_1\otimes\Omega_1$. All normalized local factors in Waldspurger, including its denominator, are therefore independent of $z$. The adjoint normalization in the Petersson norm is unchanged as well.

## An algebraic Laurent expression for the original local unfolding

On the Hilbert side use the normalized principal-series model with inducing characters
$$
 u=\chi_8\circ N_{E/k},\qquad
 v_z=(\chi_8\chi_{-4})\circ N_{E/k}\cdot(\xi_z\circ N_{E/k}).
$$
Since $E/k$ is ramified, $v_2(Nh)=v_E(h)$ for $h\in E^\times$ with $v_E$ the integer valuation. The restrictions of both inducing characters to $\mathcal O_E^\times$ are fixed. The conductors, the transformation law of the newvector, and its line in the compact realization on $\mathrm{GL}_2(\mathcal O_E)$ are fixed: Iwasawa decomposition defines the compact realization by the two characters on the diagonal *units*, and the fixed Casselman invariance and diamond conditions can be imposed there. The two unitary characters give an irreducible principal series (their unitary ratio cannot be $|\cdot|^{\pm1}$). Choose the primitive section $h_z$ with a single fixed algebraic compact restriction, normalizing a nonzero compact value to one. The classical local newform theorem gives this one-dimensional line. [Schmidt, §§2.1–2.2](https://math.ou.edu/~rschmidt/papers/gl2.pdf)

For fixed $h=bk'\in\mathrm{GL}_2(E)$ with $b$ upper triangular and $k'$ compact, the value $h_z(h)$ equals $z^{v_E(b_{22})}h_1(h)$. Units arising from a different Iwasawa decomposition give the same result. On a fixed compact set the relevant exponent range and the values of the locally constant functions are finite. The right-translated and odd-projected marked Hilbert section of R20 is
$$
       \Phi_z=\tfrac12(1-\pi_{E,z}(n(1/2)))\pi_{E,z}(a(y))\,h_z .
$$
It therefore has values which are fixed finite Laurent sums in $z$ on every fixed compact set. Right translation may modify their coefficients and exponents, and is retained here.

Represent $\ell$ by averaging a fixed smooth algebraic dual functional over $T/Z$ with character $\Omega_1$, as in R20. This choice can be made nonzero on the already fixed $g_2$-translate: the nonzero toric projection of that vector pairs nontrivially with a smooth algebraic dual vector. Its matrix coefficients with $v$ are compactly supported modulo the center by supercuspidality. Since $T/Z$ is compact, $g\mapsto\ell(\pi_1(g)v)$ has compact support on $T\backslash G$. Consequently
$$
  P(z)=\int_{T\backslash G}
             \Phi_z(\eta g)\,z^{-v_2(\det g)}
                         \ell(\pi_1(g)v)\,dg
                    \in\bar{\mathbf Q}[z,z^{-1}].                     \tag{1}
$$
The integrand is well-defined on this quotient by the cancelling torus laws. Finitely many compact lifts in $G$ cover the support: the quotient map is open and a compact subset of the quotient is covered by the images of finitely many compact open neighborhoods. Their finitely many right cosets at common fixed level give the expression as a finite sum with fixed rational Haar volumes. This proves Laurent-polynomial dependence; it does not use analytic continuity at a torsion character.

## The divisor used for ideal Fourier normalization

Set
$$
                D(z)=W_{h_z,\psi_E}(a(d^{-1})),\qquad
                \psi_E=\psi_k\circ\operatorname{Tr}_{E/k}.
$$
Here $h_z$ is the primitive newsection *before* the fixed component translation and odd projection. The Jacquet integral for $D$ is also a fixed Laurent polynomial. On a bounded set of $x\in E$, apply the preceding compact-picture calculation to $w n(x)a(d^{-1})$. On the unbounded tail use $n(x)a(s)=a(s)n(x/s)$ and $w a(s)=\mathrm{diag}(1,s)w$. Up to fixed outer diagonal factors and a fixed scaling of the additive character we can work with $w n(x)$. For $|x|$ large,
$$
  w n(x)=
   \begin{pmatrix}x^{-1}&-1\\0&x\end{pmatrix}
   \begin{pmatrix}1&0\\x^{-1}&1\end{pmatrix}.
$$
The last compact factor is arbitrarily close to identity, so for all sufficiently large shells its compact-picture value is the single fixed value at 1, possibly zero. The remaining unit dependence on the shell $x=\pi_E^{-n}u'$ is a fixed smooth multiplicative character in $u'$, times an additive character of conductor tending to infinity with $n$. Each sufficiently large shell integral is zero by additive orthogonality on a sufficiently fine fixed multiplicative-unit coset (on $u'_0+\pi_E^a\mathcal O_E$ the multiplicative character is constant). Thus only finitely many shells contribute for every $z$, with the same bound. This also justifies evaluation of the Jacquet integral at the unitary point.

The nonzero primitive Whittaker vector for the character $\psi_E(d^{-1}\cdot)$ of conductor $\mathcal O_E$ is nonzero at identity. Equivalently the primitive Whittaker function for $\psi_E$ is nonzero at $a(d^{-1})$, by left translation and Whittaker multiplicity one, or by the same fixed variable change in the integral. At $z=1$ this gives $D(1)\ne0$. Here the Jacquet map on the irreducible generic principal series is a nonzero intertwining map to the Whittaker model, hence injective; nonzero of the Jacquet functional follows already by choosing a compactly supported test in its open Bruhat cell. [Miyauchi, *Whittaker functions associated to newforms for GL(n)*, Theorem 4.1 and Corollary 4.4](https://www.jstage.jst.go.jp/article/jmath/66/1/66_17/_article)

It follows that the exact ratio of local open-orbit to reference-torus factors with ideal Fourier normalization is
$$
    J_2(z)=\frac{P(z)}
      {D(z)\,z^{-v_2(\det g_2)}\,\ell(\pi_1(g_2)v)}.                 \tag{2}
$$
Any fixed choice of dyadic Haar scaling multiplies numerator and the fixed normalization by fixed algebraic constants. With the R20 scales (2) is exactly the corresponding local quotient. At $z=1$ it is nonzero by the R20 original dyadic certificate $Q=1321,p=11$, with R3's actual angular index. Thus $P(1)\ne0$. All Laurent coefficients lie in a single fixed number field, since only finitely many fixed matrix coefficients, inducing-character values and additive character values occur. Outside their fixed denominators and the finite divisors of the nonzero algebraic values $P(1),D(1)$, evaluating at any order-$p$ unit $z$ gives
$$
                           J_2(z)/J_2(1)\equiv1\bmod\varpi.           \tag{3}
$$
The same proof includes the opposite character and complex-conjugate projection. It makes no invariance assumption on the chosen study embedding.

## Global consequence

The original trace-component and conductor ideals at 2 do not change: the twist is unramified there; the local translation and signed projection used to account for the component were retained in (1). The dyadic determinant scalar in the rational translate is displayed in (2). The R15 component conversion is exactly the factor $N(\mathfrak c)^{-1/2}=\sqrt{438}$ times the indicated parallel-weight-one component, independent of its Hecke character by the ideal-coefficient convention of Dasgupta–Darmon–Pollack (45)–(47). Thus there is no additional character-dependent scalar from the classical diagonal. The local Euler factor for the cusp at 2 is always 1 by supercuspidality, and that of the adjoint is independent of $z$. The old Betti comparisons and translation $z_{\rm ell}\mapsto z_{\rm ell}+1/4$ only use the fixed dyadic conductor and the CM support on $n=1\bmod4$, both unchanged. The old-period unit arguments at every odd prime in R23/R29 are unchanged. Hence all fixed constants in those comparisons retain their valuations by (3), and the same proofs of their exact leading-valuation tests apply on the larger family. For R27 one still selects $\operatorname{ind}_Q(\lambda(\mathfrak p)/\overline{\lambda(\mathfrak p)})\ne0$ to ensure its unramified degree-$p$ Frobenius; the additional splitting condition on the unrelated Kummer class of $2$ is no longer needed.

## Relation to the prior single-prime exact square

On the single-$Q$ regular ray, [the earlier definite R31, (2)](../../Astra-ShaPair-371d49f5-20261204/results/R31-the-original-first-coefficient-as-a-marked-definite-toric-jet.md) (read at commit `00da426b8b0bed0467918d1b4f9ba5b7cc10cced`, blob `1508915d484a4930fd5d30a20a465c2c6586a446`) already gives the *primitive* identity
$$
 \frac{L_K(1/2,\rho\chi_{219}\gamma)}
      {L_K(1/2,\rho\chi_3\gamma)}
       =3c_{219}^2\,\gamma(h)^{-1}J^\#(\gamma)^2
$$
with no assumption on $\nu(2)$. The two quadratic-character conventions for $219$ differ on rational arguments by $\chi_{-4}$; this disappears on the norm of an odd Gaussian ideal, and the dyadic factor is already deleted by the Gaussian CM conductor. The denominator on the left has $p$-unit valuation after division by $\Omega$: apply the R26 primitive ideal-class formula with the fixed $3$-twist in place of the $219$-twist. Its residual complete value is the nonzero fixed $L(E_3,1)/\Omega$ up to fixed and $Q$-Euler factors; the latter have unit residues $1-r/Q$ and $1-s/Q$ because $\chi_3(Q)=1$. The restoration of fixed imprimitive factors and of the one-sided factors for $L(F_\theta^\#,1)/\Omega$ is the same unit calculation as in R26. Thus, outside fixed exceptions, at every depth one has $v_\varpi(R_{\nu,Q})=2v_\varpi(J^\#(\gamma))$, including infinity, on this single-prime family. This previous definite identity already supplies the single-prime central-value conclusion independently of the Hilbert calculation. Equations (1)--(3) above address the changing local factor of the actual Hilbert restriction and its compatibility with the single and multi-prime projection and polarization.

