# The primitive anti-invariant unit and its CM calibration

Use the conventions in [the Gaussian unit rank theorem](R2119-the-exact-rank-of-gaussian-unit-values-and-one-exponent-at-all-contacts.md), with $p>73$, $p\equiv1\bmod4$, $M=\mathbf Q(\sqrt p)$, $C=\mathbf Q(\zeta_p)^+$, $\chi=(\cdot/p)$ and the chosen generator $\tau$ of the latter field. Write $\eta_p>1$ for a fundamental unit of $M$, with no norm convention, and $h_p$ for the ordinary class number of $M$.

## 1. Primitive unit

Write $N_-=\sum_{j=0}^{(p-3)/2}(-1)^j\tau^j$. In [the integral cuspidal lattice](R2119-the-rational-cusp-invariants-including-two-and-three.md), $N_-$ has augmentation zero. Consequently $N_-\theta c$ is principal by Carlucci, with $c$ the chosen cusp. Choose a rational degree-one divisor $D_0$ supported on maximal CM traces with $p$ inert as in [the degree-one theorem](R2119-a-cm-divisor-of-degree-one-and-nonvanishing-in-the-original-rational-support.md) and take the corresponding function $\Phi$ normalized by $\Phi(D_0)=1$. This normalization makes $\Phi$ defined over $M$ and inverted by the nonidentity automorphism of $M$. Indeed the divisor is alternating, so each asserted identity holds up to a scalar which the normalization removes.

This is the function $W_0$ of the Gaussian unit rank theorem. Over the complex numbers, on any lattice $\Lambda$ with an oriented symplectic basis of its $p$-torsion and marked unsplit pair, the formula is
$$
 \log|\Phi|=c_0+\frac{\sigma}{2}
    \sum_{0\ne z\in p^{-1}\Lambda/\Lambda}
               \chi(Q(z))\log|g_z(\Lambda)|.                          \tag{1}
$$
Here $Q$ is the anisotropic form defining the marking, scaled to a fixed determinant in the chosen symplectic coordinates. The remaining scaling ambiguity is a sign, killed by $\chi$. The sign $\sigma$ is one common normalization sign. Formula (1) follows from the cusp-order argument in [the deep Gaussian unit proof](R2119-all-dyadic-depths-at-actual-gaussian-collisions.md) applied to $N_-$ itself, and the real number $c_0$ is independent of the point.

## 2. Maximal CM traces

**Theorem (proved).** For a positive integer $d$ such that $-d$ is a negative fundamental discriminant and $(-d/p)=-1$, write $Z_d$ for the degree $h_d=h(-d)$ trace of the canonical maximal CM marking, and put $w_d=|\mathcal O_{-d}^{\times}|$. Fix one such $d_0$. Define
$$
                s_d=\chi(\sqrt{d_0/d}\bmod p),
$$
well defined since $d_0/d$ is a square and $\chi(-1)=1$. Up to one common sign $\sigma'$ determined by the cusp convention,
$$
  \log|\Phi(Z_d)|=h_d c_0
     -\sigma'\,s_d\,\frac{w_d}{4}\ h_p h(-pd)\log\eta_p.               \tag{2}
$$
The absolute value in (2) is at the chosen real embedding of $M$. Thus setting
$$
                W=\Phi^{h_{d_0}}/\Phi(Z_{d_0})
$$
makes the exponent of $W(Z_d)$ relative to $\eta_p$ exactly
$$
 -\sigma'\frac{h_p}{4}
   \left(h_{d_0}s_d w_d h(-pd)-h_d w_{d_0}h(-pd_0)\right).            \tag{3}
$$
The point values of this $W$ are again norm-one units at every integral rational point by the valuation proof of the Gaussian reflection unit theorem. In particular the normalization does not require a rational CM point.

To prove (2), put $K=\mathbf Q(\sqrt{-d})$ and let $\mathfrak a$ range over integral representatives prime to $p$ of its ideal classes. Write $A=N\mathfrak a$. Use the lattice $\mathfrak a$ of area $A\sqrt d/2$. The norm form $N(z)/A$ on $\mathfrak a/p\mathfrak a$ has determinant $d/4$ in an oriented integral basis, by the area formula. Its zero lines give precisely the marked pair. Relative to the $d_0$ normalization the required scaling therefore has $\chi$-value $s_d$, independently of the class. Absorb the common extra sign into $\sigma'$.

