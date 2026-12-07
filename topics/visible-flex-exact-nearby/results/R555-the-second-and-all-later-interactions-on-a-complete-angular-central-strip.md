# Full repeated central wave interactions in three material characteristic families

This statement concerns each explicit R540 medium. Choose an interior interval $[a,b]$ in the table. Its complete transfer acts on two traveling wave densities and one transported displacement density. The exterior slots in the estimates are the two traveling waves. All angular modes and all three densities are retained at every intermediate time. Positive caps, the two remaining negative collars, and the nonlinear meridional solution of R549 each have their own operators.

In the material angle write $q=-k$, $z=\sqrt q$, $C=-B_{22}>0$, $c_0=B_{12}/C$, $Q=wC/\sqrt W$, $Z=z/(wW)$, $f=\sqrt Z$, $c_i=c_0+i z/Q$ for $i=-1,0,1$. The wave has material momentum $p$, height $y$, and $A=C/W^{3/2}$. Set $T_i=(p-iZ y_\theta)/f$ for $i=\pm1$ and $T_0=2\ell fQy$ for $\ell=2.74$. Their exact equations have the form
\[
 \partial_\tau T_i+\partial_\theta(c_iT_i)=\sum_k B_{ik}T_k .
\]
Put $H=u B_{11}/B_{22}+v_\tau F/(WB_{22})$, $g=-u-D_0\log W$, $d=(z/Q)\partial_\theta\log W$, and $c=q'/(4q)$ with the prime in increasing material time. The only nonzero entries are
\[
 B_{i,-i}=-c-(g+i d)/2,\qquad
 B_{i0}={2z-3w^2F/(Wz)\over2\ell C},\qquad
 B_{0i}=\ell z,\qquad B_{00}=c+g/2+H,\quad i=\pm1 .
\]
Indeed $D_0y=p/A$ and the momentum equation contains flux $c_0p-(z/Q)Zy_\theta$. Substitution in the density equation cancels the traveling diagonal terms. In particular the coefficient of $T_+$ in the equation for $T_-$ contains $+d/2$. The common continuity equation $\partial_\tau Q+\partial_\theta(c_iQ)=HQ$ holds for each of the three speeds.

Launch the three transported coordinates $\xi_i$ at $b$ with common derivative $Q(b,\theta)$ and the same origin. Each has period $2\pi\bar Q(b)/3$. Let $r_i=(\xi_i)_\theta/Q$, so $D_i\log r_i=-H$. In coordinates of density $T_i/(\xi_i)_\theta$, the interaction $K_{ik}$ is $B_{ik}\beta_{ik}'\,C_{\beta_{ik}}$, where $C_\beta u=u\circ\beta$ and $\beta_{ik}=\xi_k\circ\xi_i^{-1}$ at the current material time. Here $\beta_{ik}'=r_k/r_i$ and its time derivative at fixed $\xi_i$ is $(i-k)z r_k$. All norm statements use normalized Lebesgue measure in the indicated coordinate.

For $i\ne k$ write $S_{ik}=B_{ik}/[(i-k)z]$. The primitive acting on an input of mean zero has boundary term $(S_{ik}/r_i)C_{\beta_{ik}}\partial_\xi^{-1}$ and integrand $-[(D_iS_{ik}+HS_{ik})/r_i] C_{\beta_{ik}}\partial_\xi^{-1}$. This is integration by parts in material time with both endpoints. Its norm after factoring out the input primitive is bounded using $\|(S/r_i)C_\beta\|\le\sup|S|/\inf r_i$ when the common lower bound for all three densities is used. For the reverse estimate change variable to $\xi_k$ first. The differentiated coefficient is then $S_{ik}/r_i$ along the $k$ family, giving the extra term $(k-i)zS_{ik}(\log r_i)_\theta/Q$. Differentiating the integrated identity for $\log r_i$ in its label yields
\[
 |(\log r_i)_\theta|/Q\le (r_{\max}/r_{\min})\int_\tau^b\sup_\theta |H_\theta|/Q\,dt .
\]
Thus these estimates use only the regular material derivatives of $S_{ik}$ and the signed radial variation. In the counterpropagating entries the purely radial summand of $S_{ik}$ is $\pm q'/(8q^{3/2})$.

Let $P_L(t)=\int_a^tK(s)\,ds$ with the two traveling input columns, $P_R(t)=\int_t^bK(s)\,ds$ with the two traveling output rows. The preceding integration by parts controls $P_L\partial_\xi$ and $\partial_\xi P_R$. For the third interaction the exact integral is $\int P_R(t)K(t)P_L(t)\,dt$. All terms of order four and higher together have exact integral
\[
 \int_{a<s<t<b} P_R(t)K(t)\mathcal U(t,s)K(s)P_L(s)\,ds\,dt ,
\]
where $\mathcal U$ is the full evolution in the three transported labels. These two identities follow by ordering the first and last interaction times before the remaining integrations. In the common material measure $\sum_i\int |T_i|^2/Q$, the logarithmic norm of the evolution is bounded by the maximum eigenvalue of $(B+B^*)/2-HI/2$. The program uses its signed row-sum upper bound on each closed angle-time cell. A factor $\sqrt{r_{\max}/r_{\min}}$ converts the material evolution norm to the two label norms. This retains all intermediate returns through the mean.

