# A single physical mixed matrix coefficient for both leading square roots

This uses [the reciprocal fixed-parameter maps](R1082-reciprocal-fixed-parameters-for-the-two-original-half-integral-maps.md) and the same actual integral lines from [the two-square calculation](R1082-decorated-central-windings-and-two-original-square-roots.md). Source checkpoint: 311b38baa8ceaf4acb60aa456b551f8e131f36f3; root checked the shared projector, the exact matrix coefficient, the ordered-root factor, and the final scalar 36−12=24. The resulting coefficient still requires a nonvanishing proof.

Use the reciprocal $l=1,137$ packets, actually evaluated at $D=-3$, the integral definite normalization, and $p\equiv67\bmod168$ with $(137/p)=1$. Write $q=137$. Let $h_0$ be the fixed primitive definite form for $E_1$ at level 32. On oriented middle edges use the scalar function $H(e)=h_0(z)+h_0(w)$ for $e=(z,w)$. Use identical tame representatives, the full order at $2$, and the original type-I $q$ test in what follows.

Choose one frame at each of the finitely many ideal-class representatives for the order of level $32p$; at $p$ it identifies the chosen edge's compact subgroup with the Iwahori $I$. The representatives can be taken with $p$-component 1 by weak approximation and right translation by $I$. The write-up below is unchanged by scalar matrices, as the coefficients have trivial central character. Put $\rho_r=\operatorname{Sym}^{2r}\det^{-r}$ and $m_r=(XY)^r$ for $r=0,1,2$. The same rational ternary harmonic representation, after splitting at $p$, can be used in this model in the three respective degrees. On a diagonalized traceless matrix with ordered eigenvalue difference $\Delta_0$, harmonic evaluation is a scalar depending only on $r$ times $\Delta_0^r$ times the middle coordinate in this frame. This follows by the equivariant binary-quadratic realization in the reciprocal-parameter proof or simply by the diagonal torus weights. The scalar cancels within each weight below.

Construct a section of the definite $L_{\cap,r}$ bundle by assigning $H(e)m_r$ in each frame, averaging over its true finite stabilizer there, and extending equivariantly. The finite masses are units. Apply the sign projector $(1+(-1)^rW_p)/2$ and the *same* away Hecke polynomial $\mathcal P(S_\ell)$ at the three weights. Here $S_\ell$ acts by the sum of the same finite correspondences with the determinant-normalized coefficient transports. Choose $\ell$ in the common finite Galois quotient as in (57), including all the definite lattices: they transfer to constituents at these same levels and weights; the scalar norm-character line is also included. We may take the approximation to the true localized projector as accurate as needed before taking the middle coordinate. Equivalently use the genuine joint projector as the limit of such polynomials. One finite polynomial is enough modulo $p^2$. Its signed physical projection at $r=1,2$ generates the true quaternionic line, because its mod-$p$ middle image is the original $H$. Thus it replaces the $\varphi_r$ of the square-root calculation by a unit multiple within each weight, which leaves the ratios unchanged. At $r=0$ the same projection fixes the full $H$. The good polynomial traces and the stabilizer factors act on the same finite path list before inserting $\rho_r$.

Consider any terminal edge and any genuine integral frame there preserving the edge. Express the middle coordinate of the projected section by transporting the initial $m_r$ along the indicated finite paths. If reversal occurs, put the Weyl element $w=(0,-1;p,0)$ next to the originating $m_r$, using $w I w^{-1}=I$. Since $\rho_r(w)m_r=(-1)^r m_r$, the reversal sign in the projector cancels exactly. What remains for each path is the same matrix $g\in I$ for every weight and the same scalar path coefficient $b_{\mathfrak a}$, comprising $H$ at the initial representative, the stabilizer average, the Hecke polynomial coefficient and the actual multiplicity. For
$$
 g=\left(\begin{matrix}a&b\\pc&d\end{matrix}\right),\qquad
 C(g)=bc/(ad)\pmod p,
$$
one has the exact elementary matrix coefficient
$$
 \operatorname{mid}(\rho_r(g)m_r)
 =\left(\frac{ad}{\det g}\right)^r
          \sum_{j=0}^r \binom rj^2\left(\frac{pbc}{ad}\right)^j
 \equiv 1+p r(r+1)C(g)\pmod {p^2}.
$$
In particular at every tested terminal frame $\mathfrak f$ the three actual middle values are, to this precision,
$$
 H(e)+p r(r+1)K(\mathfrak f),\qquad
 K(\mathfrak f)=\sum_{\mathfrak a} b_{\mathfrak a} C(g_{\mathfrak a,\mathfrak f})
                   \pmod p .