Use the second Kronecker limit formula in the form
$$
 -2\pi\log|g_{z/p}(\mathfrak a)|=
 \left.
 \sum_{0\ne v\in\mathfrak a}
   \frac{\operatorname{area}(\mathfrak a)^s}{|v|^{2s}}
     \exp\left(\frac{2\pi i\operatorname{Im}(\bar v z)}
                         {p\operatorname{area}(\mathfrak a)}\right)
                                                        \right|_{s=1},
$$
where evaluation is by continuation. On the two-dimensional residue space the Fourier transform of $z\mapsto\chi(N(z)/A)$ with this alternating pairing is $p\chi(N(v)/A)$. For example, in a basis with $v$ the first vector, write the quadratic form as $a x^2+bxy+c y^2$ and the additive pairing as the second coordinate. Summing first over $x$ gives $(p-1)\chi(a)$ when $y=0$ and $-\chi(a)$ otherwise. This gives $p\chi(a)$ at nonzero $v$, and the zero frequency vanishes by the nonsplit norm. This argument also handles the reduction of $v$ modulo $p$.

After summing over the classes, set $\mathfrak b=(v)\mathfrak a^{-1}$. Each nonzero integral ideal occurs $w_d$ times and $|v|^2=A N\mathfrak b$. The result of the sum in (1) including the multiplier $\sigma/2$ is
$$
   -\sigma' s_d\frac{p\sqrt d\, w_d}{8\pi}
     L(1,\chi)L(1,\chi\chi_{-d}).
$$
Indeed the ideal sum is the norm twist of the Dedekind zeta series of $K$, and its Euler factors give exactly this product since $p$ is inert and prime to $d$. The class number formulas
$$
   L(1,\chi)=2h_p\log\eta_p/\sqrt p,\qquad
   L(1,\chi\chi_{-d})=\pi h(-pd)/\sqrt{pd}
$$
prove (2).

## 3. Centered individual values and the normalization at infinity

The same calculation fixes the previously unspecified constant in (1) if $D_0=\sum n_d Z_d$. Indeed $\sum n_d h_d=1$, and $\Phi(D_0)=1$ gives
$$
                 c_0=\frac{\sigma' h_p}{4}
                           \sum_d n_d s_d w_d h(-pd)\log\eta_p .
$$
For an individual CM point $x_{\mathfrak a}$ of the trace let
$$
  B_{\mathfrak a}=\left.\sum_{[\mathfrak b]=[\mathfrak a]^{-1}}
                         \chi(N\mathfrak b)(N\mathfrak b)^{-s}\right|_{s=1}
$$
with integral nonzero ideals and continuation. These partial sums are regular there by projection using ideal class characters: the norm twist is nontrivial on suitable principal ideals since its local character at the inert $p$ is nontrivial. The computation before the class sum gives
$$
 \log|\Phi(x_{\mathfrak a})|
          =c_0-\sigma' s_d\,\frac{p\sqrt d\,w_d}{8\pi}B_{\mathfrak a}.
$$
Thus the value of $\Phi(x_{\mathfrak a})^{h_d}/\Phi(Z_d)$ has log absolute value given by the same formula with $c_0$ omitted and $B_{\mathfrak a}$ replaced by $h_d B_{\mathfrak a}-\sum B_{\mathfrak a'}$. It is a global unit. Away from $p$ all valuations cancel by the integral-point argument in the Gaussian unit rank theorem. At $p$ the ring class field of conductor one is unramified over $\mathbf Q$ whereas $M$ is ramified. The automorphism that fixes the marked CM point and inverts $\Phi$ lies in inertia there, forcing valuation zero. This also proves directly that $\Phi(x_{\mathfrak a})$ is a global unit, since normalization by the integral divisor $D_0$ cancels the common vertical coefficient away from $p$.

When $p\equiv1\bmod8$, $\Phi$ is a square in $M(X)$. Indeed $(N_--N)/2$ has integral coefficients and augmentation $-e/2$, divisible by $12/\gcd(12,p+1)$, where $N=\sum_{j=0}^{e-1}\tau^j$. Its product with $\theta c$ gives a principal half divisor because $N\theta=0$. Normalize a function for the half divisor by $D_0$ as before. Its square is $\Phi$, and the same descent makes this square root defined over $M$ and inverted by its conjugation. In particular the unit of any integral rational point and each rational CM trace value of $\Phi$ is a square of a norm-one unit. For a trace this follows by evaluating the square root on the whole rational divisor. This fixes the real sign in (2) and (3) as well as the size of the unit on those divisors.

The calibration applies to the actual sign discriminant whenever $p$ is inert there. It does not identify a non-CM rational point with the mean value of its CM packet. The centered unit describes the information lost in replacing a single CM specialization by its full trace.
