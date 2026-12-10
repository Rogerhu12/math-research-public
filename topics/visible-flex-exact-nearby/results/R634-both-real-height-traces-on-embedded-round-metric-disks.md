# Both full measured height traces have actual embedded isometric receiving disks

Use the new [strictly hemispherical parallels](R634-two-actual-parallel-cuts-with-hemispherical-normal-data.md) with the round polar metrics. At **each end**, there is a smooth strictly positive embedded isometric disk of the entire pole-to-parallel metric whose axial height is exactly the measured spatial height at every material boundary angle. It is a graph over a strictly convex planar domain. With positive axial normal it is unique up to horizontal Euclidean registration. Its angular curves are closed. No reparametrization of the input height is made. Matching its radial height derivative remains necessary for the full spatial attachment.

Here are common lower bounds on the axial normal over the *complete* disks, including the rim:
$$
                 p\cdot N>.0223\quad\text{south},\qquad
                 p\cdot N>.00247\quad\text{north}.
$$

## A general spherical Dirichlet construction

Let the sphere radius be $R$, $g=dr^2+w^2d\theta^2$ with $w=R\sin(r/R)$, $u=w_r$, $K=R^{-2}$. On $0\le r\le L$ put $u_b=u(L)>0$, $w_b=w(L)$, $q_b=w_b/R$. Prescribe a smooth height $f(\theta)$ invariant under rotation by $2\pi/3$ and reflection. Set $v=f_\theta/w_b$. Suppose for a number $0<d<u_b$ and $V=\max|v|<d$ that
$$
 \min v_\theta>-\sqrt{d^2-V^2},\qquad
 \operatorname{osc} f<2w_b\sqrt{d^2-V^2}.                         \tag{1}
$$
Then the strictly convex Darboux problem
$$
 \det_g\nabla^2 F=K(1-|dF|_g^2),\qquad F|_{r=L}=f,\qquad |dF|_g<1
 \tag{2}
$$
has a unique smooth solution up to the boundary, with
$$
            \sqrt{1-|dF|_g^2}\ge z_*:=u_b\sqrt{1-d^2}-q_b d>0 .
 \tag{3}
$$
Below, $d$ without a function argument denotes the constant from (1).

First solve along a path multiplying the data by $\lambda\in[0,1]$. Inequalities (1) persist. Omit the factor in notation. At every chosen boundary angle $\theta_0$ take
$$
 G=-R\sqrt{1-d^2}\,u(r)+d\,w(r)\cos(\theta-\chi)+C,\qquad
 \chi=\theta_0+\arcsin(v(\theta_0)/d).
$$
Choose $C$ for height contact. These are exact tilted linear heights on the round sphere. Their Hessians are positive definite and their vertical normal component is at least $z_*$, since $\nabla^2 G=-(G-C)g/R^2$ and $-(G-C)/R\ge z_*$. On the boundary $f-G$ has minimum zero at $\theta_0$. In fact at any stationary point with positive cosine one has $\chi=\theta+\arcsin(v(\theta)/d)$ modulo $2\pi$. The right side is strictly increasing of degree one by (1). At stationary points with negative cosine, $G$ is lower than its contact value by at least $2w_b\sqrt{d^2-V^2}$, so the difference is strictly positive. Zero cosine is excluded by $V<d$.

For any positive solution of (2), the difference from such a tilt satisfies a linear elliptic equation by the averaged cofactor, with first-order terms only besides its principal part. Hence $F\ge G$ throughout and $F_r\le G_r$ at contact. Uniqueness follows from the same comparison, so every solution is symmetric. Thus $\nabla F(0)=0$ and radial convexity gives $F_r>0$ off the pole. The tangential derivatives at contact are equal, so the gradient norm at every boundary point is at most $\sqrt{1-z_*^2}$. The maximum of this norm occurs on the boundary by positive definiteness of the Hessian. This proves (3), and gives a uniform height bound.

## Estimates independent of the unknown boundary curvatures

Write $H=\nabla^2 F$, $C_H=\operatorname{cof}_g H$, and
$$
 \mathcal L h=C_H:\nabla^2 h+2K\langle dF,dh\rangle .
$$
For the estimates, use only positivity, the bounds just proved, and $\operatorname{tr}H\ge2\sqrt K z_*$. The radial function $\Phi=-R u$ has Hessian $(u/R)g$ and $\langle dF,d\Phi\rangle\ge0$, hence $\mathcal L\Phi\ge (u_b/R)\operatorname{tr}H$. In particular for any smooth function $h$ with $|\mathcal L h|\le C\operatorname{tr}H$ and uniformly smooth assigned trace, its normal derivative is bounded on the edge. Subtract a fixed smooth extension of the trace and compare from both sides with large multiples of $\Phi(L)-\Phi$. This uses only the ordinary maximum principle for each positive solution.

Since the angular generator is Killing, $\mathcal L F_\theta=0$. This bounds the mixed Hessian at the boundary. The angular Hessian entry is
$$
 H_{TT}=\partial_s v+\kappa F_r,\qquad
 \partial_s=w_b^{-1}\partial_\theta,\quad\kappa=u_b/w_b
$$
for the unit angular tangent $T$. It is bounded above. For the lower bound let $Z=w\partial_r$ be the smooth conformal field and extend $w_b\partial_s v/\kappa$ smoothly into the disk, with uniform $C^2$ bounds, as $E$. Then $W=ZF+E$ equals $(w_b/\kappa)H_{TT}$ at the boundary. One has
$$
 \mathcal L(ZF)=4u\det_g H+2Ku|dF|^2+
 C_H:(du\otimes dF+dF\otimes du-\langle du,dF\rangle g).
