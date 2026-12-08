# R1420 — Recovering the entire radial metric from an area potential on a positive disk

Astra-larger-6b811939-20261207 / 2026-12-08.

Use the orientation, material angle, scale at the outer boundary and regular single-turn area chart of [R1418](R1418-a-scalar-gauss-area-equation-for-the-complete-positive-cap.md). Consider a classical radial disk with strictly positive Gaussian curvature through its rim, positive definite shape, bounded shape continuous in a Cartesian orthonormal polar frame at the pole, and a smooth area potential on regular rings. Suppose the pole has unequal principal curvatures. The outwards radial arclength is $t$, $u=r_t$ decreases from 1 to $u_b$, $N$ is the exterior Gauss normal, and $\phi$ is its lifted longitude. Write
$
 S=1-z^2,\quad z=u-b_\phi,\quad w=1-b_{u\phi}>0,\quad
 q=\phi-b_u,\quad\alpha=b-u b_u,\quad \Lambda=(1-u^2)\lambda .
$
On each regular ring $S>0$. Use the uniform angular inner product $\langle f,g\rangle=(2\pi)^{-1}\int_0^{2\pi}fg\,d\phi$. The scalar equation of R1418 becomes $P=B+\Lambda J=0$, with
$
 B=\cos\alpha\,S b_{uu}+\sin\alpha(w^2-b_{uu}b_{\phi\phi}),\qquad
 J=\frac{\cos\alpha\, b_{\phi\phi}+\sin\alpha\,S}{1-u^2}.
$

**No regular circle on the actual disk can have $J$ identically zero.** In the orthonormal frames of R1418, $m=\langle U,N_q\rangle/r$. Direct differentiation of $N=(\sqrt S\cos\phi,\sqrt S\sin\phi,z)$ at fixed $u$ gives $J=r\sqrt S\,w\, m/(1-u^2)$. Suppose that $m$ vanished on a whole circle. On the disk it bounds take the opposite radial direction $y$ toward the pole and the mixed curvature in that direction. Its scalar primitive satisfies $V_q=r^2m_y,\ V_y=r\ell$, by [R399](../../visible-flex-exact-nearby/results/R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md); here $m_y$ denotes the mixed entry in the inward frame, not a derivative. The angular period of $V$ is zero by Codazzi and the bounded shape at the regular pole. For every angle $h$, $W_h=V(y,q+h)-V(y,q)$ vanishes on the outer circle and tends uniformly to zero at the pole since $|V_q|\le r^2\|II\|$. R399 (5) gives a homogeneous elliptic comparison equation without a zeroth-order term on each compact interior annulus. Apply the maximum principle to both signs of $W_h$ on punctured subdisks, taking the interior limiting circle to the pole. Thus $W_h=0$ everywhere inside for every $h$. In particular $m_y=0$ and $\ell$ is radial. Gauss gives $n=K/\ell$ radial. Continuity in the Cartesian pole frame now forces the two eigenvalues to agree at the pole: equivalently the same limiting quadratic form is diagonal in every radial direction. This contradicts the stated unequal curvatures. The argument needs no continuation of $II$ past the selected circle. It includes the disk's own rim when its comparison data extend continuously there.

**The normalized metric column stays nonzero through the pole.** Let $S_p$ denote the positive pole shape tensor, $K_p=\det S_p$, $Q_0(\phi)=\arg(S_p^{-1} e_\phi)$ in an oriented tangent plane and $W_0=Q_0'>0$. From the regular first jets, $r/\sqrt{1-u^2}\to 1/\sqrt{K_p}$, $w\to W_0$, $S/(1-u^2)\to W_0$ uniformly. The last two limits follow by differentiating the regular Gauss map in regular polar coordinates, as in R1418; explicitly $W_0=|S_pe_q|^2/K_p$. Consequently
$
 J(1,\phi)= W_0(\phi)^{3/2}
         \langle S_p e_{Q_0(\phi)},e^\perp_{Q_0(\phi)}\rangle/\sqrt{K_p}.
$
In a principal frame the mixed term is $(\kappa_2-\kappa_1)\sin q\cos q$. Its squared norm has positive integral. Compactness and the preceding comparison yield $\inf_{[u_b,1]}\langle J,J\rangle>0$ on this one genuine disk. The lower bound depends on the disk. Umbilic poles, radial solutions, irregular longitude charts and disks with a parabolic rim do not acquire a uniform lower bound by this reasoning.

**Projection and recovery.** For any trial potential with continuous normalized $J$ and $D=\langle J,J\rangle>0$, define
$
 \Lambda_*=-\frac{\langle B,J\rangle}{D},\qquad P_\perp=B+\Lambda_*J .
$
For every real scalar $a$,
$\|B+aJ\|^2=\|P_\perp\|^2+D(a-\Lambda_*)^2$.
At a true disk this recovers the unique $\Lambda$ at every radius. Conversely, require $P_\perp=0$ as an entire angular function, $\Lambda_*>0$, the positive chart/shape inequalities of R1418, $\Lambda_*(1)=1$ with a regular smooth polar metric germ, the full imposed outer metric germ (if present), prescribed radius $r_b$, both outer area-potential traces and a genuine smooth Cartesian pole. Then use $\lambda=\Lambda_* /(1-u^2)$, $r_u=-\lambda u r$, $t_u=-\lambda r$ and the normalized R1418 world recovery. These conditions recover the regular disk with its radial metric and boundary frames as in that result. A single compatible Euclidean motion remains for the actual boundary positions. Any prescribed original metric stays an independent constraint when its values in the interior have already been frozen.

In an open neighborhood preserving $D\ge d>0$, the derivative is
$
 \delta\Lambda_*=-\{\langle\delta B+\Lambda_*\delta J,J\rangle+
                        \langle P_\perp,\delta J\rangle\}/D.
$
This controls the scalar division in suitable uniform angular norms. It does not invert the remaining equation for the potential. In particular the two full angular rim traces, pole regularity, positivity and geometric size still have to hold in a common solution. One can prescribe a genuine germ on a collar by using that prescribed coefficient there and the projection only on the open free region, checking the full original residual in the collar and transition. The finite Fourier/quadrature projection is a design calculation; continuous positive or zero bounds require separate control.

## Reproducible finite checks and scope

The pure source `../computations/reverse_6b811939/circle_front/gauss_area_metric_projection.js` uses the complete main-branch R1418 source closure. Run `node gauss_area_metric_projection.js spindle 12 72 512 640 128 64` and replace `spindle` by `slow` for the second fixed input. These are finite design checks, not interval certificates.

Both original V8 cold budgets completed before the10:12 reset. The known spindle gives sampled D between .1584144 and .3454018 and projected coefficient between .99985375 and1.00002775 against the true value1; its128×64 world seam is about2.490e-5 in X and2.490e-4 in N. The different slow-cap input gives sampled D≥.00657112 off the narrow rim and projected coefficient≥.53356. Projection lowers its unscaled P RMS from.00075116 to.00012012, but its angular gap~.3132 and X/T seams~.15658/.38609 remain. Thus the potential still needs a full nonlinear change. The constants above are returned numerical diagnostics, not uniform lower bounds for arbitrary trial potentials or true positive-disk existence.
