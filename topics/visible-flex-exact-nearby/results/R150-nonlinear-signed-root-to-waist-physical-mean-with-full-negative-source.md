# R150. Signed all-frequency transport of the genuine waist mean from the physical root, with the complete original negative source

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** Fix one true planar-waist member $Q$ of [NC](R150-nonlinear-exact-entire-root-collar-and-actual-129-port-quadratic-error.md) at $(\eta_0,\nu_*)$, with its actual world frame $E=(X,Y,N)$ and vertical $e_z=X(0)$. Let $r_*$ be its true turning radius and $L=\pi/2$. All $\Pi$ below are normalized *full* angular means; each scalar integrand dotted with $e_z$ is quarter-periodic. A variation $h=(h_1,h_2)$ in the original moving angle solves the complete inhomogeneous linearized negative Codazzi equation
$$
   h_r=D_QF(Q,\nu_*)h+\kappa\,\partial_\nu F(Q,\nu_*)+f,
              \qquad \mu(r)=\Pi_\phi h_2(r).                            \tag{1}
$$
Here $\kappa$ is the original compactly supported metric direction. No quarter-angle, waist planarity or mean constraint is presumed for $h$. For the material root outputs $\dot B,\dot C$ reconstructed from this same root variation, there is an exact signed identity
$$
 \boxed{\displaystyle
 \mu(0)=a_0 a_*\Pi_\theta(Y_z\dot B-X_z\dot C)_{r_*}
                                     +\int_0^{r_*}{\cal S}_r(f)\,dr .}   \tag{2}
$$
The source functional is displayed below. In particular the independent physical material root $\Pi_\theta\dot C$ has strictly negative coefficient in $(-1.214,-.453)$ in this actual waist row; all other root frequencies retain their signed pairings. The formula remains valid when the trial input solves only the old selected $Q_b$ linearized equation, with an additional explicit small error proved below. The endpoint is an actual ordinary waist mean; density normalizers or truncated mode identifications are not implicit.

## Body connection on the original moving circle

Put $a=a(r)$, $\xi=\beta/\gamma$, $m=\Pi_\phi v$, $S=u^2+Kv^2$, and $d=-\beta I S$. In the ordered body axes use $\widehat w\,z=w\times z$ (body-coordinate cross product). The two skew connection vectors in $E_j=E\widehat{\Omega_j}$ are
$$
 \Omega_\phi=(a/m,-a u/m,\xi v/m),\quad
 \Omega_r=(ad/m,-a(\gamma Kv+du/m),\xi dv/m-\beta u).                  \tag{3}
$$
These are the moving Gauss--Weingarten equations, obtained by multiplying the material angular equations of [HM](R150-nonlinear-turning-root-curvature-mean-from-quarter-holonomy.md) by $\Theta_\phi=v/m$ and adding material angular speed $\Theta_r=dv/m-\gamma u$ to the radial equations. They apply through $K=0$ without division by $\sqrt{-K}$. In fixed material angle instead $\Omega_\theta=(aC,-aB,\xi)$.

To retain the original source, for any instantaneous raw field with a radial velocity $\partial_r Q=F(Q)+f$, direct differentiation of (3) gives
$$
 \partial_r\Omega_\phi-\partial_\phi\Omega_r+\Omega_r\times\Omega_\phi
     = D_Q\Omega_\phi[f]
     =(0,-a f_1/m,\xi f_2/m)-(\Pi f_2/m)\Omega_\phi .                 \tag{4}
$$
For detail use $a_r=\beta a$, $\xi_r=-a^2\gamma K$, $m_r=\beta(1-\Pi S)m+\Pi f_2$ and $d_\phi=-\beta(S-\Pi S)$. The two unforced raw component velocities are
$$
   F_1=d u_\phi+m\gamma K v_\phi-\beta(1+S)u,\qquad
   F_2=d v_\phi-m\gamma u_\phi+\beta(1-S)v .
$$
In the first component the cross product is $-a\beta S/m$, cancelling $\partial_r(a/m)-\partial_\phi(ad/m)$ at $f=0$. For the second, the terms in $\partial_r(-au/m)$ containing $F_1$ cancel the differentiated $-a(\gamma K v+du/m)$ including its $u_\phi,v_\phi$ terms; the cross product there is $a\xi dv/m^2-a\beta u/m-a\xi vd/m^2=-a\beta u/m$. For the third the cross product is $a^2\gamma Kv/m$, cancelling the $\xi_r v/m$ term; the remaining transported and reaction terms cancel against $\partial_\phi(\xi dv/m-\beta u)$ using $F_2$. Thus only the velocity $f$ remains, exactly as on the right of (4). The first component of (4) also retains the independent $\Pi f_2$.

