# R842. A finite full-width meridian change, its complete closed-ring correction, and the surviving radial equation

R841 controls arbitrary angular data on designated circles of the R750 reference. Here there is an actual changed profile, exact on two-dimensional open material platforms, and a correction on every closed material circle including both U arcs and all four slope shoulders. We keep the same R743 source metric, the two R750 prescribed open sets, and their true material labels. All exact statements in §§1–3 refer to the specified rigid late reference. Coupling to a nonzero previously fitted surface is described in §4.

## 1. A nonzero physical meridian with the original end point and frame

Use the source frame and genuine arclengths $(u,s)$, not a flattened computational mesh. Set $T=\gamma'$, $T'=kn$, $n'=-kT$ and let $P$ be the period of the simple clockwise source ring. The reference strip is
$$
 Z=(x_0,\gamma-Q_0 n),\quad x_0'=\cos\theta_0,\quad Q_0'=\sin\theta_0,\quad
 g=du^2+h_0^2ds^2,\qquad h_0=1+kQ_0 .
$$
Apply the proper rigid R750 motion afterward at each phase. The closed interval $|u-.685|\le .065$ lies inside the real .602-to-.776 fillet and its straight-turn law has exactly constant derivative $\kappa=\pi/(2\cdot.174\cdot.998)\in(9.04,9.06)$. Write $v=u-.685$. On $v>0$ put
$$
 b_i(v)=\bigl(1-((v-d_i)/w_i)^2\bigr)_+^4,\quad
 (d_1,w_1)=(.018,.009),\quad (d_2,w_2)=(.047,.012),
$$
where the positive part is taken before the fourth power. Extend each function oddly to $v<0$. All joins have three continuous derivatives and a genuine zero neighborhood separates the two pulses and the central label. Let $\mu_i=256w_i/315$ be its positive-half mass. For every $|t|\le .003$ set $\theta_t=\theta_0+t b_1+a(t)b_2$. Determine $a$ by
$$
 \int_0^{.065}\{\cos(\kappa v+t b_1+a b_2)-\cos(\kappa v)\}\,dv=0 .\tag{1}
$$
On the first support the magnitude of the derivative in $t$ is at most $.246\,\mu_1$, on the second and $|a|\le .002$ the negative derivative in $a$ has magnitude greater than $.30\,\mu_2$. Indeed $\kappa v$ ranges respectively from $.009\kappa$ to $.027\kappa$ and from $.035\kappa$ to $.059\kappa$, keeping both sines positive. At $a=0$ the residual has magnitude at most $.246\mu_1|t|$. Both faces $a=\pm.62|t|$ are within the stated box and bracket zero, since $.62(.30)\mu_2>.246\mu_1$. Thus there is one root there, $a(0)=0$, $|a'|<.62$, and the root is smooth in $t$ with the actual nonzero derivative just proved.

Integrate $(x_t',Q_t')=(\cos\theta_t,\sin\theta_t)$ from the original left hard neighborhood. In the constant-turn part its direction in the center frame has even cosine and odd sine. The sine displacement integrates to zero, and (1) makes the complete cosine integral the original one. Therefore at the right the *position* and the complete frame return to the original values. Both ends contain open collars of exact coincidence, including both derivatives. The whole curve is parametrized by the same material $u$ and has exact unit speed. The endpoint-integral perturbation anywhere has norm at most $2(\mu_1|t|+\mu_2|a|)<.000081$. Since $\max|b_i'|=8(6/7)^3/(\sqrt7 w_i)<1.905/w_i$, the support disjointness gives $|\theta_t'|<9.06+1.905(.003)/.009<9.70$. On the changed support $x_t'>.2$ and $Q_t'>0$, since the original patch stays strictly inside the first quadrant with more than $.01$ angular margin.

The first actual shell position is $Z_t=(x_t,\gamma-Q_t n)$. Throughout the entire closed ring
$$
 E_t=1,\qquad F_t=0,\qquad G_t-h_0^2=k(Q_t-Q_0)\{2h_0+k(Q_t-Q_0)\}. \tag{2}
