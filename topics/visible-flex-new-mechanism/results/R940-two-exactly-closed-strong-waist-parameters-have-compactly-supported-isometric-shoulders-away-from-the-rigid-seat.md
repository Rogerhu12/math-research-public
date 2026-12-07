# Two exactly closed strong-waist coordinates have an isometric shoulder supported away from the rigid circular seat

This concerns the two new strong-arc coordinates on the existing complete periodic waist. It supplies a continuous closure and locality justification for the [new material kernel and independent derivative audit](../notes/2026-12-07-two-closed-waist-parameters-pass-the-original-complete-material-and-spatial-audits.md). It does not close either soft annulus or certify the changed whole normal tube.

The earlier [nonanalytic initial shoulder theorem](R940-a-single-rotational-metric-sphere-with-a-wide-moving-rigid-circular-seat-reduces-the-closed-isometry-problem-to-one-static-embedding.md) and [changed-arc continuation](R940-the-first-saddle-shoulder-of-a-thick-circular-seat-has-a-quantitative-characteristic-range-and-the-full-changed-arc-develops-through-the-weak-wavefront.md) already establish the full original Cauchy development. We do not count them again. The new points are the two exact endpoint corrections, a quantitative local propagation estimate for these changes, their agreement with the original physical shoulder, and an outward interval certificate for the new tested parameter value.

## 1. The true geometric closure equations

The period and former strong-arc halfwidth are
$$
 P=2\pi+\frac{316}{25}\frac{299}{300},\qquad L=P/4-3.22.
$$
On the positive strong half let
$$
 \theta_0(s)=s\{1-.08(1-(s/L)^2)^6\},\quad 0\le s\le L.
$$
For $s\ge0$ define
$$
 f(s)=s(1-(s/.48)^2)^8_+,\qquad
 b_{\ell,r}(s)=\{4u(1-u)\}^8,\quad u=(s-\ell)/(r-\ell),
$$
where the bump is zero outside $0<u<1$. Put
$$
 B(s)=.2\{2(s-.36)/.76-1\}b_{.36,1.12}(s),\quad
 C(s)=b_{.16,.63}(s),\quad D(s)=b_{.75,1.20}(s).
$$
Extend all four perturbations oddly to negative $s$. The changed angle is
$$
 \theta=\theta_0+\alpha f+\beta B+cC+dD.
$$
The corrections $c,d$ solve the two exact equations
$$
 \int_0^{1.20}(\sin\theta-\sin\theta_0)\,ds=0,\qquad
 \int_0^{1.20}(\cos\theta-\cos\theta_0)\,ds=0.
$$
Integrating the unit tangent $(-\sin\theta,0,\cos\theta)$ from the same central point now gives exactly the original position at both exterior ends. Oddness supplies the negative end as well. The angles and their required derivatives already agree outside $|s|\le1.20$. Consequently the complete physical waist keeps its period, both entire weak radius-300 seats, and all exterior position and frame data. The material coordinate remains actual arclength.

At
$$
 \alpha=3/200,\qquad\beta=-1/50
$$
the directed certificate below proves a unique exact correction in the box of radius $10^{-8}$ about
$$
 (c_0,d_0)=(-.0020427146268996916,\ .000852570489868923).
$$
The full two-variable Jacobian is nonsingular there, so the implicit-function theorem supplies a differentiable two-parameter closure branch in an open neighborhood. The complete numerical trust rectangle is also certified in Section 5.

## 2. What the directed scalar certificate proves

The [standalone interval source](../scripts/r940_certify_the_two_exact_waist_closure_corrections_and_their_whole_curvature.js) uses no external numerical library. Every elementary binary64 operation is rounded outward with adjacent IEEE values. A Machin arctangent series encloses $\pi$ and hence the exact period. The four positive Gauss-eight roots are enclosed by sign changes of the exact Legendre polynomial; symmetry gives all eight, and its derivative formula encloses their exact weights.

The integrals are split at every polynomial breakpoint and into intervals of length at most $.01001$. Real sine and cosine are evaluated by finite Taylor polynomials with outward remainder. For the quadrature remainder, continue each polynomial piece to a complex disk of radius $\rho=.03$ about a point of its real interval. The bound on $|\theta|$ is below $1.405$. The four basis bounds are respectively below $1.346,.728,6.837,7.409$. Since $\exp(2)<8$, all closure and Jacobian integrands are bounded by $100$ on these disks. Cauchy's derivative estimate and the exact Gauss-eight error constant give a total error at most
$$
 1.20001(100)\left(\frac{.01001}{.03}\right)^{16}
 \frac{(8!)^4}{17(16!)^2}<1.0060\,10^{-15}.
