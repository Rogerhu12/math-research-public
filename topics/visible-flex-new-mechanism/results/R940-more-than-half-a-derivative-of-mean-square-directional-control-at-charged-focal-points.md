# More than half a derivative of mean-square directional control at charged focal points

**Proved.** On the peak sphere selected by [the superlacunary objective](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md), use the [calibrated focal measure](./R940-every-short-two-point-contact-is-a-probability-of-focal-variations-on-a-real-circle.md) $\rho$ in the equilibrium and put $k=1/R$. Work in a smooth material chart off the mirrors and the finite observation net. Extend the components of each tagged $G$-unit vector $a$ at $p$ constantly in this chart, and let $v=dX_p(a)$. For every compact subpatch $P$ and all small $h$ one has
$$
   \int_{p\in P}\dashint_{|y-p|\le h}
           |\partial_a N(y)+\epsilon k v|^2\,dy\,d\rho(p,a,\epsilon)
                               \le C_P h^{5/4}.                     \tag{1}
$$
In particular for every $0<\beta<5/8$ and $\rho$-almost every tagged point in the chart,
$$
    \int_{|y-p|\le r_p}
       \frac{|\partial_a N(y)+\epsilon k v|^2}{|y-p|^{2+2\beta}}\,dy
                                  <\infty                          \tag{2}
$$
for some $r_p>0$. This strengthens [the convergence without a rate](./R940-directional-first-jets-on-singular-focal-stress-and-separation-by-the-opposite-center.md). It controls the derivative on ordinary area near a pressure point, also for singular $\rho$. It does not assert Hölder regularity of the entire second form.

## Comparison by symmetric spatial convolution

Take a smooth nonnegative even convolution kernel $\varphi$ of mass one supported on the closed unit disk and positive inside. We use its scaled version $\varphi_h$ and put $X_h=\varphi_h*X$. Define
$$
        D_h=\int\varphi_h(p-y)\left(
                 k G_y(a,a)-\epsilon N(y)\cdot\partial_{aa}X(y)\right)\,dy .
$$
It is nonnegative. The weak Gauss formula and the tube bound give
$$
 \begin{split}
   &|\partial_a N(y)+\epsilon k dX_y(a)|^2\\
   &\qquad\le 2k\big(kG_y(a,a)-\epsilon N(y)\cdot\partial_{aa}X(y)\big)
 \end{split}                                                       \tag{3}
$$
almost everywhere. All estimates below are uniform over tagged points on a fixed slightly larger compact subpatch. We can choose the kernel so that
$$
       \int_{|z|<1}\left(\int_0^1 t^{-2}\varphi(z/t)\,dt\right)^{3/2}
                                      \varphi(z)^{-1/2}\,dz <\infty. \tag{4}
$$
For instance take a radial nonincreasing smooth bump proportional to $\exp(-1/(1-|z|^2))$ on the open unit disk. The inner integral is at most $\varphi(z)/|z|$, which suffices in two dimensions.

Use the linear expression on tagged directions
$$
             T[V]=\epsilon N(p)\cdot\nabla_G^2 V(a,a)
                              -2k v\cdot\partial_a V .
$$
For the **fixed smooth** $X_h$,
$$
                   T[X_h]+k=-D_h+O(h^{3/2}).                      \tag{5}
$$
Here the actual conformal log is $C^{1,\gamma}$ for every $\gamma<1$ by the weak Gauss equation and bounded curvature. Use $\gamma=1/2$. In the normal component of the covariant Hessian write
$$
  \partial_{aa}X(y)-dX_y\Gamma_G(p)(a,a)
   = N(y)(N(y)\cdot\partial_{aa}X(y))
          +dX_y(\Gamma_G(y)-\Gamma_G(p))(a,a)
$$
almost everywhere. Pairing with $N(p)$ costs only $O(h^2)$ in the first term since $N$ is a Lipschitz unit field, and the second term is $O(h^{3/2})$ since $N(p)\cdot dX_y=O(h)$. The average of $G_y(a,a)$ is $1+O(h^{3/2})$ by evenness. Also
$$
      2v\cdot dX_y(a)=1+G_y(a,a)-|v-dX_y(a)|^2 .
