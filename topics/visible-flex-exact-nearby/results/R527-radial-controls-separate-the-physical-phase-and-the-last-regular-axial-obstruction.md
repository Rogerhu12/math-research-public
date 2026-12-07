# R527. Separating the physical rotation row and the axial obstruction with radial controls

Use the [R516 rotation lock](R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md), with its actual ungripped southern and northern R484 caps and R519 raw matching at their outer circles. The argument concerns the reflection-even threefold sector. The two numerical equations that fixed the center and one Fourier amplitude are omitted from the target. Retain the complete scalar Gauss equation, both full matching conditions and the scalar differential of the physical rotation number. Removing the two numerical rows changes the operator for which a right inverse and a nonlinear neighborhood must eventually be priced.

**Claim.** In the regular weak adjoint class specified below, no nonzero joint annihilator survives all of the following columns:

* the free scalar field with both full raw matching conditions;
* physical radial metric controls compactly supported in any fixed open subannulus of the true southern cap, and physical radial controls on the negative side of the northern turning circle;
* one real auxiliary column supported strictly inside the true southern cap.

The auxiliary coefficient is zero at the reference, and at every complete regular zero of the proposed augmented equation. The underlying physical field, metric and actual irrational rotation at the reference are those of R516. Its unaugmented residual need not vanish at the reference. A closed-range Fredholm realization for which **every** cokernel functional lies in this regular class suffices for the selection of finitely many columns. This is a conditional reduction of the possible finite obstruction. Its proof and the value of that condition are separated below.

## A physical metric column with a different rate in the phase equation

Write $R=\tau_N$, $t=R-\tau$ and $k=-\kappa_1 t+O(t^2)$ on the negative side, with $\kappa_1>0$. Choose a nonzero smooth $\psi\ge0$ of compact support in $(1,2)$. For each sufficiently small $\delta>0$ use the material logarithmic radius variation
\[
 d_\delta(\tau)=\delta^2\psi(t/\delta),\qquad
 w_\sigma=w_*e^{\sigma d_\delta}.
\]
The variations of $u$ and $k$ are $d_\delta'$ and $-d_\delta''$. Every such direction preserves both turning germs, the metrics of the two caps and the data at their cuts. For each fixed $\delta$ there is an open parameter interval about zero preserving the two signs of $k$ throughout: on the support $-k\ge \kappa_1\delta/2$, while the curvature perturbation there is bounded by $|\sigma|\|\psi''\|_\infty$. After choosing finitely many directions one may take a common open parameter box.

Take the positive foot $f:S\to N$ in the material angular convention of [R507, pointwise phase variation](R507-a-signed-phase-column-on-the-exact-annular-gauss-mean-level.md). Set $m=\sqrt{-k}$, $c=(-P+m)/Q$. At fixed scalar field its differential is
\[
 \dot f(\theta)=\frac1{Q_N(f(\theta))}
 \int_{\tau_S}^R e^{\int_\tau^R A_0}
 \left(\frac{d_\delta''}{2m}
       +d_\delta'\frac{cv_\tau-v_\theta}{w\sqrt W}
       +2d_\delta\left[\frac{mv}{W}-\frac{cw}{\sqrt W}\right]\right)d\tau .
\]
All coefficients are evaluated along the actual foot. Here $A_0=uB_{ss}/B_{\theta\theta}+Fv_\tau/(B_{\theta\theta}W)$ stays bounded at the turn. The material scalar is held fixed, so the eliminating-constant column in the R507 formula is zero. The last two terms integrate to $O(\delta^2)$. Uniformly in the initial angle,
\[
 \lim_{\delta\downarrow0}\frac{\dot f(\theta)}{\sqrt\delta}
 =\frac{3}{8Q_N(f(\theta))\sqrt{\kappa_1}}
   \int_1^2\psi(y)y^{-5/2}\,dy>0 .
\]
Indeed $d_\delta''=\psi''(y)$ and integrating $\int\psi''(y)y^{-1/2}\,dy$ twice transfers the derivatives to the weight. The pointwise lower bound is uniform since $Q_N$ is positive and continuous on the circle.

In material lifts the other foot is $f_-(x)=-f(-x)$ up to fixed period shifts, and the return is $P=f_-^{-1}f$. Differentiating $f_-(P(x))=f(x)$ adds the two positive variations, then divides by $f_-'(P(x))>0$. Its variation divided by $\sqrt\delta$ therefore has a positive, continuous limit. Passing to the R516 conjugate angle multiplies by the positive derivative of the true label. In that angle the reference is an irrational rigid rotation. For completeness, if $P_\sigma(x)=x+\omega+\sigma h(x)+o(\sigma)$ uniformly, integration of the lift displacement against an invariant probability of $P_\sigma$ gives its rotation number in the chosen units. All weak limits of these probabilities are invariant under the irrational rotation and thus are normalized Lebesgue measure. The derivative is the mean of $h$ divided by the period. Consequently $\dot\rho[d_\delta]/\sqrt\delta$ tends to a nonzero real constant. Reversing the orientation changes only its sign.