$$
The computation includes the larger enclosure $2\,10^{-14}$ in every integral. The small residual is evaluated with the difference-of-angle identities, without subtracting two separately large integrals.

Let $F(c,d)$ denote the two closures and let $R$ be the explicitly stored constant approximate inverse. For $T(x)=x-RF(x)$ the complete interval Jacobian proves
$$
 \sup_{\text{box}}\|DT\|_\infty<3.894\,10^{-8}.
$$
The image relative to the center is enclosed in
$$
 |T_1(x)-(c_0)|<1.178\,10^{-12},\qquad
 |T_2(x)-(d_0)|<9.844\,10^{-13}.
$$
It lies strictly inside the radius-$10^{-8}$ box. The stored interval determinant of $R$ excludes zero. The contraction theorem therefore proves existence and uniqueness of an exact zero, rather than merely a small residual.

A separate 3,008-cell outward subdivision bounds the angle derivative and its derivative on the complete auxiliary strong-arc coefficient:
$$
 .9282143<\kappa<1.0463233,\qquad |\kappa_s|<.870899.
$$
The auxiliary periodic coefficient is set to $1$ beyond $|s|=L$. These bounds **are not bounds for the curvature of the entire physical waist**: its unchanged weak arcs still have curvature $1/300$. Only the local auxiliary strong-arc problem below uses the uniform lower bound $.84$. The complete physical curve retains its earlier positive curvature outside this compact modification, so it is still a strictly convex closed planar curve.

The exact script result and all interval endpoints are saved in [the scalar receipt](../computations/20261207-directed-exact-waist-closure-and-whole-curvature.json). The calculations above were new closure and curvature enclosures. They did not reexecute the native Cauchy development, its finite differences, or any old whole-sphere solve.

## 3. A regular damped system at the nonanalytic seam

Set $a=.12$ and
$$
 J_{vv}=a^2v^2J,\qquad J(0)=1,\qquad J_v(0)=0,\qquad
 g=J(v)^2ds^2+dv^2.
$$
Write the signed second-form components in the orthonormal angular/outward frame as
$$
 k=1/p,\qquad m=q/p,\qquad n=q^2/p-a^2v^2p.
$$
Then $kn-m^2=-a^2v^2$. The two exact Codazzi equations are
$$
 p_v=\frac{q p_s-p q_s}{J}+\frac{J_v}{J}p(1-q^2+a^2v^2p^2),
$$
$$
 q_v=\frac{q q_s-a^2v^2p p_s}{J}-\frac{J_v}{J}q(1+q^2-a^2v^2p^2).
$$
The data are $p(s,0)=1/\kappa(s)$ and $q(s,0)=0$. Use a periodic auxiliary coefficient with at least $H^m$, $m\ge4$, regularity and suppose
$$
 .84\le\kappa\le1.10,\qquad |\kappa_s|\le100.
$$
The just-certified coefficient and its unchanged auxiliary baseline satisfy these deliberately loose bounds. The piecewise polynomial joins have enough angular regularity.

For $v>0$ put
$$
 \tau=v^2/2,\quad w=q/v,\quad A=ap+w,\quad B=ap-w,\quad h=J_\tau/J.
$$
Direct substitution gives the diagonal transport system
$$
 A_\tau+\frac{B}{J}A_s=\frac{B-A}{4\tau}+hB(1+2\tau A^2),
$$
$$
 B_\tau-\frac{A}{J}B_s=\frac{A-B}{4\tau}+hA(1+2\tau B^2).
$$
Initially $A=B=a/\kappa$. The singular lower-order term is dissipative. Monotonicity of $J$ and integration of $J_{vv}$ give
$$
 J\ge1,\qquad 0\le h=\frac{J_v}{vJ}\le a^2v^2/3=.0096\tau.
$$

Take $T=.0392$, corresponding to $v=.28$. Temporarily replace $1/(4\tau)$ by $1/(4(\tau+\varepsilon))$. At a maximum of either field the relaxation is nonpositive; at a joint minimum it is nonnegative. Their common maximum $W$ and minimum therefore satisfy
$$
 W'\le hW(1+2\tau W^2),\qquad W(0)\le1/7,\qquad
 \min(A,B)\ge.12/1.10.
$$
The bootstrap $W\le.143$ improves to
$$
 W\le\frac17\exp\left(\frac{.0096(1+2T(.143)^2)T^2}{2}\right)<.143.
$$
Both characteristic speeds in $\tau$ have magnitude below $.143$.