$$
On every genuine open straight-material portion $k=0$, all three equations hold on a **two-dimensional open strip** at every $u$. The normal curvature along the meridian changes for $t\ne0$ on the first bump where $b_1'\ne0$, so the shape has genuinely changed, even with material registration. The curved shoulders and the two U arcs retain the complete error (2). With $t=t_*\lambda$, any fixed $0<t_*\le .003$ gives the whole requested phase interval, including the unmodified source at $\lambda=0$.

## 2. Every latitude of the true ring, including the curved shoulders

Let $K(s)=\int_0^s k$, $k_T=K(P)=-2\pi$, $D(Q)=P+k_TQ$ and $\zeta_Q(s)=(s+QK(s))/D(Q)$. The R743 planar tube of radius $.18$ and the true fillet bound $|Q_0|<.112$ leave a margin for $|Q_t-Q_0|<.000081$; $1+kQ>0$. All these expressions use the actual material angle. Let $s_Q$ be the lifted inverse on $\mathbb R$ with $s_Q(\zeta+1)=s_Q(\zeta)+P$ and fix one constant planar origin $O$. Define
$$
 y(Q,\zeta)=\{\gamma(s_Q)-Q n(s_Q)-O\}/D(Q).
$$
Its $\zeta$ derivative is $T(s_Q)$, of unit norm. The following real scalar can be integrated in the original geometry:
$$
 C=k_TP/2-\int_0^P K(s)\,ds,\qquad
 B(Q)=\int_0^1 y_Q\cdot y_\zeta\,d\zeta=C/D(Q)^2.                 \tag{3}
$$
Indeed $s_{Q,Q}=(k_T\zeta-K(s_Q))/(1+kQ)$, with the second subscript denoting the fixed-$\zeta$ derivative. The term from differentiating the denominator integrates to zero by $\int y\cdot y_\zeta=0$. Substitution $d\zeta=(1+kQ)ds/D(Q)$ and $\int Kk=k_T^2/2$ gives (3). This proof also covers $C=0$.

Set $D_0=D(Q_0),D_t=D(Q_t)$ and
$$
 b=\frac{C(Q_0-Q_t)}{D_0D_t},\quad
 W=(x_t,O+D_0y(Q_t,\zeta_{Q_0}(s)+b)).
$$
The $\zeta$ lift accommodates either sign of $b$. The new position is exactly $Z$ in both hard neighborhoods with matching six jets. Everywhere $W_s=(0,h_0T(s_{Q_t}))$, so $|W_s|^2=h_0^2$ on *every* shoulder without a small-amplitude approximation. The full circulation $\int_0^P W_u\cdot W_s\,ds$ is also exactly zero. To see this, divide the integral by $D_0^2$, change variable to $\zeta=\zeta_{Q_0}(s)$, and use (3). The motion of the argument at fixed material label contributes $\int_0^1\zeta_{Q_0,u}(s_{Q_0}(\zeta))d\zeta=-Q_0'B(Q_0)$; this follows from $(K-k_T\zeta)Q_0'/D_0$. The size derivative contributes zero by periodicity. Thus the full answer is $Q_t' B(Q_t)-Q_0' B(Q_0)+b'=0$. Here $b'=C(Q_0'/D_0^2-Q_t'/D_t^2)$, including when either derivative vanishes. A change of the material origin only changes the phase convention consistently.

## 3. Closing the mixed component pointwise to second order on the entire ring