The second interaction has exactly one diagonal term of angular order minus one. Its multiplier for exterior branch $i$ is the time integral along that branch of
\[
 L_i=\sum_{k\ne i}B_{ik}S_{ki}/r_i
 =-{(c+g/2)^2-d^2/4+(2q-3w^2F/W)/C\over2i z r_i}.
\]
It acts before the input primitive $\partial_\xi^{-1}$. Since $d\xi_i=r_iQ\,d\theta$, its material angular average agrees, with its displayed sign and coordinate normalization, with the R515 physical finite-part density restricted to this ordinary interior interval. This identity includes the curvature potential and the true off-shell $3F$ term. It introduces no root face subtraction on the present interval.

To bound the rest of the second interaction, insert the forward primitive into $\int K(t)P_L(t)\,dt$. The term from the lower face is bounded by the reverse primitive on $[a,b]$ times the forward face norm. For its integral term reverse the two ordered integrations and apply the reverse primitive times the forward variation. At the upper face the two pullbacks compose to $C_{\beta_{ij}}$. When the two exterior indices differ the intermediate index is zero. Integration by parts on the output reduces the amplitude to
\[
 {i-k\over j-i}\,{S_{ik}S_{kj}\over r_i r_j},\qquad i=-j,\quad k=0 .
\]
Here $S_{0j}=-\ell/j$ is constant. The extra differentiated-density contribution is bounded by $2z|S_{i0}|\sup|(\log r_i)_\theta|/Q$. Also $|D_j S_{i0}+2HS_{i0}|\le2|D_0S_{i0}+HS_{i0}|+|D_iS_{i0}+HS_{i0}|+|HS_{i0}|$. This proves the second-interaction remainder bound with one primitive on each exterior leg.

For $N e_j=|j|e_j$ and the cutoff $\Pi_J$ in the common launch period, the resulting price in $\|\Pi_J N^{1/2}(\cdot)N^{1/2}\Pi_J\|_{2\to2}$ is each tabulated number times $(\bar Q(b)/3)^2/J$. This factor follows separately on both exterior legs from the Fourier symbol of $\partial_\xi^{-1}$. The launch period is estimated by integrating the common continuity equation to the northern root, where $\bar Q_N<.921$; the full R505 integral gives $\bar Q(b)<1.356$. These are bounds in the transported curvature coordinates. To splice intervening intervals or remove the first interaction, the corresponding face transforms and the true endpoint coordinates still enter. In particular the full two-ended inverse and an actual infinite-angular nonlinear zero do not follow from the displayed central estimate.


## Directed central prices

Both R540 media agree in their log-metric throughout the listed interval. The strict support bound $R_N-\tau\le37/2048$ puts even the widest moderate shell to the north of 6.210. Both scalar corrections are enclosed on every closed material subinterval; the global third radial derivative bound is the piecewise bound in R536. Their second jets are continuous at the intervening knots, so no face term is lost in one time integration by parts on $S$. The angular estimator uses 256 closed cells of the material Möbius angle and ordinary physical angle derivatives. The radial estimator evaluates three normalized derivatives of the true continuous metric, using monotonicity on subcells to bound the variation of $q'/(8q^{3/2})$. On each closed time panel the propagator rate is estimated with the signed off-diagonal pair before taking absolute values. The sums below retain every intermediate frequency. The second column of costs excludes the explicit $L_i\partial_\xi^{-1}$.

| Material time interval | Closed time pieces | Second remainder | All terms of order at least three | Combined weighted bound |
|---|---:|---:|---:|---:|
| $[4.692,6.21]$ | 2924 | 349,206 | 4,297,112 | $949,262/J$ |
| $[4.7115,6.1909]$ | 2821 | 115,664 | 1,259,037 | $280,857/J$ |
| $[4.752,6.15]$ | 2780 | 109,580 | 981,969 | $223,008/J$ |
| $[4.8,6.1]$ | 2633 | 74,789 | 588,056 | $135,422/J$ |
| $[4.9,6]$ | 2212 | 32,556 | 96,560 | $26,379/J$ |

For example the combined bound on $[4.692,6.210]$ is below $.014146$ at $J=67{,}108{,}864$. The bound on $[4.9,6.0]$ is below $.10063$ at $J=262{,}144$. These are the columns in the indicated material characteristic normalization. The first interaction, its endpoint transforms, the remaining collars, and their coupling to the actual polar maps must be matched before the prices can be used in the full inverse.

The interval polynomials use directed dyadic or centered floating enclosures with their arithmetic rounding allowance. The nonnegative operator sums have fewer than 3000 time cells, factors of dimension three, and exponential arguments of absolute value below four. The returned sums are inflated by $2\cdot10^{-7}$. Equivalently their exponentials can be evaluated by summing the positive Taylor series for $|x|$ through order 64 and using the reciprocal when $x<0$; the remaining relative error is below $10^{-47}$ for $|x|\le4$. The root material identities and the bound for $\bar Q$ are those of R498, R505 and R545.

[Full directed receipt](../notes/2026-12-07-e68bc6c3-R540-three-speed-receipt.json) · [Material metric and its radial variation](../notes/2026-12-07-e68bc6c3-R540-three-speed-curvature.mjs) · [Closed angular cells](../notes/2026-12-07-e68bc6c3-R540-three-speed-fields.py) · [Full ordered interactions](../notes/2026-12-07-e68bc6c3-R540-three-speed-repetitions.py) · [Threefold angular labels](R545-analytic-characteristic-coordinates-on-both-moderate-doubly-locked-media.md) · [Material kernel and residual conventions](../notes/2026-12-07-e68bc6c3-R540-complete-riemann-kernel.md)