In (1) vary the two matrices by the full raw variation plus the genuine intrinsic variation, writing their body axial vectors as $a_j$. The base is flat. The linearized curvature is therefore
$$
 \mathfrak f=\partial_r a_\phi-\partial_\phi a_r+
                      a_r\times\Omega_\phi+\Omega_r\times a_\phi
              =D_Q\Omega_\phi[f].
$$
This includes the direct metric dependence of $\Omega_r,\Omega_\phi$ and of the evolution. It follows either by differentiating (4) or by differentiating its two product rules. In the moving spatial frame,
$$
          \partial_r(Ea_\phi)-\partial_\phi(Ea_r)=E\mathfrak f.           \tag{5}
$$
No handedness convention on the ambient frame remains in (5), since $E$ is applied to both sides of a body-coordinate identity.

Define $\Lambda(r)=-\int_0^L e_z\cdot E a_\phi\,d\phi$. The last term obtained by integrating $\partial_\phi(Ea_r)$ vanishes: $a_r$ is quarter-periodic and $E(r,L)=\mathrm{Rot}_{e_z}(L)E(r,0)$ from the actual original waist equivariance. Hence
$$
     \Lambda(0)=\Lambda(r_*)+\int_0^{r_*}\int_0^L e_z\cdot
                                      E\,D_Q\Omega_\phi[f]\,d\phi\,dr .
$$
At the planar waist $a/m=-1,\xi=0,u=0,X=e_z$, so $\Lambda(0)=L\mu(0)/a_0$, with its sign fixed. The exterior parameter support is $[1/20,9/50]$; $a,\xi$ have no direct parameter change at the waist or root. At the root evaluate the same $\Lambda$ in fixed material angle. Indeed the normalized $\Theta$ keeps $0,L$ fixed for every reflected instantaneous input. Changing its parameter-dependent parametrization in the angular equation adds to the differentiated angular form only $\partial_\phi(\Omega_\theta\,\dot\Theta)$ and the corresponding evaluated-coefficient factor (equivalently the Lie derivative of the connection one-form). More explicitly, with $b(\theta)=\Omega_\theta(\theta)$, the pullback is $b(\Theta)\Theta_\phi$. Its extra derivative is $\partial_\phi[b(\Theta)\dot\Theta]$. After multiplication by $E$ this is $\partial_\phi[E b(\Theta)\dot\Theta]$ since $E_\phi=E\widehat{b(\Theta)}\Theta_\phi$ and $\widehat b\,b=0$. Both endpoints vanish. Thus
$$
         \Lambda(r_*)=a_*\int_0^L(Y_z\dot B-X_z\dot C)\,d\theta .
$$
This proves (2) with the whole signed original moving source
$$
 {\cal S}_r(f)=a_0\left[\Pi_\phi\left(-{a\over m}Y_z f_1+
                         {\xi\over m}N_z f_2\right)
          -{\Pi_\phi f_2\over m}\,\Pi_\phi(e_z\cdot E\Omega_\phi)\right].  \tag{6}
$$
If desired the root row itself can be evaluated directly in moving variables as $-a_0\Pi_\phi[e_z\cdot E D_Q\Omega_\phi[h(r_*)]]$, with no inversion of a density chart. Every component includes both primitive and mean inputs according to its original definition. If a piecewise-smooth input has interior affine jumps $h(r_i+)-h(r_i-)=j_i$, integration of the jump in $\Lambda$ adds $\sum_i{\cal S}_{r_i}(j_i)$ to (2). All these identities first hold for smooth variations, and extend by the displayed bounded pairings to limits in the respective source and trace norms.

## Physical coefficient, exact period layer and weak receiving norms

From HM, $.397<X_z\le1$ throughout the genuine root circle, $a_*\ge a_0>1.06868$ and $a_*<1.107$, $a_0<1.095973$. Hence $-a_0a_*\Pi X_z$ is strictly between $-1.214$ and $-.453$. The other signed integrals in (2) include the actual full $\dot B$ and $P_\perp\dot C$. For instance $\|P_\perp X_z\|_2\le(1-.397)/2$ by the variance bound for a function in that interval; no angular mode has been removed from the observable. If $f=0$ and the physical root data are held fixed, $\mu(0)=0$ exactly, including along the supported genuine metric direction of NPTRUE. If the actual quarter-period conjugacy class is preserved, the material root functional itself vanishes by invariance of the quarter angle and its calibrated sign. Formula (2) in addition applies to arbitrary linear responses before their period is prescribed.

