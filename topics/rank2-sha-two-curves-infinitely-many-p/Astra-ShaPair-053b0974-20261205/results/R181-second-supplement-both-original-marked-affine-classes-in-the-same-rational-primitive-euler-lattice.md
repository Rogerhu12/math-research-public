# Both original marked affine classes in the same rational primitive exponent lattice

Use the single primitive form $G_{137}$ and both true markings of R175. Here $b_0=(2\sqrt2 i)^{-1}$, $\delta=11-4i$, and $d_0\ne0$ is R175's fixed reference value. We use the same original period and the R175 Néron frames. Let $L_{137,m}$ be R165's complete first tame operator followed by evaluation at its marked point in the algebraic frame. Let $L_{*,m}$ be R175's complete $K_*B_*(m)$, including the additive translations and the $73^mV_{73^2}$ term in their stated order, evaluated at its algebraic mark. Define
$$
     A_m=b_0 L_{137,m},\qquad
     B_m=-\frac{b_0}{d_0\,\delta^m} L_{*,m}.
$$
For the same primitive $\Theta_m=H_{-,m}-H_{+,m}$, $4\mid m>0$, the pure identities in the two papers read
$$
          A_m(\Theta_m)=2^mP_{137}^{(m)}(0),\qquad
          B_m(\Theta_m)=2^mP_{219}^{(m)}(0).
$$
The right sides are rational. In particular the minus sign and the $\delta^{-m}$ in the definition of $B_m$ are essential: the nonzero second pure branch in R175 is $H_{+,m}$, with coefficient $b_0^{-1}2^m d_0\delta^m$. The Gaussian power is removed at each arithmetic weight before taking Galois conjugates.

Take a finite normal field containing the two sets of tame data and all their conjugates. At the primitive Tate marking R176's geometric descent gives $\sigma\Theta_m=\chi_{137}(\sigma)\Theta_m$: its purely imaginary Fourier coefficients contribute $\chi_{-4}$, and the diamond change of the Tate generator contributes $\chi_{-4}\chi_{137}$. Thus for $E_m=A_m,B_m$ one has $(\sigma E_m)(\Theta_m)=\chi_{137}(\sigma)E_m(\Theta_m)$. In the second equality the conjugated normalizer is $-\sigma(b_0)/(\sigma(d_0)\sigma(\delta)^m)$, as follows by applying $\sigma$ to the complete algebraic identity.

Fix one study embedding at any sufficiently large split $p$ with $\chi_{137}(p)=1$, omitting the fixed bad divisors of the old operators, $d_0$, and the finite descent. At the finitely many conjugate points use Igusa frames transported by the corresponding prime-to-$p$ isogenies. Choose $f$ so $p^f-1$ is a multiple of the residual orders of all the nonzero old power scalars $\delta,\sigma\delta,73$ and their companions, and of the ratios between the chosen differential frames. All are units. Along $m_j=(p^f-1)p^j$, these $m_j$-th powers tend to 1, $4\mid m_j$, and $T_j=(1+p)^{m_j}-1$ tends to zero. The primitive-to-ordinary error at each of these marks, including their fixed tame degeneracies, is $O(p^{m_j})$ in the sense of divisibility. It still tends to zero after division by $T_j$. The two ordinary branches have identical weight-zero specialization as sections on the whole tame curve. Hence the divided signed evaluations tend to the weight-one evaluation on $D_{137}$; the moving scalar factors and differential powers contribute only their values at weight one. In particular no derivative of $\delta^{-m}$, $73^m$, or of a conjugate differential ratio contributes. Changing from the Igusa to the algebraic weight-one differential removes the $\Omega_p$ in R175(4). It follows in this one fixed embedding that
$$
 (\sigma A_0)(D_{137})=\chi_{137}(\sigma)M'_{137}(0),\qquad
 (\sigma B_0)(D_{137})=\chi_{137}(\sigma)M'_{219}(0),
 \qquad B_0=-b_0 L_{*,0}/d_0 .
$$
Only finite-weight algebraic values were conjugated. This argument imposes no condition on $\chi_{73}(p)$; the primitive eigenform being differentiated and stabilized in both evaluations is $G_{137}$.

Apply the same primitive rational good-Hecke and diamond projector as in R165/R176 to the two weight-one functionals. It kills the other classical cuspidal packets and acts as the identity on the generalized tangent $D_{137}$. The value at the remaining cuspidal form $G_{137}$ vanishes in both rows by the original pure identities at zero. Serre's principal-parts construction in $\omega=W(\mathrm{cusps})$ therefore gives fixed tests for the projected rows. It permits fixed simple logarithmic $W$-poles at the cusps. Transfer every old isogeny and label, then average each complete test over the same fixed field with character $\chi_{137}$, as in R176. The two resulting tests $h_{137},h_{219}$ have the same rational geometric and diamond types and retain the two displayed Néron-normalized marked residues. Include all their conjugate CM supports in the fixed polynomial for the common divisor $S_X$. The degree-one Tate pairing for both has the same $i_p d_\infty$, $d_\infty=\varphi(548)/2=136$; no second factor from $b_0$ or $d_0$ enters the quotient coordinate. Thus in the common joint lattice the respective affine congruences are
$$
       i_p\,136\,(w_0-\alpha_p w_p)\cdot\Lambda
                     \equiv-M'_k(0)\pmod {p^{b_p(S_X)}},
                   \qquad k=137,\ 219 .
$$
Here the right sides label two different prescribed sets of poles and charges in the same homogeneous geometric module. The exact minimum denominator formula applies to each of them, and their difference or any prescribed rational integral combination follows by linearity of the complete affine data. No proportionality of the two periods is used.

## References within this topic

The exact whole-family identities and all old operators are [R175](R175-both-original-mellin-derivatives-on-one-primitive-cm-tangent.md); the geometric Galois/diamond descent is [R176](R176-rational-descent-of-the-original-marked-scalar-and-the-fractional-gaussian-cusp-coordinates.md). The integral cyclic quotient and its common-divisor version are [R181](R181-the-cyclic-integral-obstruction-for-the-original-marked-euler-exponents.md) and [its first supplement](R181-supplement-one-obstruction-at-each-prime-for-the-common-primitive-euler-problem.md).
