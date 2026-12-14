# A gap above the most negative curvature splits the two focal pressure operators into finite measures

**Proved.** Let $S$ be a compact embedded $C^{1,1}$ surface with reach at least $r>0$. Assume
$$
                         1+r^2 K\ge\delta>0\quad\text{a.e. on } S.     \tag{1}
$$
Use the finite nonnegative focal pressures $F_\sigma$ and the general ambient identity of [rolling centers](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md), with arbitrary finite tangent stress $T$ and vector load $\lambda$. This includes actual chord pressures after the [short-arc replacement](./R940-every-actual-double-contact-can-be-spread-as-positive-focal-pressure-on-its-entire-short-arc.md) whenever the hypothesis of that replacement holds.

Write $N$ for the normal and $\mu_\sigma$ for the position projections of $F_\sigma$. For **each sign separately** there is a finite signed measure $m_\sigma$ on $S$ such that for every smooth scalar function $f$ of ambient position,
$$
         \int B_\sigma f\,dF_\sigma=\int f\,dm_\sigma,\qquad
          B_\sigma f=D_N f+\sigma r D^2 f[u,u].                       \tag{2}
$$
Moreover
$$
   m_++m_-=-\frac{\mu_+-\mu_-}{r}+H,\qquad
                 |H|\le |T|_*/r+|\lambda|                            \tag{3}
$$
as measures, where $|T|_*$ uses the nuclear norm. For $T=0$ one has $H=N\cdot\lambda$. Each identity (2) holds with both integrands multiplied by **any bounded Borel function of $C_\sigma(x)=x+\sigma rN(x)$**. In particular all the pressure of each sign and its full $m_\sigma$ are concentrated on sites whose corresponding center has at least two distinct feet. This concerns the actual nonunique sites, not their closure. No open region separating the supports is assumed, and (2) need not have a bound by only the external stresses for its individual right sides.

## The combined scalar equation

We give the proof at $r=1$. Under rescaling positions by $1/r$ and ambient fields by $1/r$, the pressure and tangent stress keep their masses and the vector load gains a factor $r$. The unit-radius scalar operators on rescaled tests correspond to $r B_\sigma$, yielding the stated factors on restoring the scale.

Let $d$ be signed distance, let $d_\eta$ be its mollification by the fixed nonnegative smooth radial kernel of the rolling-center proof, and write $W_\eta=\nabla d_\eta$. For each site and unit tangent put
$$
                   E_{\sigma,\eta}=1+\sigma D^2d_\eta[u,u]+C\eta^2 .
$$
Choose $C$ large. The estimates proved in [rolling centers](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md) and the [area comparison](./R940-opposite-focal-pressures-have-no-common-area-part-on-a-C11-limit-surface.md) give
$$
 E_{\sigma,\eta}\ge0,\qquad
                 \sum_\sigma\int E_{\sigma,\eta}\,dF_\sigma=O(\eta^2). \tag{4}
$$
We also have
$$
      \sum_\sigma\int B_\sigma f\,dF_\sigma
                =\int f\,d(-\mu_++\mu_-+H).                          \tag{5}
$$
For clarity, use the ambient test $V=f W_\eta$ with cutoff in a smaller tube. The differentiated $f$ terms tend to $-B_\sigma f$ in the pressure, and to zero in the tangent stress because $W_\eta=N+O(\eta)$. The pressure coefficient of undifferentiated $f$ tends to $-\sigma$ in $L^1(F_\sigma)$ as in the [joint-center proof](./R940-the-two-rolling-centers-and-a-fourth-order-comparison-of-opposite-pressures.md). Here $D_u W_\eta\to-\sigma u$ in $L^2$ and $D^2 W_\eta[u,u]\to-N$ in $L^1$ by (4) and the center derivative estimates. The remaining stress $DW_\eta:T+W_\eta\cdot\lambda$ has a weak-star limit on a subsequence bounded in variation by $|T|_*+|\lambda|$ as measures, since the parallel distance Hessian bound in the smoothing ball is $1+O(\eta)$. This gives (5).

## A spatial cutoff with the required cost on the overlap

Write $A_\eta=D^2 d_\eta$. Its trace is a convenient scalar discriminator. At an a.e. point of the original surface let $\kappa_1\le\kappa_2$ be the eigenvalues of $D_SN$. Since they belong to $[-1,1]$,
$$
     (1+\kappa_1)+(1-\kappa_2)\ge 1+\kappa_1\kappa_2\ge\delta .        \tag{6}