$$
Indeed $\nabla Z=u I$, the Lie derivative of the connection has coefficients $\delta^k_i u_j+\delta^k_j u_i-g_{ij}u^k$, and differentiating (2) along $Z$ cancels the gradient-drift term since $K$ is constant. Thus $|\mathcal L W|\le C\operatorname{tr}H$. For fixed sufficiently large $C_1$ the function $W+C_1(\Phi(L)-\Phi)$ is superharmonic for $\mathcal L$, so its minimum occurs at a point minimizing $H_{TT}$ on the rim. Its outward derivative there is nonpositive. In particular $w_b H_{rr}+u_b F_r+E_r\le C_1\Phi_r(L)$ at that point. This bounds $H_{rr}$ from above at the minimum of $H_{TT}$ and therefore bounds that minimum away from zero by (2),(3). The bounded mixed entry and (2) now control $H_{rr}$ at every boundary point.

To get the interior estimate, the horizontal metric $g-dF\otimes dF$ is flat by (2), and develops on the disk. Its development together with $F$ is a regular immersion of $g$, with positive second form $S=H/\sqrt{1-|dF|^2}$. At any interior maximum of $\operatorname{tr} S$ the [Codazzi cofactor estimate](R634-uniform-curvature-of-both-whole-receiving-disks-at-the-parabolic-limit.md) with zero added function gives
$$
 0\ge K(\operatorname{tr} S)^2-4K^2 .
$$
This bounds the trace globally by the already bounded boundary maximum and $2\sqrt K$. Consequently $H$ is bounded above and below on the full disk by fixed positive matrices in orthonormal frames.

These estimates close the continuity method. For precision one uses the concave equation $\log\det_g H=\log K+\log(1-|dF|^2)$ on the compact ellipticity range just obtained. The global second derivative Hölder estimate for uniformly elliptic concave equations with smooth Dirichlet data and bounded second derivatives applies in regular charts, including flattened boundary charts (D. Gilbarg and N. Trudinger, *Elliptic Partial Differential Equations of Second Order*, second edition, 1983, Chapter 17, global estimates for second derivatives). The right side is uniformly Lipschitz by (3) and the Hessian bound. Equivalently extend the log determinant by the infimum of its tangent planes on a slightly larger compact ellipticity range for the concavity estimates. Standard Schauder bootstrapping gives closedness. The linearization $\mathcal L$ with homogeneous Dirichlet values is invertible by ellipticity and the maximum principle. The rotational solution at constant data gives the start. This proves existence along the entire homotopy.

## Embeddedness and the actual data

The horizontal projection is a local diffeomorphism. At its boundary the signed turning per unit material length is
$$
 \frac{\kappa+F_r\partial_s v/(1-v^2)}{\sqrt{1-v^2-F_r^2}}
$$
by the [horizontal connection formula](R634-a-one-sided-weak-darboux-test-on-both-actual-parallels.md). This is positive since $F_r>0$ and $\partial_s v+\kappa F_r>0$. The total turn is $2\pi$ by flatness. A plane curve of positive curvature and turn $2\pi$ is a simple strictly convex oval. Degree gives a global diffeomorphism of the projected disk, so the immersion is an embedded graph.

At the new parallels let $f=p\cdot X_b$. Then $v=p\cdot V_b$ and $v_\theta=Q_b p\cdot N_b-u_b p\cdot U_b$. The oscillation divided by $w_b$ is at most $V\pi/3$ by the mirrors. On the south take $d=.44$, with $V<.269$ in the thin limit and $v_\theta>.454(.299)-.46>-.325$ at the chosen cut. The square root in (1) exceeds $.348$ in the limit, so both strict tests persist.

On the north one can use $d=.588$. We provide the additional bounds since the independent component ranges would cost too much here. In the [original northern orientation from the pole](R634-a-round-normal-cut-and-a-whole-receiver-beyond-the-northern-turn.md), put $s_0=-u_0\in(.230,.391)$ and $\ell=\pi/3$. At the old root $v_\theta=s_0 A+Q_0 z$ has absolute value below $.395$ by $A>.8679$, $-.497<z<.0025$, $Q_0<1.1887$. Both mirror values of $v$ vanish, so $\int_0^\ell |v|\le .395\ell^2/4$. The two endpoint upper bounds on $z$ and $|z_\theta|\le .22564+1.1887|v|$ give
$$
 \max z\le (-.73585+.22564\ell+1.1887(.395)\ell^2/4)/2<-.185.
$$
Consequently $-.392<v_\theta<.257$ there, using $Q_0>.72833$. Integrating from both ends gives $V\le .392(.257)\ell/(.392+.257)<.163$. This transfers as $V<.164$ since $V_b$ as a spatial tangent field changes by a uniformly vanishing amount through the layer. The northern crossing estimate at $m=.59$ also sharpens to
$$
 z\ge (.230(.8679)/1.252-.497)\sqrt{1-(.59/1.252)^2}+.762(.59)/1.252>.061
$$
in the limit, by (1) of the parallel-cut argument and the lower bound on $e$. Thus on true sufficiently short layers $v_\theta>.485(.060)-.59>-.561$, whereas $\sqrt{.588^2-.164^2}>.5646$. Both tests in (1) hold. Formula (3) gives the two asserted positive lower bounds. All strict inequalities allow choosing one fixed smooth metric and one actual positive cut on each side.

The boundary normal speed of the height is an output of this construction. The [one-sided inequality theorem](R634-a-one-sided-weak-darboux-test-on-both-actual-parallels.md) would suffice to identify it if its difference from the measured one were nonnegative everywhere. The present height and embedding statements do not give that sign.