$$
At $r=0$ the sum of the scalar path coefficients equals $H(e)$ to precision at least $p^2$. Changes of terminal frame by a left diagonal unit do not affect $C$. A reversed diagonalization interchanges $a,d$ and the off-diagonal factors and is accounted for by the signed reversal already included. This formula uses all the paths of the actual projector; taking $C$ of a chosen Hecke representative does not give $K$.

For $l=1$ or $q$, enumerate the *full* order packet with $\Delta(y)=-3l$ and its stable oriented lines at $p$, retaining the finite stabilizer mass $1/t_x$ for each class. Denote by $b_l(x,y,e)$ the original weights excluding the $p$ type-II factor and the harmonic evaluation. They include the full type-I weight at $137$ when $l=q$ and $\chi^l(\mathrm N x)$ for every representative, as in (4.11)–(4.15) and (5.2) of Sirolli–Tornaría. The integral ideal labels are $\mathfrak a=\mathfrak b=(1)$, so there is no additional evaluation of the varying character on a fractional ideal. These $b_l$ are identical for $r=1,2$. Both eigenvalues at $p$ are integral and distinct modulo $p$. On each oriented marked edge choose an integral eigenframe for $y$, ordered by the specified eigenline first. Write $\alpha_l^2=-3l$ in $\mathbf Z_p^\times$; the ordered eigenvalue difference at the edge is either $\alpha_l$ or $-\alpha_l$.

For $r=2$ the harmonic factor is the fixed $\alpha_l^2$ times a common scalar. For $r=1$ it is the ordered root times the Legendre weight of that same root (up to one fixed unit independent of $l$ and the edge). Indeed (4.6) at a split Eichler order evaluates the odd character on the coefficient of $(1,0;0,0)$ in the local quotient modulo the scalar and radical. That coefficient is the difference between the two diagonal eigenvalues. Since $(-1/p)=-1$, the product is $\alpha_l(\alpha_l/p)$ for either ordering. Define $D_2(\alpha)=\alpha^2$ and $D_1(\alpha)=\alpha(\alpha/p)$. In particular
$$
          (D_r(\alpha_q)/D_r(\alpha_1))^2=q^r
$$
for the two possible values of $r$.

Let
$$
 H_*=\sum b_1(x,y,e)H(e),\qquad K_*=\sum b_q(x,y,e)K(\mathfrak f_{x,y,e}).
$$
The first sum is the fixed nonzero level-32 ordinary $-3$ value multiplied by a unit, as in the reciprocal-parameter proof. At $q$ one has $\sum b_q(x,y,e)H(e)=0$ exactly. For clarity, summing the source endpoint over the two horizontal lines gives twice the old level-32 $l=q,D=-3$ period. The opposite endpoints give the same full sum under the two ideal actions at $p$. The ternary type-I transport and its idele norm sign preserve the packet, since $(p/137)=1$; finite automorphism weights are transported as well. The old period is zero by Theorem B at weight two from $L(E_{137},1)=0$. This is an exact vanishing of the weighted packet before the $p$-term is read.

Therefore, for $g_{r,l}(-3)$ normalized by the common lifted section above,
$$
 \frac{g_{r,q}(-3)}{p\,g_{r,1}(-3)}
 \equiv
     \frac{D_r(\alpha_q)}{D_r(\alpha_1)}\,r(r+1)\frac{K_*}{H_*}
       \pmod p .
$$
The square of the coefficient ratio on the left is $z_r^2$ in the two-square test. It follows for the *complete two-weight intersection* that
$$
       \frac{d_2+3d_1}{p^2}
         \equiv 24 C_p (K_*/H_*)^2 \pmod p .
$$
In particular the two leading squares are determined by the same complete mixed matrix coefficient. Its nonzero value is necessary and sufficient for the original $B_{p-4}$ criterion on this ray. No independence of the two weights, nonzero individual path weight, or asymptotic evaluation of $K_*$ is assumed.

There is an optional arithmetic expression for each scalar summand. On $p$-adic units put $q_p(t)=(t^{p-1}-1)/p\bmod p$. Then
$$
                C(g)=q_p(\det g)-q_p(a)-q_p(d)
$$
because $\det g/(ad)=1-pbc/(ad)$. The entries here are from the true integral eigenframe transport; choosing arbitrary lifts of their reductions changes the separate Fermat terms. Their combination is invariant under diagonal scaling and agrees with the direct above-$p$ finite two-direction matrix coefficient.
