# Transport of the signed particular correction and material angular traces

Fix the physical point, original $\eta$ border, product space and orientations of [R517](../results/R517-one-frozen-auxiliary-profile-gives-the-exact-annular-operator-at-the-physical-phase-root.md). Use $B_*$ for this linear operator with $0\le j\le m$ and $B_b$ for [R512](../results/R512-two-finite-angular-material-borders-have-genuine-inverses-on-every-radial-mode.md) at $c=\nu=\kappa=0$. Both retain every meridional degree of freedom. Their true signed weak residuals are $f_*,f_b$, including the gauge components. Set $n_*=-B_*^{-1}f_*$, $n_b=-B_b^{-1}f_b$ and $h_\nu=-B_*^{-1}b_{\nu,*}$. The norm is material $H^1(d\tau\,d\theta/(2\pi))$ together with the Euclidean coordinates $(16\,\delta\eta,\delta\kappa)$. All changes below take place at the single analytically locked $c_*$ of R516.

The [reverse physical-parameter Taylor formula](2026-12-07-e68bc6c3-R487-reversed-locked-source.md) represents
$$
 f_*= f_b+c_* B_*1+\kappa_* B_* e_\kappa+\nu_*b_{\nu,*}+r .
$$
Its signed base body and two base cap jumps occur with exactly the original signs. The two gauge values agree because the center difference and the nonconstant fixed-time anchor annihilate a constant, and the gauges have no independent southern metric column. Keeping a redundant $10^{-15}$ gauge charge, the volume, multiplier conversion, cap change and cap derivative give
$$
 \|r\|<2.435295\,10^{-13}+1.724\,10^{-16}+4.804\,10^{-15}
                +4.692\,10^{-15}+10^{-15}<2.541980\,10^{-13}.
$$
Use the [complete operator change](2026-12-07-e68bc6c3-R487-analytic-label-locked-border.md), $\|B_*-B_b\|<5.694558\,10^{-7}$, together with the earlier [actual signed particular bound](2026-12-07-e68bc6c3-R487-final-radius-particular-response.md). Applying $B_*$ to
$n_*-(n_b-c_*1-\kappa_*e_\kappa+\nu_*h_\nu)$ gives $(B_b-B_*)n_b-r$. Consequently the following strict bounds hold.

| Maximum $j$ | $\|n_b\|$ | $\|n_*-(n_b-c_*1-\kappa_*e_\kappa+\nu_*h_\nu)\|$ | $\|n_*+c_*1+\kappa_* e_\kappa-\nu_*h_\nu\|$ |
|---:|---:|---:|---:|
| 3 | $6.140770\,10^{-8}$ | $1.356360\,10^{-9}$ | $6.276406\,10^{-8}$ |
| 7 | $5.205175\,10^{-8}$ | $8.775209\,10^{-10}$ | $5.292928\,10^{-8}$ |