## The Gauss derivative on the same shells

On the annulus one may retain exactly the frozen R501 angular change of output used in [R517](R517-one-frozen-auxiliary-profile-gives-the-exact-annular-operator-at-the-physical-phase-root.md). Put $S=B_{ss}$, $M=B_{s\theta}$, $C=B_{\theta\theta}$, $p=v_\tau$, $a=v_\theta$, $N=F/W^{3/2}$ and $l=(-C)^{-\chi}$. Both generators of the change of output are linear in $v-v_*$ with coefficients frozen at $(v_*,g_*)$. Hence on the fixed-scalar metric line their variations vanish identically. The actual derivative of the annular row divided by its fixed weak weight $-l_*$ is
\[
  w^2\left[W^{-3/2}\dot F+
  N\left(2d_\delta-\frac{3\dot W}{2W}-\chi\,\frac{\dot C}{C}\right)\right],
\]
where $\dot W=2d_\delta(p^2+a^2)/w^2$ and
$\dot C=-2d_\delta(C+1)+p\,d_\delta'/w^2$. Differentiating the scaled determinant gives the exact off-shell formula
\[
 w^2\dot F=W d_\delta''+
       [p(S-C)+2aM]\,d_\delta'
       -[4w^2F+2w^2(S+C)+4kv]\,d_\delta .
\]
In particular the complete metric derivative in the Gauss output is bounded, uniformly in $\delta$, and supported on $\delta<t<2\delta$. This estimate keeps every term proportional to the actual residual. It uses $C$ bounded away from zero, $W>0$ and $w>0$ on the turn neighborhood. The expression has no division by $k$. There is no cap or raw seam derivative for these compactly supported variations.

Suppose a joint annihilator is represented there by a physically local $L^2(d\tau\,d\theta)$ field $z$ and has scalar phase multiplier $b$. The Gauss pairing is bounded by
\[
 C\sqrt\delta\,\|z\|_{L^2(\{\delta<t<2\delta\}\times S^1)}
 =o(\sqrt\delta).
\]
Divide the joint annihilation identity by $\sqrt\delta$ and let $\delta$ decrease to zero. The phase limit above forces $b=0$. This argument applies to the phase-forced adjoint *before* it is known that $b$ vanishes. For a stronger target topology allowing distributions supported on the turning circle or more singular duals, one must verify this local representability separately.

## A compact auxiliary profile which pairs with the polar axis

Write $r=\sqrt{2v}$, $s=W/r^2$ and $\bar g=(g-dr^2)/r^2$. In the conformal sphere coordinate which sends the south and north poles to zero and infinity, respectively, let $X=\partial_{\log|\zeta|}$ be the real generator of dilations and let $\mu=\operatorname{div}_{\bar g}X$. Use the compact version of [R483](R483-a-scalar-border-that-vanishes-by-the-axial-kazdan-warner-identity.md) with a smooth radial cutoff $\chi_p\ge0$ supported strictly inside the south cap:
\[
                    F=-\lambda s^2\chi_p\mu .
\]
On the annulus apply the R501 change to the physical residual; the auxiliary source has disjoint support from that change. Equivalently retain the interior cap as a PDE unknown when $\lambda$ varies. At the reference $\lambda=0$, the cap is exactly the true R484 cap and its field derivative is its original homogeneous Jacobi operator. Only the auxiliary derivative requires an interior cap source.

At a full regular root the curvature identity gives $K_{\bar g}=1+\lambda\chi_p\mu$. The axial Kazdan–Warner identity yields $\lambda\int\chi_p\mu^2\,dA_{\bar g}=0$. If $\lambda\ne0$, the entire source is zero and the resulting metric is round. The two fixed poles of its threefold isometry are antipodal; the divergence of the dilation generator on that sphere is, up to sign, twice its axial coordinate. It cannot vanish on the open set where $\chi_p>0$. This proves $\lambda=0$. Every genuine physical zero with the prescribed phase gives an augmented zero with this coefficient.

Here the cutoff can be chosen once at the actual reference. The two positive metric tensors on the separate sides of the cuts define a uniformly elliptic measurable conformal structure across the cuts. Its two-pole uniformizing coordinate, as in the Green construction of R506, is conformal on the smooth interior of the genuine southern cap. In a local regular isothermal coordinate $z$ there it has the form $\zeta=a z+O(z^2)$ with $a\ne0$. Thus $X=z\partial_z+\bar z\partial_{\bar z}+O(|z|^2)$ and $\mu\to2$ at that pole. The radial developing-sphere direction $n=(X_{\rm surf}-O)/r$ there has $n_z=\pm1$. Fix $\chi_p$ positive on a sufficiently small annulus with compact closure inside the genuine polar cap where $n_z\mu$ has constant strict sign. This choice avoids any presumption that the trial traces already match to first order.

