# R499. A nonlinear normalization with the exact type-fixed characteristic pair on every iterate

Fix the 7232-node R487 scalar $v_b$ of state SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203` and its physical metric. Write $p=v_\tau$, $a=v_\theta$, $u=w_\tau/w$, $k=-u_\tau=w^2K$, $W=2v-(p^2+a^2)/w^2$, and in the orthonormal meridional and circular frame $(s,\theta)$ let
$$
 B=\nabla_g^2 v-g=\begin{pmatrix}A&M\\M&C\end{pmatrix},\qquad F=AC-M^2-KW,\qquad N=F/W^{3/2}.
$$
The final field has $W>0$ and $C<0$ even on a complex angular neighborhood in the half-plane sense. Take the real radial cutoff $\chi$ used in the modified linear model. It equals one on the entire negative band and both turns, and it vanishes near the two finite polar cuts. One choice is the product of the two smooth steps at $(\tau-.25)/.25$ and $(T-.25-\tau)/.25$, with $T$ the overall conformal length and step equal to zero up to zero and one from one onward. Use the positive real function $l=(-C)^{-\chi}$ and continue on the right-half-plane logarithm for complex angles. Set $l=1$ where $\chi$ vanishes identically if the equation is continued beyond the annulus.

**The nonlinear scalar equation** $G_\chi=l N=0$ has exactly the same physical zeros as $F=0$. Its actual differential at a field with $F\ne0$ has the type-fixed principal symbol of the principal negative band. In contrast, the exact differential of $N$ has its principal part proportional to $\operatorname{cof} B$. Adding a spatial constant to $v$ leaves $B$ fixed, so the bare $DN$ characteristic directions are independent of this constant. The characteristic shooting for $v+c$ belongs to the actual linearization of $G_\chi$. This distinction holds for arbitrarily high angular frequency.

## Principal part, exact drift and potential

Use the [self-adjoint scalar Jacobi identity](R476-a-globally-self-adjoint-centered-potential-jacobi-operator-with-fixed-turning-circles.md) in its intrinsic form
$$
 D_vN[z]=\operatorname{div}_g(W^{-3/2}\operatorname{cof}B\,\nabla z)-V z,\qquad
 V=2K/W^{3/2}+3F/W^{5/2}.
$$
Put $\phi=\chi F/(W^{3/2}C)$ and let $\Pi_\theta$ be projection onto the circular unit tangent. Then the complete scalar differential satisfies
$$
 l^{-1}D_vG_\chi[z]=\widetilde Lz+
 \frac{\phi_\theta z_\theta-u\phi z_\tau}{w^2},\qquad
 \widetilde Lz=\operatorname{div}_g[(W^{-3/2}\operatorname{cof}B-\phi\Pi_\theta)\nabla z]-Vz .
$$
Indeed $\delta\log l=-\chi\,\delta C/C$ and $\delta C=w^{-2}(z_{\theta\theta}+u z_\tau)$. The correction $-\phi\,\delta C$ equals the circular divergence correction $-w^{-2}\partial_\theta(\phi z_\theta)$ plus precisely the two terms displayed. No radial derivative of $F$ or of $\chi$ enters this drift. Its zeroth-order part is zero. The cutoff leaves the polar boundary operator unchanged. The matrix after extracting $W^{-3/2}$ has entries $C,-M,A-\chi F/C$, with determinant $KW+(1-\chi)F$.

In the region $\chi=1$, the second-order scalar equation can equivalently be written $A-(M^2+KW)/C=0$. The two physical angular speeds of its linearization are exactly
$$
 c_\pm=\frac{-M\pm\sqrt{-KW}}{C}.
$$
The square root here depends on the true intrinsic metric and $W$, rather than on an approximate factorization of $AC-M^2$. For the entire physical family $v_b+c$, $A,M,C$ are constant in $c$, $W_c=W+2c$ and $F_c=F-2Kc$. In particular these are exactly the speeds that the [physical material shooting](../notes/2026-12-06-e68bc6c3-amplitude-genuine-scalar-constant-material-shooting.md) uses. The true volume-defect row and the two cap normal-time prices of this same family are given in the [area identity](../notes/2026-12-06-e68bc6c3-amplitude-physical-gauss-area-constant.md) and the [genuine cap rows](../notes/2026-12-06-e68bc6c3-amplitude-final-physical-constant-cap-rows.md).

## The physical metric columns and the augmented row

At fixed material $\tau,\theta$ let $\dot v=z$, $\dot{\log w}=\gamma$, $\dot u=\gamma_\tau$, $\dot k=-\gamma_{\tau\tau}$ and $\dot K=\dot k/w^2-2\gamma K$. The full entries needed for any metric or scalar direction are
$$
\begin{aligned}
 \dot A&=(z_{\tau\tau}-u z_\tau-\dot u\,p)/w^2-2\gamma(A+1),\\
 \dot M&=(z_{\tau\theta}-u z_\theta-\dot u\,a)/w^2-2\gamma M,\\
 \dot C&=(z_{\theta\theta}+u z_\tau+\dot u\,p)/w^2-2\gamma(C+1),\\
 \dot W&=2z-2(p z_\tau+a z_\theta)/w^2+2\gamma(p^2+a^2)/w^2,\\
 \dot F&=C\dot A+A\dot C-2M\dot M-W\dot K-K\dot W .
\end{aligned}
$$
For the fixed R487 compact metric parameter take $\gamma=h$, $\dot u=h'$ and $\dot k=-h''$. The independent amplitude column has $\gamma=\int c_1$, $\dot u=c_1$ and $\dot k=-c_1'$. The physical scalar-constant column has $z=1$, $\gamma=0$.

The original finite augmentation is $-w^2N+\kappa b$, where $b=-w^2\sqrt W\,Z/(4v^2)$. The [frozen real profile](../notes/2026-12-06-e68bc6c3-scalar-frozen-kw-time-jets.mjs) is $Z=(-2A_0/\mathrm{reference})\chi\tanh(H_{C^9}-\mathrm{center})$, with $A_0=16.75080411098405$, $\mathrm{reference}=16.755160819145562$ and $\mathrm{center}=5.436612632223241$. In particular $|Z|<2$ on the real circle, and the cutoff spans the negative band. The actual finite multiplier is $\kappa=-4.361545677185582\,10^{-14}$. In this paragraph $A_0$ denotes the normalization of $Z$, not an entry of $B$.

One augmentation preserving the true principal pair and the original scalar multiplier column at the specified base is
$$
 {\cal E}_\chi=-w^2 l N+\kappa l_b b,\qquad l_b=(-C(v_b,g_b))^{-\chi_b}
$$
with the full coefficient $l_b(\tau,\theta)$ frozen on the fixed material chart. On the entire physical family $v_b+c$ at its fixed metric, $l=l_b$ exactly. Dividing by $l_b$ there gives the original augmented residual, including its nonzero multiplier. On other fields the two augmented equations can differ when $\kappa\ne0$; imposing $\kappa=0$ yields exactly the same physical nonlinear equation for all fields. The auxiliary multiplier still has to be eliminated in a closed solution.

The complete joint derivative is
$$
 \frac{\dot{\cal E}_\chi}{-w^2l}=
 W^{-3/2}\dot F+
 N\left(2\gamma-\frac{3\dot W}{2W}
       -\chi\frac{\dot C}{C}-\dot\chi\log(-C)\right)
 -\frac{l_b}{w^2l}(b\dot\kappa+\kappa\dot b).
$$
For the frozen physical $Z$,
$$
 \dot b=b(2\gamma+\dot W/(2W)-2z/v).
$$
If a separate choice transports $Z$ or changes the cutoff, add $-w^2\sqrt W\,\dot Z/(4v^2)$ to this last formula and retain the displayed $\dot\chi$ term. With frozen $\chi,Z$ at fixed physical time both variations vanish. The metric columns, zeroth-order and first-order scalar terms and the auxiliary column are thus specified throughout the true branch neighborhood where the denominators stay nonzero. The geometry and polar constraints remain separate rows.

If exact equivalence to the original augmented equation is wanted also at *every* $\kappa\ne0$, use instead $l(-w^2N+\kappa b)$. Its scalar linearization, after removal of $-w^2 l$, has the additional Hessian term $\kappa b\chi\,\delta C/(w^2 C)$ relative to the frozen-profile construction at the base. The central principal determinant, before extracting the $W$ weight, then becomes $KW+\kappa bW^{3/2}/w^2$. This change can affect arbitrarily high frequencies. A fixed auxiliary output profile is what permits the intrinsic turning circles to remain the exact ones for the augmented principal symbol.

## Whole-annulus directed prices

The [integer price](../notes/2026-12-06-e68bc6c3-amplitude-exact-physical-jacobi-normalization.mjs) uses the 195 whole-radial envelopes of the [R497 Gauss receipt](../notes/2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json); it does not rerun the residual. At the final field and all $|c|\le10^{-8}$, the coefficient multiplying $z_\theta$ after the displayed $w^{-2}$ is bounded by the first pair of columns below. The last pair applies to the coefficient multiplying $z_\tau$. In either pair add the second column times $|c|$ to the first.
   
| Möbius strip $|\Im y|$ | $|\phi_\theta|$ base | Additional per $|c|$ | $|u\phi|$ base | Additional per $|c|$ |
|---:|---:|---:|---:|---:|
| real | $2.451\,10^{-6}$ | $14890$ | $9.683\,10^{-9}$ | $98.447$ |
| $.004$ | $4.138\,10^{-6}$ | $15041$ | $1.374\,10^{-8}$ | $106.080$ |
| $.035$ | $8.801\,10^{-5}$ | $43794$ | $1.016\,10^{-7}$ | $162.298$ |

Here $y$ is the true frozen Möbius angular coordinate and $\phi_\theta$ is the physical derivative. To prove the bounds, write $S_c=-1/[(W+2c)^{3/2}C]$. On the complete strip $R=.045$, $\Re(W+2c)>m=.56890$ and $\Re(-C)>d=.24325$; on the real line the corresponding bounds are $m_r=.63157$ and $d_r=.38823$. These follow from the [two-sided cut-to-cut operator receipt](../notes/2026-12-06-e68bc6c3-R487-low-schur-bidirectional-operator-receipt.json) and are uniform on the full scalar-constant interval. A holomorphic right-half-plane function $f$ on $|\Im y|<R$ satisfies
$$ |f'(y)|\le {\pi\over 2R\cos(\pi\Im y/(2R))}\Re f(y). $$
Indeed map the strip to a disk with $\tanh(\pi y/(4R))$, then apply Schwarz's lemma after mapping the chosen point and its image to zero. Its positive real part at $x+it$ is at least its value at real $x$ times $H_t=(1-\tan(\pi|t|/(4R)))/(1+\tan(\pi|t|/(4R)))$, by the same disk map and the half-plane disk inequality. Apply this to $W_c-m$ and $-C-d$. On the stated strips $H_t$ exceeds respectively $.86$ and $.17$ at the two nonzero widths; the cosine in the first formula exceeds $.99$ and $.34$. For the last Harnack bound, $H_t=\tan(\pi/4-\pi|t|/(4R))\ge\pi/18$. The first follows from $\sin x\le x$, $\cos x\ge1-x^2/2$ at $x=\pi/45$.

Set $x=m/\Re W_c$, $b=d/\Re(-C)$. The absolute angular derivative of $S_c$ in $y$ is bounded by
$$
 {\pi\over2R\cos(\pi t/(2R))m^{3/2}d}\;
 x^{3/2}b(5/2-3x/2-b)
 \le {\pi(5/7)^{7/2}\over2R\cos(\pi t/(2R))m^{3/2}d}.
$$
The maximum on $[0,1]^2$ occurs at $x=b=5/7$; differentiation on the four edges or maximizing successively gives no larger edge value. This estimate avoids taking a radial derivative of the residual. The physical Möbius multiplier satisfies $|dy/d\theta|<7.54$. With $F_c=F-2Kc$, its angular derivative is unchanged. Thus
$$|\phi_\theta|\le 7.54\big[\|S_c\|\|(F)_y\|+\|(S_c)_y\|(\|F\|+19.164|c|)\big],\qquad
 |u\phi|\le1.001\|S_c\|(\|F\|+19.164|c|).$$
The bounds on $F_y$ sum $j e^{rj}$ times the actual whole-radial Fourier envelope at radius $r$, with the tighter whole-slice first-moment price on the real line. The true whole-annulus [curvature price](../notes/2026-12-06-e68bc6c3-R497-complete-physical-forcing-norms.md) gives $2|K|<19.164$. 

On the real physical constant interval $v+c>.58741$, $W_c>.63157$, $W_c<7.002$ and $|\nabla v|<2.105$. Therefore $|b|/w^2<3.835$ and $|\dot b|/w^2<19.127|z|+12.780|\nabla z|$ at fixed metric. Since $l_b/l=1$ here, the actual frozen-$\kappa$ scalar derivative has physical $H^1\to(H^1)'$ norm less than $1.004\,10^{-12}$ from this KW term. This estimate uses the real finite-regularity profile. It entails no holomorphic extension of $H_{C^9}$. The [short receipt](../notes/2026-12-06-e68bc6c3-amplitude-exact-physical-jacobi-normalization-receipt.json) records the directed constants.

These identities specify the actual nonlinear operator for which the central type-fixed ray and phase analysis apply. They do not provide an inverse for its complete mixed boundary problem, a zero of its unaugmented nonlinear residual, or a closure after installing a fixed open grip.