Put $J=W_u\cdot W_s$. At every changed radius take the actual spatial axial displacement
$$
 \xi(u,s)=-\frac{1}{x_t'(u)}\int_0^s J(u,\sigma)\,d\sigma,\qquad Y=W+\xi e_x . \tag{4}
$$
Take $\xi=0$ on the rest of the source. Division occurs only in the true inner fillet where $x_t'>.2$ and the integrand is zero on open neighborhoods of both joins. The preceding full period computation makes $\xi$ periodic as an actual function, with matching first and second derivatives. There are enough derivatives: the radial angle perturbation is $C^3$, its integral is $C^4$; the original smooth profiles, inverses and fixed angle integrals supply the derivatives in (4). Thus $Y$ is at least $C^2$ with the same two physical hard collars.

Without throwing away any term the metric becomes
$$
 |Y_s|^2=h_0^2+\xi_s^2,\qquad Y_u\cdot Y_s=\xi_u\xi_s,\qquad
 |Y_u|^2=|W_u|^2+2x_t'\xi_u+\xi_u^2.                              \tag{5}
$$
In particular on every material shoulder of either sign and on both U arcs, angular and mixed errors are uniformly $O(t^2)$ including their compact zero extension. The radial term may already differ to first order. These estimates follow from actual derivatives on the compact product of the $t$-interval, a closed radial strip and a circle, and $\xi|_{t=0}=0$. When the nonlinear mixed component is to be observed, the product in (5) must be retained.

One may also set the angular component *exactly* again for the same complete spatial ring. Let $a=|Y_s|=\sqrt{h_0^2+\xi_s^2}$, $D_Y=\int_0^P a$, $\eta_Y(s)=D_Y^{-1}\int_0^s a$, and $\rho(u,s)=\eta_Y^{-1}(\zeta_{Q_0}(s))$ using its unique lifted branch. With $O_3=(x_t,O)$ put
$$
 F=O_3+\frac{D_0}{D_Y}\{Y(u,\rho)-O_3\}.                           \tag{6}
$$
The positive derivative of $\eta_Y$ gives an orientation-preserving full-period material map for every $u,t$. Equation (6) restores $|F_s|=h_0$, including all seam limits. Because $a-h_0=\xi_s^2/(a+h_0)$, both $D_Y-D_0$ and $\rho-s$ are uniformly $O(t^2)$ with the radial and angular first derivatives needed for the mixed metric. Hence $F_u\cdot F_s=O(t^2)$ across the *entire* annulus. No assertion of zero final mixed circulation after (6) is needed. Its exact residual and the true radial residual are obtained directly from derivatives of (6). This differs from imposing only three weighted means or correcting one disc-center sample. If the geometry is represented numerically by one quintic interpolant of sampled positions, all three residuals of that interpolant must be evaluated.

An independent compact correction exists on each flat material rectangle. For smooth compactly supported $m(u,s)$ with $\int m\,ds=\int s m\,ds=0$ at each $u$, set $b_*=\int_{-\infty}^s m(u,v)dv$, $a_*=-\int_{-\infty}^s(s-v)m_u(u,v)dv$, $f_*=a_{*,u}/L$ where $L=-\theta_0'$ is the nonzero true normal curvature. For $V=a_*Z_u+b_*Z_s+f_* n_*$ on $k=0$, R841 (1) gives $\delta E=\delta F=0,\ \delta G=2m$ throughout that two-dimensional rectangle. These moment conditions make all three velocities compact; two ordered unit-mass bumps correct any prescribed two scalar moments because their first moments differ. With both endpoints of a straight material line fixed in the original pose, exact unit speed still forces the whole line straight by equality in the chord bound. For any perturbed arc $A(s)$ with unit reference tangent $e$ the exact accounting is $\int|A_s-e|^2=\int(|A_s|^2-1)+2[L_s-e\cdot(A(s_1)-A(s_0))]$, where $L_s=s_1-s_0$. This explains why the shoulder corrections and their position terms must remain on the complete ring.

## 4. Quantities retained for the full closed shell

The raw changed meridian strip also has a useful normal-tube check. Its two-sided normal parameters $(u,s,r)$ give $X=x_t+r\sin\theta_t$, planar offset $z=Q_t-r\cos\theta_t$. At fixed $r$, $X_u=\cos\theta_t(1+r\theta_t')>0$ on the changed supports for $|r|\le .1$. At fixed $X$, $z_r=-1/\cos\theta_t<0$. Thus two distinct layers cannot meet wherever they project to the same $X$, and the source planar tube gives a unique $s$. The bound $|z|<.18$ follows also directly: before and after the original smoothed round start its flat-end comparison with the circle of curvature $\kappa$ changes $Q_0-(1-\cos\theta_0)/\kappa$ by less than $2(.0015)(.174)$, by integration on the two end intervals. Thus $Q_0+.1|\cos\theta_0|<.113$ on the fillet, and on the perturbed support the extra error is less than $.000081+.1(.003)$. This verifies the actual local raw layers, not the remote sheets of an unverified target surface.

There is a quantitative conditional way to carry a strict whole-source tube margin through even (6). Extend $F-Z$ as an ambient vector displacement in the tube coordinates of the original late fillet. Use the inverse of $u\mapsto x_0(u)$ on a slightly larger compact interval, the inverse of $(s,z)\mapsto\gamma(s)-zn(s)$ for $|z|<.18$, and a smooth cutoff equal to one for $z=Q_0(u)$ and supported where $|z-Q_0(u)|<.01$. Use a slightly larger radial cutoff equal to one on the support. The two physical sides have disjoint such reference supports; their rigid conjugates use identical bounds. This defines an explicit spatial $C^2$ displacement $H_t$, zero at $t=0$. Define $M$ as one plus the supremum of $|\partial_tH_t|$, $\|D\partial_tH_t\|$, and $\|D^2\partial_tH_t\|$ over these compact supports and $|t|\le .003$, extended by zero. These are finite constants of the given one-dimensional integrals and positive inverses. For $0<t_*\le\min(.003,.001/M)$ all three changes are at most $.001$ on the full interval $t=t_*\lambda$.

For a full original surface of reach $\tau_0$ transported by the *same* ambient map $I+H_t$, the two ordered signs of all normal chords are controlled: the displacement chord grows by at least $(1-\epsilon_1)|d|$, its normal projection at the new foot is bounded by $(1+\epsilon_1)|d|^2/(2\tau_0)+\epsilon_2|d|^2/2$. Use the old tangent/normal decomposition and the second-order remainder of the ambient map on the straight chord. This proves the new tube lower bound $(1-\epsilon_1)^2/((1+\epsilon_1)/\tau_0+\epsilon_2)$, with $\epsilon_j=\|D^jH_t\|_\infty$. For a certified complete source-like shell of reach $.1$ this is $>.0996$ for $\epsilon_1,\epsilon_2\le .001$. The reference-bound argument only applies if every unperturbed piece is the corresponding image under this ambient map. In particular it supplies no positive lower bound for a R750 nonzero-phase transition that is itself still unknown.

The common material source at phase zero is exactly the old closed shell, with its original metric, tube and smooth seams. The prescribed grasp and support points on both hard pieces remain precisely in their R750 physical poses. A per-point bound $\epsilon_0$ adds at most $2\epsilon_0$ to the diameter of the union over actual phases, while keeping these specific marked-point distances unchanged. Thus the original strict inequalities for a *proved* complete reference transfer whenever their margins cover $2\epsilon_0$; for an unknown transition the complete union diameter, both support tests, reach $\ge .03D$, every near pair, every far pair and the fixed source $g$ are still required. The original all-phase tests remain on the actual position, not on the meridional comparison alone.

For the full-field problem, adjoin to every R841 physical field the four material displacements $Z_t-Z,\ W-Z_t,\ Y-W,\ F-Y$ in the correct world frame, plus complete compact two-variable material velocity functions. At zero new amplitudes the complete R841 position, its original control columns and historical fees are preserved. With coefficients $(1,1,1,1)$ the sum is (6) on the rigid reference. On a genuine old physical field $B$, write the net addition $V$. Every observed entry is
$$
 (B_i+V_i)\cdot(B_j+V_j)-g_{ij},
$$
including separately the two signs of curvature and both ordered normal-ball inequalities, which depend on the actual six jets. No cancellation relative to $Z$ is silently used relative to $B$. In particular only the raw sweep has the exact platform conclusion of (2); the full periodic correction can move the old platform endpoints. Fields and all controls on both material halves enter four complete grid observations and both actual shells. An integral identity of the smooth model is not a substitute for the true residual of the finite position representative.