The unweighted bounds from OT/HM on the whole true negative interval are $a\le1.107,\ |\xi|\le.298,\ |m|>.735,\ |u|<3.1,\ |v|<7.01$. Thus $\|\Omega_\phi\|<5.671$. Let $w=(-aY_z,\xi N_z)/m$ in (6). Then $|w|\le1.507$ since $(Y_z,N_z)$ are coordinates of the same unit vector, and (3) gives
$$
 |w_\phi|\le
 \sqrt{(a/|m|)^2[(\xi v/m)^2+(a/m)^2]+
       (\xi/m)^2(a/m)^2(1+u^2)}<5.238 .
$$
Consequently, with the ordinary inhomogeneous physical angular Sobolev weights and normalized circle,
$$
 |{\cal S}_r(f)|\le10.2\|f\|_{L^2_\phi},\qquad
 |{\cal S}_r(f)|\le14.5\|f\|_{H^{-1}_\phi}.                           \tag{7}
$$
For the second use $1.095973[\sqrt{1.507^2+5.238^2}+5.671/.735]<14.5$. The independent mean of the source costs through its actual $H^{-1}$ constant-mode norm. Thus (2) can be used throughout the turning interval and for raw strict or terminal source windows.

## Transfer from the original selected off-shell linear equation

This last comparison is quantitative at the actual selected metric. Suppose the same $h$ solves instead $h_r=D_QF(Q_b,\nu_*)h+\kappa\partial_\nu F(Q_b,\nu_*)+g$ for the original repaired trial $Q_b=Q_0+\delta_*Z$. Use the true root and waist functionals above with the raw input $h$, and use (6) on the given $g$. Write $c=.2333968743003$. Their discrepancy is bounded by
$$
 \boxed{\quad |\mathrm{error}|<
          .0083\|h\|_{L^2([0,r_*];L^2_\phi)}+.00099|\kappa| \quad}       \tag{8}
$$
when the right side is nonzero; zero inputs have zero discrepancy. This is an additive bound for arbitrary original selected linear solutions with the stated raw norm, retaining all signs in the computed row.

Indeed $D_QF(Q_b)h-D_QF(Q)h$ is inserted as an actual source in (2). Use the exact divergence representation NPTRUE.2, $B=2.122,\ G=7(1.061)$. On any common full-state radius $M$, for $\epsilon=\sup_\phi|Q_b-Q|$, the $L^2\to H^{-1}$ operator difference is bounded by $[(\pi/4+1+6)BM+2G]\epsilon$. This follows by expanding the two drift and two independent-mean terms of the flux differential, then the cubic mean-reaction derivative exactly as in NPTRUE. On the strict window take $M=3.59,\epsilon=1.345\,10^{-6}$. On the remaining length $\le.005$ use $M=7.67,\epsilon=5.5\,10^{-5}$: OT bounds the two differences against the selected trial by $1.64\,10^{-6}$ and $5.4\,10^{-5}$ before adding the separate raw transfer. The two pointwise multipliers in the corresponding windows are below $75(1.345\,10^{-6})$ and $143(5.5\,10^{-5})$. Cauchy--Schwarz in the *disjoint* windows followed by (7) costs
$$
 14.5\sqrt{c[75(1.345\,10^{-6})]^2+.005[143(5.5\,10^{-5})]^2}
                     \,\|h\|_{L^2_rL^2_\phi}<.0083\|h\|_{L^2_rL^2_\phi}.
$$
The difference of the two complete direct metric sources vanishes off $[1/20,b]$, and on that support has $H^{-1}$ norm at most $388(1.345\,10^{-6})$ from NPTRUE. Multiplication by $14.5(.13)$ costs $<.00099$. This covers the conversion of a possibly non-flat old column to the genuine, signed negative physical mean receiver. It gives no bound for an absent raw $L^2_rL^2_\phi$ input. The material root readout in (2) is the derivative at $Q$ applied to this $h$, so interpreting a separately frozen $Q_b$ material-chart output requires its own chart transfer.

The identity pays one complete negative physical row of the coupled problem. The remaining independent waist shape, positive bulk and outer boundary, phase and prescribed common-world conditions still require their simultaneous match.