With $b=0$, regularity at the pole and annihilation of all southern subannular metric controls imply by [R526](R526-radial-metric-controls-detect-the-complete-even-polar-adjoint-modulo-axial-translation.md) that the southern cap adjoint equals $d\,r n_z$ for a constant $d$. This is the cap adjoint derived from the actual raw seam; its Dirichlet trace is the annular adjoint trace times $D_{\rm bridge}/D_{\rm cap}$. Pairing the auxiliary column in $F/W^{3/2}$ with this field against $dA_g$ gives, up to the choice of residual sign,
\[
          d\int n_z\chi_p\mu\,dA_{\bar g}.
\]
Indeed $dA_{\bar g}=\sqrt W\,r^{-3}dA_g$. The integral is nonzero, and annihilation gives $d=0$. R526's zero-data argument at the south raw seam now applies. The annular trace and conormal vanish there; elliptic unique continuation, critical Cauchy uniqueness between the two turning circles and the zero-turn adjoint Dirichlet uniqueness on the whole northern cap give zero throughout. There is no center multiplier at a cut and there is no amplitude jump at an interior latitude in this formulation.

## Functional conclusion and remaining estimates

The regular statement uses a cap adjoint regular at the pole, the R519 raw adjoint transmission, the R508 critical Cauchy traces for the homogeneous middle equation, and local physical $L^2$ at the northern turn for any candidate including its phase source. Under these hypotheses the annihilator is zero. If the complete field operator with the physical phase output is Fredholm on chosen Banach spaces, its range is closed and its cokernel is finite dimensional. If all members of that cokernel admit this representation, its quotient is spanned by the images of the physical controls and the single auxiliary column. A finite subcollection spans the same quotient. The enlarged operator is onto; its finite-dimensional kernel is complemented, so a bounded right inverse exists in those spaces.

This argument supplies neither its norm nor the radius of a nonlinear iteration. The old center/amplitude output rows and the old nonzero reference auxiliary coefficient have changed; estimates from R514/R517 for their inverse or projected residuals require a new comparison in this formulation. R524 bounds the same-direction Born contribution; full matching of all frequencies and the Fredholm and dual-space hypotheses above still require proof for an applicable scale. The support of the selected polar directions can stay outside any sufficiently small grip hole. Transferring their inhomogeneous cap responses, the new auxiliary and the final nonlinear correction to two actual open grips requires control of those responses and a geometrically admissible error ball.

## Application to the halfweighted Wronskian dual

For the R518 boundary-row dual reconstructed from two halfweighted Frobenius coefficients, the scalar rotation source in physical coordinates has size $O(t^{-1/2})$ and no endpoint atom. Its optical forcing belongs to $L^1_sL^2_x$. R523 then yields $L^2$ of the reconstructed physical adjoint up to the northern turn, including a nonzero scalar phase multiplier. This verifies the shell-pairing condition in that realization. At both actual turning circles the metric and scalar lie strictly within single real-analytic germs and the surfaces are noncharacteristic. Distributional transmission of the homogeneous equation consequently suffices for continuation of vanishing, without a separate critical-energy trace estimate. The full physical polar port comparison and quantitative inverse requirements remain. [Derivation of the source, dual reconstruction and continuation](../notes/2026-12-07-e68bc6c3-R527-phase-source-and-dual-reconstruction.md)

The same shell gives a full halfweighted Gauss boundary column of size $O(\delta^{3/4})$. After division by the physical phase derivative its size is $O(\delta^{1/4})$. Only the last $O(\delta^{3/2})$ of optical time enters the retarded estimate. The translated-rotation chart in the fixed true label gives a smooth local phase equation with exactly this differential. [Full column estimate and phase parametrization](../notes/2026-12-07-e68bc6c3-R527-physical-phase-graph-and-halfweighted-column.md)

Once the finite physical columns are selected, place a fixed new cut inside all their polar supports and inside the support of the auxiliary. R521 then acts only on unforced inner disks. Its complete homogeneous graph convergence through the retained positive buffers transfers the finitely many inhomogeneous columns at the old cuts; the localized axial profile converges there by normalization of the two-pole conformal coordinates. This gives a way to preserve a bounded ungripped right inverse after both grip insertions, conditional on the same physical trace-space comparison. [Positive buffers and the localized auxiliary](../notes/2026-12-07-e68bc6c3-R527-inner-cuts-for-the-selected-polar-controls.md)

At the actual R556 four-mode rotation root the [complete graph-domain argument](../notes/2026-12-07-e68bc6c3-R556-regular-physical-control.md) now verifies these Fredholm and dual hypotheses, including the true polar cubics, the R557 raw caps, the R566 high inverse and angular-analytic continuation with piecewise time coefficients. A finite physical radial border and the one localized auxiliary make this revised linearized shooting row onto. A right-inverse price sufficient for the complete nonlinear physical residual remains open.
