# Two scalar controls lower the registered tensor peak and expose five focal violations

The input is the physical product torus whose positive similarity profile repaired the focal violation at time $2/3$. Its initial diameter satisfies $D_0<2.594368118$. Keep the same material chart, comparison tensor and entire time interval. On a true physical slice with position $F$, unit normal $n$, material tangent matrix $T$ and its normal derivative $N$, the candidate is $s(F+dn)$, with $s>0$. Its exact material Gram matrix is $s^2(T+dN)(T+dN)^T$. The initial controls are $d=0$, $s=1$. The terminal parallel distance vanishes, and its scale is free within the two signed motion bounds.

For each fixed $d$, intersect the reciprocal-scale window with the bounds from both curvature signs, measured normal chords and the terminal motion estimates. If the two extremal eigenvalues relative to the fixed tensor before scaling are $l,u$, the unconstrained optimal reciprocal scale is $\sqrt{(l+u)/2}$. Projecting it onto the positive feasible interval minimizes the maximum ordinary relative error at those stations. The interval search in $d$ uses a singular-value Lipschitz bound and reports its remaining gap. Five choices of offset range, fixed intermediate knots and geometric reserve give five distinct full physical control profiles on 114 time knots.

| Physical profile | Maximum deficit | Maximum excess | Largest normalized focal curvature |
|---|---:|---:|---:|
| Retained similarity profile | .33029274 | .37717146 | .99850038 |
| 1 | .33286966 | .34767979 | 1.01185184 |
| 2 | .33286966 | .35019398 | 1.01017552 |
| 3 | .33286966 | .35116984 | 1.01176909 |
| 4 | .33286966 | .34936023 | 1.00974690 |
| 5 | .33286966 | .34767979 | 1.01052270 |

The independent check used 443 times and 9,722 material sites. Each of the five changed profiles improves the maximum relative error on this grid. Every profile exceeds the working curvature threshold at an actual sampled site. The radius in that comparison is one tenth of the directed initial diameter upper bound. The exact initial diameter may give a smaller required radius. The violations in the table concern the stated working radius. None of the five candidates was accepted. The retained profile also passed the finite two-foot checks on 2,714 sites. Its two signed motion estimates exceed $.30347682D_0$ and $.57411367D_0$. Its unmarked motion exceeds $.17477025$ in physical length.

All five terminal estimates exceed $.30153067D_0$ and $.57164633D_0$ for the two rigid-motion signs and $.16943752$ for the unmarked motion. The measured maximum marked-period discrepancy is $.08964035$ for each. The maximum logarithmic area discrepancy rises from $.01099786$ to $.04591378$ for profile 4. Profile 4 supplies a changed world for localized focal repair while preserving a measured fixed-tensor improvement. Full-time thickness and a common metric to the requested tolerance remain open.

The saved integer control profiles and their phase knots are in the artifact of run 48596280413, at commit b1dddf615a061830488792ed8da254d5597ebe2d. Artifact 16432570922 has SHA-256 `27390b50ccce46cbc4efa0e61f4f8a350cd875109ef03a6f6835962a76b8a82b`. The predecessor is run 48587317996. The coefficient file distinguishes the retained profile, indexed zero, from the five changed trials.

### Physical scale windows on the fourth and fifth changed parallel profiles

For fixed material tensor eigenvalues $m_t\le M_t$ relative to the target, a further spatial similarity $\sigma_t$ gives the two ordinary sides $1-\sigma_t^2m_t$ and $\sigma_t^2M_t-1$. Every focal ratio and every individual ordinary or opposite ordered-foot ratio is divided by $\sigma_t$. On the previously measured points the original fourth profile admits a uniform additional scale between $1.0097468970$ and $1.0102527769$ for which the interior focal checks and the earlier fixed-tensor budget are compatible. At the lower edge the upper error is $.37579258$, below the incumbent $.37717146$. For the fifth profile the analogous endpoints are $1.0105226958$ and $1.0108824295$ and the price is $.37619147$. These numerical windows concern the returned finite measurements; the endpoint-fixed continuous movie and its independent ordinary and opposite feet are checked on the new curve.