$$
At a site $x$ consider the averages of $1+\kappa_1$ and $1-\kappa_2$ over the smoothing ball using the nearest foot and the convolution probability. They sum to at least $\delta$. For a unit tangent $u$ at $x$, the average of $1+\kappa_1$ is at most $1+A_\eta[u,u]+O(\eta)$, by the parallel eigenvalue formula and the $O(\eta)$ tilt of the tangent plane throughout the ball. The average of $1-\kappa_2$ is at most $1-A_\eta[u,u]+O(\eta)$. Null sets of feet lift to volume-null sets in the normal charts. In particular if $1+A_\eta[u,u]\le\delta/8$, the average of $1+\kappa_1$ is at most $\delta/8+O(\eta)$. The average of $\kappa_1+\kappa_2$ is then at most $-3\delta/4+O(\eta)$. This differs from $\operatorname{tr}A_\eta$ by $O(\eta)$. Similarly if $1-A_\eta[u,u]\le\delta/8$, the trace is at least $3\delta/4-O(\eta)$.

Choose a smooth real function $\theta$ between zero and one, identically one on $(-\infty,-\delta/2]$ and zero on $[\delta/2,\infty)$. On the smaller tube take
$$
                        \chi_\eta=\theta(\operatorname{tr}A_\eta).
$$
Use a fixed exterior cutoff equal to one near $S$ when needed. At positive records where the cutoff is not one, $E_{+,\eta}\ge\delta/8$ for small $\eta$. At negative records where it is not zero, $E_{-,\eta}\ge\delta/8$. The same lower bounds apply for either sign in the closed transition interval. Consequently
$$
 \int(1-\chi_\eta)\,d\mu_++\int\chi_\eta\,d\mu_-=O_\delta(\eta^2),
 \qquad
  (\mu_++\mu_-)\{|\operatorname{tr}A_\eta|\le\delta/2\}
                                                  =O_\delta(\eta^2).   \tag{7}
$$
The first two derivatives of $\chi_\eta$ are $O_\delta(\eta^{-1})$ and $O_\delta(\eta^{-2})$ by mollifying the bounded weak distance Hessian. Their nonzero sets on $S$ lie in the indicated transition.

Insert $\chi_\eta f$ into (5). The terms with no derivative on the cutoff on the left converge to $\int B_+ f\,dF_+$ by (7). Terms with a single derivative of $\chi_\eta$ are bounded by
$O_\delta(\eta)(\sup_S |f|+\sup_S |Df|)$, so tend to zero for each fixed smooth test. The second derivatives cost at most $C_\delta\sup_S|f|$, uniformly in scale. The right side is bounded by $|-\mu_++\mu_-+H|(S)\sup_S|f|$. Passing to the limit gives a bound on the positive operator by a constant times $\sup_S|f|$ alone. Representation by a finite signed measure gives (2) for this sign. Subtract from (5) to obtain the other and (3).

## Exact localization to a center

Take any smooth multiplier $\psi$ on space and replace $f$ by $f\psi(C_{\sigma,\eta})$ in the individual equation, with
$$
                   C_\sigma=x+(\sigma-d)\nabla d
$$
mollified at scale $\eta$ in a smaller tube. The first normal derivative of the multiplier tends uniformly to zero on $S$ by constancy of the center on normal fibers. Its first $u$ derivative and second $u,u$ derivative tend to zero in $L^1(F_\sigma)$ by estimates (3)–(4) of the rolling-center proof. Thus multipliers $\psi(C_\sigma)$ factor out exactly on both sides in the limit. The equality for all smooth $\psi$ is equality of pushed measures, so all bounded Borel multipliers are allowed.

On singleton centers the inverse site is a Borel function, continuous in the relative topology by compactness. For these centers use $f(x)=|x-p(c)|^2/2$ holding the inverse $p(c)$ fixed, by expanding into polynomial tests with bounded Borel multipliers in $c$. The value vanishes, and the operator on the left is $\sigma$ at unit radius. Thus no pressure lies over these centers. The same localization with constant test one gives zero restricted signed measure $m_\sigma$ there by injectivity of the projection to centers. This proves the assertions.

The estimate permits finite trace measures concentrated on contacts between opposite signs. It does not require either sign to have an absolutely continuous trace. It also does not require the two position supports to be disjoint.