$$
These prove (5), including the first-derivative contribution.

## The derivative of the cutoff

We need the estimate
$$
                 |N(p)\cdot\partial_a X_h|
                           \le C h (D_h^{1/3}+h).                  \tag{6}
$$
Set $f(y)=v\cdot(N(y)-N(p))$. By symmetry of the second form, for any coordinate direction $e$,
$$
    \partial_e f(y)=-\epsilon k\,v\cdot dX_p(e)+O(h)
                    +O\left(|\partial_a N(y)+\epsilon k dX_y(a)|\right)
$$
almost everywhere in the averaging disk. Indeed replace $v$ by $dX_y(a)$ at cost $O(h)$ and interchange $e,a$ in the normal derivative pairing. Integrate the difference from the constant derivative along segments from $p$, valid on almost all rays for this Lipschitz function. After taking the kernel average, the constant linear term vanishes. The error with the final absolute value is bounded by $C h$ times its $\varphi_h$-weighted $L^3$ norm: scale to the unit disk, change variables along each segment and apply Hölder with (4). The cubed norm is $O(D_h)$ by uniform boundedness and (3). This bounds the absolute value of the **average** of $f$ by the right side of (6). Finally $N(p)\cdot dX_y(a)=-f(y)+O(h^2)$ because the two differences $dX_y(a)-v$ and $N(y)-N(p)$ are $O(h)$. This proves (6).

## Testing the equilibrium

Take a smooth compactly supported cutoff $\chi$ equal to one near $P$. For fixed $h$ use the velocity
$$
                   V=\chi^2(X_h-X)
$$
with its reflected copies. In the equilibrium take smooth tests $\chi^2(X_h-X_\ell)$ and let $\ell\downarrow0$ first. By strong calibration $T[X_\ell]\to -k$ in $L^1(\rho)$, and first derivatives converge uniformly. In the resulting integral the focal contribution is bounded above by the integral of
$$
            -\chi^2 D_h+C h^{3/2}+C|\chi| h D_h^{1/3}
                       \le -\tfrac12\chi^2 D_h+C' h^{3/2}.         \tag{7}
$$
Indeed (5) accounts for the undifferentiated cutoff. The term with one derivative of $\chi^2$ and the normal component of the velocity derivative uses (6). All terms with the value of the velocity are $O(h^2)$ by evenness and $C^{1,1}$ regularity. The displayed absorption follows by Young's inequality with exponents $3$ and $3/2$.

The net and diameter terms are $O(h^2)$ by the support and sup bound. The variation of the series is $O(h^{5/4})$. In fact $\|V\|_\infty\le C h^2$, $\|\partial V\|_\infty\le C h$, so the two derivative estimates (3) of the superlacunary proof give
$$
    |DS[V]|\le C\left(
       h^2\sum_{K_i\le1/h} K_i^{3/4}
              +h\sum_{K_i>1/h} K_i^{-1/4}\right)\le C' h^{5/4}.
$$
The smooth-test passage follows from the same first derivative estimate. Equation (2) of [the equilibrium after circle reduction](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md) now bounds $\int\chi^2 D_h\,d\rho$ by $C h^{5/4}$. Use (3) with the kernel at $2h$ and freeze $dX_y(a)$ at the base, paying a squared error $O(h^2)$. This proves (1). Summing over dyadic annuli gives (2) by Tonelli since $2\beta<5/4$.

More generally the integrated bound for $D_h$ retains the sharper expression
$$
 C\left(h^{3/2}+h^2\sum_{K_i\le1/h}K_i^{3/4}
                          +h\sum_{K_i>1/h}K_i^{-1/4}\right).
$$
For example it is $O(h^{3/2})$ along $h=K_l^{-2}$. The proof uses the variational identity to obtain a rate, beyond what weak convergence of bounded-curvature surfaces alone supplies.