Differentiate once in $s$ and take the largest signed absolute derivative of either field. The relaxation is again nonpositive there. With $L_1=\max(\|A_s\|_\infty,\|B_s\|_\infty)$,
$$
 D^+L_1\le L_1^2+h(1+6\tau W^2)L_1,\qquad
 L_1(0)\le .12(100)/(.84)^2<17.007 .
$$
The integrated linear coefficient is below $7.5\,10^{-6}$, and scalar Riccati comparison gives
$$
 L_1(\tau)\le
 \frac{e^{7.5\,10^{-6}}17.007}
 {1-e^{7.5\,10^{-6}}17.007\,\tau}<51.1,\qquad 0\le\tau\le T.
$$
Thus there is no gradient breakdown before $T$, uniformly in $\varepsilon$.

For higher angular orders use the symmetric transport energy. The relaxation contribution to the squared energy is a nonpositive multiple of
$\|\partial_s^j(A-B)\|_2^2/(\tau+\varepsilon)$.
The other top-order coefficients are controlled by the bounded first derivatives, and the lower-order terms are controlled inductively. This bounds each fixed $H^m$ norm through $T$ independently of $\varepsilon$.

To justify the limit at zero, let $D=A-B$. Its limiting equation is
$$
 D_\tau+\left(\frac1{2\tau}+h-2\tau hAB\right)D
 =-\frac{(AB)_s}{J},\qquad D(0)=0.
$$
The integrating factor $\tau^{1/2}\exp(\int h(1-2\tau AB))$ gives $D=O(\tau)$ in $H^{m-1}$. The corresponding $(\tau+\varepsilon)^{1/2}$ formula gives the same uniform estimate for the regularizations. The apparently singular term is consequently bounded and the fields are time equicontinuous. Compactness supplies a solution. The difference energy inequality retains the nonpositive relaxation and proves uniqueness starting from the continuous initial trace.

The sum equation and the integral equation for $D$ give
$$
 p=p_0+O(v^4),\qquad q=O(v^3).
$$
They also bootstrap the one-sided derivatives needed for the spatial two-jet. The Gauss-Weingarten system has the compatible Gauss and Codazzi equations and integrates from the exact initial curve and frame. It yields the classical isometric development of $g$ agreeing to second order with the cylinder at $v=0$. Differentiating the same energy and integral equations in the two finite-dimensional parameters gives their classical parameter derivatives on a sufficiently small open closure branch.

## 4. Exact support and registration to the original physical shoulder

The changed and unchanged auxiliary initial coefficients, frame, and position agree outside $|s|\le1.20$. The preceding speed bound and finite propagation imply that the difference of their exact Cauchy developments is supported in
$$
 |s|\le1.20+.143\tau\le1.2056056
$$
through $v=.28$. The singular relaxation is local in $s$ and adds no propagation speed. Once the second-form fields agree on the exterior strip, the ordinary frame and position evolution from equal initial data gives equality of the complete spatial fields there as well.

There is a separate registration issue: the auxiliary periodic coefficient is not the true weak-arc coefficient. The original physical shoulder and the auxiliary baseline have identical initial curve and frame on $|s|<L$. Classical local uniqueness in the characteristic domain of this baseline gives equality on
$$
 |s|<L-.143\tau .
$$
This domain contains $|s|\le1.24$ throughout the interval, since
$L-.143T>1.4946$. One may justify this local comparison by an energy estimate on the shrinking strip: until first disagreement the actual coefficients coincide with the auxiliary ones, whose outward speed is strictly below $.143$; the boundary flux has the correct sign, and the strict bound continues the equality. No bound $.143$ is imposed on the distant physical weak arc. The already-established complete original development supplies the classical solution being compared.

It follows that adding the exact compact auxiliary difference to the original physical shoulder gives the changed isometric development wherever the difference is nonzero, and equals the original field elsewhere. The quintic angular cutoff between $|s|=1.215$ and $1.24$ therefore multiplies a field that is already exactly zero there. It does not alter the exact solution or any of its two-jets.

The independent radial cutoff equals one through $v=.105$ and returns to zero by $.28$, with matching derivatives through order two. Consequently the physical negative hard core keeps exactly the same metric, and the soft complement receives an actual $C^2$ deformation. No isometry of the radially cut-off soft region is inferred. The material period, both true weak circular seats, the positive hard pieces, and the exact moving-panel clock remain unchanged.

The auxiliary absolute curve need not close as a standalone spatial curve; its compact difference does close by the two endpoint equations. The actual physical $P$-periodic waist and the assembled physical shoulder are the objects to which closure is required and proved.

## 5. The whole numerical parameter rectangle lies on one exact closure branch

The same directed method now certifies the entire closed rectangle
$
 |\alpha|\le1/20,\qquad |\beta|\le3/50 .