There is also a strong material-space estimate. For $a_j=\sqrt{1+9j^2}$, evaluation at $t$ in the scalar interval norm $\int(|u'|^2+a_j^2|u|^2)$ has squared norm
$$
 G_j(t,t)=\frac{\cosh(a_jt)\cosh(a_j(T-t))}{a_j\sinh(a_jT)} .
$$
This follows by solving $(-\partial_t^2+a_j^2)G_j(\cdot,t)=\delta_t$ with Neumann endpoint conditions. Expanding in the physical material harmonics $\cos(3j\theta)$, Cauchy–Schwarz gives for every $k=0,1,2$
$$
 \|\partial_\theta^k z(t,\cdot)\|_\infty
 \le\left[\sum_{j=0}^m(2-\delta_{0j})(3j)^{2k}G_j(t,t)\right]^{1/2}\|z\|_{H^1}.
$$
Here $0^0=1$. Throughout the material interval $G_j\le\coth(a_jT)/a_j$. On the complete physical negative band the two turns are at $4.671418\ldots$ and $6.230920\ldots$ and $T>11.96$, so both distances from the old cuts exceed $4.66$. There
$$
 G_j(t,t)\le\frac{(1+e^{-9.32a_j})^2}{2a_j(1-e^{-23.92a_j})}.
$$
The resulting factors, in order $k=0,1,2$, are

| Sector | Entire material interval | Entire negative band |
|---:|---|---|
| $m=3$ | $1.477199,\ 5.951365,\ 43.891156$ | $1.044581,\ 4.208250,\ 31.035734$ |
| $m=7$ | $1.639304,\ 12.929286,\ 205.554428$ | $1.159202,\ 9.142386,\ 145.348930$ |

These estimates control the material angular derivatives of the displayed fields. A full R510 strong step also requires the radial and mixed derivatives and the coupling to the higher angular indices.

[Directed calculation](2026-12-07-e68bc6c3-R487-transported-particular-traces.mjs) · [Numerical receipt](2026-12-07-e68bc6c3-R487-transported-particular-traces-receipt.json)

## Full meridional response to the southern metric and strong angular bounds

For the same physical $c_*,\nu_*,\kappa_*$ the [southern log-radius column](../results/R507-a-signed-phase-column-on-the-exact-annular-gauss-mean-level.md) has support $-2.5\le \tau-T_S\le-.05$ and equals $d=w_b^2\exp(4-1/(x(1-x)))$ there, $x=(\tau-T_S+2.5)/2.45$. It vanishes in an open neighborhood of each old cut and on the negative band. We estimated the true response $h_\nu$ to a unit increment of this control with the original R517 $\eta$ border. The selected fields use the [material response construction](2026-12-07-e68bc6c3-R487-material-phase-control-selection.py). For the weak forcing, the [directed shape clock](2026-12-07-e68bc6c3-R487-positive-metric-response-clock.mjs) bounds the value and first derivative of $d$ on every common physical interval. It retains the entire third-derivative remainder and the true zero extension. Substituting these two quantities in the meridional value and derivative rows gives the complete parameter derivative. The [validator](2026-12-07-e68bc6c3-R487-positive-metric-response-validation.py) retains the trial's genuine $\delta\eta$ and $\delta\kappa$, all original polar contributions, the center and the fixed-time gauge. It checks the full meridional weak residual on 31,503 closed intervals. The material angular test space is $0\le j\le m$.

| Sector | Whole weak residual | $\|h_{\nu,\mathrm{trial}}\|$ | $\|h_\nu-h_{\nu,\mathrm{trial}}\|$ | $\|h_\nu\|$ |
|---:|---:|---:|---:|---:|
| $m=3$ | $.000918639$ | $2.320920$ | $4.308946$ | $6.629865$ |
| $m=7$ | $.000918643$ | $2.182801$ | $2.840089$ | $5.022889$ |

All entries are outward upper bounds. The selected $\delta\eta$ are $-.0935242\ldots$ and $-.0862397\ldots$. Their errors in this table leave their signs unresolved. The largest residual contribution is on the southern positive region. The [run receipt](2026-12-07-e68bc6c3-R487-positive-response-at-the-lock-receipt.json) records the two binary selections, the complete clocks and the actual cap contributions.

Now $|\nu_*|<7.860204\,10^{-10}$. Inserting this response in the preceding resolvent estimate bounds the genuine fixed-$\nu$ Newton corrections at the lock. To bound their scalar component, retain the explicit constant $-c_*$ outside the Sobolev estimate and omit the external multiplier component. Material angular differentiation removes the explicit constant. For the parameter itself use $|\delta\eta_\nu|\le|\eta_{\rm trial}|+\|h_\nu-h_{\nu,{\rm trial}}\|/16$; the constant scalar and the multiplier have zero amplitude component. The original 27cdd physical negative band has $w>.9987$, with the same radius for the locked parameters since the southern profile vanishes there. The resulting true bounds are

| Quantity for the complete meridional Newton vector | $m=3$ | $m=7$ |
|---|---:|---:|
| Product norm $\|n_*\|$ | $6.828530\,10^{-8}$ | $5.718739\,10^{-8}$ |
| Physical amplitude $|\delta\eta|$ | $4.207949\,10^{-9}$ | $3.515389\,10^{-9}$ |
| $\sup|\delta v|$ between the old cuts | $1.005026\,10^{-7}$ | $9.332886\,10^{-8}$ |
| $\sup|\delta v|$ on the negative band | $7.109522\,10^{-8}$ | $6.602191\,10^{-8}$ |
| $\sup|\partial_\theta\delta v|/w$ on the negative band | $2.864293\,10^{-7}$ | $5.206717\,10^{-7}$ |
| $\sup|\partial_\theta^2\delta v|/w^2$ on the negative band | $2.115159\,10^{-6}$ | $8.288601\,10^{-6}$ |

The measured distance to $n_b-c_*1-\kappa_*e_\kappa+\nu_*h_{\nu,\mathrm{trial}}$ is bounded above by $4.743279\,10^{-9}$ and $3.109889\,10^{-9}$ respectively; this follows by multiplying the certified unit response error by $|\nu_*|$. The angular second derivative above is taken in the physical material coordinate. The covariant Hessian also contains a meridional derivative. The two weak Newton vectors each refer to their stated projected angular equations and leave the independent phase derivative open.

[Directed combination and trace constants](2026-12-07-e68bc6c3-R487-positive-response-strong-traces.mjs) · [Short price receipt](2026-12-07-e68bc6c3-R487-positive-response-strong-traces-receipt.json)

## Weighted curvature of the actual amplitude increment

On the full support $1/64\le T=\tau-T_S\le17/8$ the two physical log-radius controls are disjoint, so the locked southern perturbation is zero there. Starting at the calibrated $w_b(0)=1$, integrate the exact radial equation $(\log w_b)'=u$ in Q128. Partition $[0,17/8]$ into 8192 equal intervals and add the endpoints and every knot of the source and the two amplitude charts. The resulting 8733 closed intervals cover the entire support. On a cell $[l,r]$ the lower log-radius bound is its accumulated left lower bound plus $\min(0,(r-l)\inf u)$. The exponential gives a positive lower radius, usable on the full cell and every subcell. For $|c'_1|$ intersect the directed derivative bound on the same cell with the [previous complete bound](2026-12-07-e68bc6c3-R487-refined-amplitude-curvature-column-receipt.json) $2499.092$. Bisect nine further cells having a weighted upper price above $1900$. This gives
$$
 \inf_{\operatorname{supp}c_1}w_b>1.00086754,\qquad
 \sup |c'_1|/w_b^2<1833.044332 .
$$
Both extrema are computed on the same physical metric as the Newton vectors. The three amplitude shape costs, using the earlier bounds $|g|<1.234$ and $|c_1|/w_b<13.261$, therefore obey

| Maximum $j$ | $\sup |g\,\delta\eta|$ | $\sup |c_1\,\delta\eta|/w_b$ | $\sup|c'_1\,\delta\eta|/w_b^2$ |
|---:|---:|---:|---:|
| $3$ | $5.193\,10^{-9}$ | $5.581\,10^{-8}$ | $7.714\,10^{-6}$ |
| $7$ | $4.339\,10^{-9}$ | $4.663\,10^{-8}$ | $6.445\,10^{-6}$ |

The derivative costs vanish off the indicated support, and the log-radius primitive may have a constant northern tail. These are global strong metric prices for the original $\eta$ component of the projected true Newton step.

[Directed common-radius calculation](2026-12-07-e68bc6c3-R487-amplitude-weighted-shape-on-the-locked-field.mjs) · [Weighted-curvature receipt](2026-12-07-e68bc6c3-R487-amplitude-weighted-shape-on-the-locked-field-receipt.json)

## Transport of the signed singular directions

The [projected signed-source estimates](2026-12-07-e68bc6c3-R487-signed-source-on-the-two-actual-left-directions.md) give the true full-radial base bounds $2.585952\,10^{-8}$ and $3.398475\,10^{-8}$. The normalized $\eta$ coordinates of those solutions are bounded by $1.981211\,10^{-8}$ and $2.486505\,10^{-8}$, respectively. These bounds include the nodal complement, both actual raw caps and the chosen gauges. Insert these two separate bounds into the transport proof above. With $b$ the full base bound, $d=5.694558\,10^{-7}$ the operator change, $M$ the locked inverse bound, and $s=2.5419791\,10^{-13}$ the residual beyond the three displayed directions, the remaining full-radius correction has norm at most $M(s+db)$. The $\eta$ component of that term is bounded by one sixteenth of its norm. The southern control is multiplied by its actual selected response and error. The physical constant and the frozen auxiliary column have zero $\eta$ component.

| Maximum $j$ | True projected Newton $H^1$ product norm | $|\delta\eta|$ | $\sup|c'_1\delta\eta|/w^2$ | $\sup_{\{k<0\}} |z_{\theta\theta}|/w^2$ |
|---:|---:|---:|---:|---:|
| 3 | $3.264217\,10^{-8}$ | $1.602290\,10^{-9}$ | $2.937068\,10^{-6}$ | $1.006066\,10^{-6}$ |
| 7 | $3.908859\,10^{-8}$ | $1.814232\,10^{-9}$ | $3.325568\,10^{-6}$ | $5.651105\,10^{-6}$ |

The $\theta\theta$ column gives the angular coordinate derivative at every negative latitude. The meridional and mixed derivatives require additional estimates. The full meridional test space and physical $\eta$ normalization are the same on both sides of this transport.

[Directed evaluation](2026-12-07-e68bc6c3-R487-left-singular-particular-at-the-lock.mjs) · [Short receipt](2026-12-07-e68bc6c3-R487-left-singular-particular-at-the-lock-receipt.json)