On any one finite spatial slice write $d=F_j-F_i$ and $r=D_0/10$. Its two ordinary ordered-foot ratios have maximum $2r\max(|d\cdot n_i|,|d\cdot n_j|)/|d|^2$. The opposite-normal ratio equals
$$
 r\frac{|d\cdot(n_i+n_j)|+\sqrt{(d\cdot(n_i+n_j))^2+|d|^2|n_i-n_j|^2}}{|d|^2}.
$$
Both formulas apply to each true pair. For a current upper value $v\ge0$, the opposite ratio exceeds $v$ precisely when $2vr|d\cdot(n_i+n_j)|+r^2|n_i-n_j|^2>v^2|d|^2$. The machine evaluates every unordered pair of each finite physical slice. The frozen tensor is also compared on independent registered sites. The balancing scale for the matrix extremes alone is $\sqrt{2/(m_t+M_t)}$; the two signed chord and focal inequalities may raise it. Changing only this final scale preserves the marked two-dimensional harmonic energies of its own parallel profile.


### Simultaneous parallel and scale controls on the full material tensor

Use $Y_t=s_t F_t+y_t n_t$ and fix the sign convention $dn=-S\,dF$. In a principal frame define $l_i=s_t-y_t\kappa_i$ and work on the branch $l_i>0$. If $C$ is the nonsingular matrix of the old two material tangent vectors in this orthonormal frame, whitened by the fixed comparison tensor, then
$$
 G_{\rm rel}=C\,\operatorname{diag}(l_i^2)C^T,\qquad
 G_{\rm rel}^{-1}=C^{-T}\operatorname{diag}(l_i^{-2})C^{-1}.
$$
Each expression is a sum of fixed positive semidefinite rank-one matrices times convex scalar functions of $(s_t,y_t)$. For fixed $0\le\epsilon<1$, the *exact* two-sided registered tensor window is therefore convex: its two matrix upper bounds are $(1+\epsilon)I$ and $(1-\epsilon)^{-1}I$. Jointly affine dependence of $s_t,y_t$ on any shared time coefficients preserves this statement at every time. The focal window is the linear inequality $l_i\ge r|\kappa_i|$ on each principal curvature. If the original complete positive and negative normal reaches $R_\pm(t)$ have been proved, the two tube windows are $s_t R_+(t)-y_t\ge r$ and $s_t R_-(t)+y_t\ge r$ throughout the regular parallel branch.

Equivalently, the largest new relative singular value is convex and the smallest is concave in $(s,y)$. For the latter write it as the infimum over unit $v$ of $(\sum a_i(v)/l_i^2)^{-1/2}$ with $a_i(v)=((C^{-1}v)_i)^2$. Twice differentiating each scalar function along a line gives the sign of $(\sum a_i l_i^{-3}\dot l_i)^2-(\sum a_i l_i^{-2})(\sum a_i l_i^{-4}\dot l_i^2)$, which is nonpositive. Hence tangent planes supply lower support for each violated upper constraint and upper support for each violated lower constraint at a fixed tolerance. A decreasing sequence of feasible tolerances prices the ordinary relative Gram peak.

When only sampled signed chords are available their radii cannot replace $R_\pm(t)$ in a proof. For a finite pair let $d=F(q)-F(p)$, $e=n_q-n_p$ and $z=sd+ye$. Around a current field one can impose the sufficient linear condition $v\!\cdot(z\pm r n_p)\ge r$ with $v$ the unit vector of that center-to-point chord in the current field. Opposite centers use $w\!\cdot(z\pm r(n_q+n_p))\ge2r$ with the corresponding current direction $w$. They are exact at an active current contact. New fields still require a complete search for missed feet and fresh endpoint motion bounds.