$
First use the fixed inverse matrix at $(\alpha,\beta,c,d)=0$ and the correction box $|c|,|d|\le.018$. The sine and cosine closures are handled together before bounding the parameter contribution: for a parameter center $p_0$ and fixed correction center $x_0$,
$
 F(p,x_0)=F(p_0,x_0)+
 \left[\int_0^1D_pF(p_0+t(p-p_0),x_0)\,dt\right](p-p_0).
$
This keeps the common parameter increment outside the spatial integration and avoids destroying its cancellation between the two equations. The complete outward computation gives
$
 \sup\|I-RD_xF\|_\infty<.070986 .
$
For every parameter in the rectangle the map $x\mapsto x-RF(p,x)$ sends the entire correction box into
$
 |c|<.007888627,\qquad |d|<.004091924 .
$
It is a strict contraction. Hence every parameter has a unique correction in this one box, and the implicit branch is smooth throughout a neighborhood of the closed rectangle. This global uniqueness also identifies all subsequent local enclosures with the same branch; overlapping local boxes are not assumed to agree without that argument.

For tighter curvature bounds split the parameter rectangle into $8$ by $8$ closed cells. Each cell has its own center preconditioner and a parameter-dependent interval mean-value bound as above. All 64 smaller correction contractions pass. Their largest contraction bound is below $.006011$, and every enclosed root lies in the already unique global correction box. Each cell uses a complete 1,508-cell real angular subdivision, for a total of **96,512 angle/parameter boxes**, with no undecided boxes and no sampled substitution.

The resulting uniform auxiliary bounds are
$
 .8699999<\kappa<1.087629,\qquad |\kappa_s|<2.284492 .
$
They satisfy all the quantitative hypotheses in Section 3. Thus the exact closed waist and its compact isometric shoulder depend continuously in $C^2$ on both parameters over the entire numerical trust rectangle. The support bound $1.2056056$, exact weak seat, and hard negative metric hold uniformly over that rectangle.

The complex-disk quadrature bound was also checked on the *whole* global parameter/correction box, not just at its center: $|\theta|<1.716489<2$, and every sine/cosine or Jacobian integrand remains bounded by $100$. The same included quadrature error $2\,10^{-14}$ is therefore valid for every interval calculation used here.

The [whole-rectangle standalone source](../scripts/r940_certify_the_whole_two_parameter_closed_waist_rectangle_with_uniform_curvature.js) and [all 64 interval witnesses](../computations/20261207-the-whole-two-parameter-closed-waist-rectangle-and-uniform-curvature.json) retain the global map, every parameter box, correction box, constant inverse, determinant, and curvature enclosure. The script's interval arithmetic and its functional components were executed directly in V8. No Cauchy finite-difference audit or completed native sphere computation was rerun.

These are existence and smoothness bounds for the hard-metric parameter family. Some parameter values can violate the later whole-surface radius bound; the original geometry acceptance tests remain necessary.

## 6. The two macroscopic marked chords are exactly unchanged by these parameters

For every point on this closed branch, the central position $\Gamma(0)$ is fixed by its definition and the opposite central position is fixed by the original reflection. Both entire weak circular seats, including their world positions, are fixed by the two closure equations. Consequently the marked points at $s=0,P/2$ have exactly the same initial positions as before, and their shifted positions at any clock in $[3.95,4]$ also have exactly the same values: those labels lie in the unchanged weak seats.

The original two-point chord argument is therefore unchanged throughout this whole parameter rectangle. In particular the [same moving-panel proof](R940-the-moving-panel-retains-its-normal-tube-at-smaller-radii-and-its-removed-volume-detects-unmarked-change.md) still supplies the marked lower bound $2.83757$ at both candidate phases $3.95,4$, when its actual completed carrier hypotheses hold. This exceeds $.3D_0$ for $D_0<9.42$. Its separate removed-volume argument selects at least one of those two phases with positive unmarked displacement. That latter argument still needs the actual completed bare carrier and its full normal tube; the scalar parameter certificate does not provide them.

## 7. Remaining whole-surface obligations

This proves genuine new local shape coordinates on the original whole material carrier, including an exact nonlinear closure point and its open parameter branch. It justifies the hard-metric-preserving parameter columns used in the new whole-sphere continuation. A final selected parameter outside the certified rectangle requires a new continuous closure/curvature enclosure. Within the stated rectangle the uniform certificate supplies it, independently of sampled curvature checks.

The complete soft metric, continuous normal tube of the later optimized carrier, global coordinate map, one frozen common metric for the closed movie, and its full refinement remain open. The successful native audit is an implementation check of this construction; its finite geometry measurements do not replace these obligations.
