# R2338. All fixed initial metric directions near the actual thick movie

**Theorem on the actual data.** There are centers $Q$ arbitrarily close to the R2151 sphere $P$ in $C([0,1];C^2)$, with $Q_0=P_0$ exactly, for which every continuous tensor path $H$ with $H_0=0$ is physically realizable to first order in the uniform metric norm. The *same* center works for all $H$. The starting metric is always $g=P_0^*e$. Both $Q$ and its sufficiently small realizations may be taken to have reach $>.33066$, material displacement $>.663$ and image separation $>.065$. They have the full original parameter and time domains.

**A numerical margin for all the omitted directions at once.** Use the outward orientation. For $W=\operatorname{diag}(1,1,.12)$, [R2176](R2176-the-full-reach-gate-for-the-embedded-angular-solution-reduces-to-its-principal-curvatures.md) gives
$$
 |WP|<1.989,\qquad n\cdot WP>.11476+.3308\, n\cdot Wn>.15445 .
$$
Cut at $z=\pm.2$ using the open saddle bands of R2319. In the upper chamber the entire spherical cap $|e+e_3|\le.06$ is missed by $n$ since
$$
 e\cdot WP\le -.024+.06(1.989)<.096 .
$$
In the middle chamber either vertical cap gives $e\cdot WP\le.024+.06(1.989)<.144$. Reflect the upper argument in the lower chamber. Thus even in the middle there is more than $.010$ of scalar separation. This argument does not replace the weighted norm by the unweighted height.

By [R2351](R2351-all-nonnegative-curvature-points-of-the-entire-physical-movie-share-one-outward-sign.md) the required signed normal is exactly $n$ on **every** component, including the rank-one limits. The other principal curvature is strictly negative on the compact nonnegative set and remains so there with a uniform margin. There are no flat points. Thus the second test of [R2322](R2322-avoiding-characteristic-parabolic-arcs-at-every-positive-time-while-keeping-the-initial-sphere.md) holds on the full motion, irrespective of the outer positive curvature integral. In particular a small perturbation need not preserve each separate component. Apply its analytic approximation only at positive times, with vanishing error at zero. With this one choice of $Q$ one obtains genuine movies $Y^\epsilon_0=P_0$ with
$$
 \|Y^\epsilon-Q\|_{C([0,1];C^2)}\longrightarrow0,\qquad
 \|G(Y^\epsilon)-G(Q)-\epsilon H\|_{g,\infty}=o(\epsilon).
$$

The geometric assertions follow by the compact contact-pair argument of R2330, R2245's $.3308$ tube, and R2194's $D_0<3.30655$, $.6636545$ and $.0653545$ displacement bounds. The first margin still gives $.33066>.1D_0$. The two coarser levels of R2142 may be kept unchanged since the initial map is identical. Take $Q$ so close that the third-level comparisons on the original finite grids persist and the whole error stays below $7.401$ ppb by R2259. For $H=g-G(Q)$ the true whole error becomes $(1-\epsilon)\|H\|_{g,\infty}+o(\epsilon)$. A positive starting error can be imposed by closeness to $P$ using R2310. This conclusion is stronger in its choice of directions than the active-set descent on $P$, but it concerns nearby centers. It gives no explicit radius of attainable increments, and does not make a new solver-tolerance claim.
