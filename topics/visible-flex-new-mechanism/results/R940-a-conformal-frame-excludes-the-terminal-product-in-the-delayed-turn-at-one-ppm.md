# A conformal frame excludes the terminal product in the delayed turn at one ppm

**Proved.** In the [delayed-turn sphere](R940-delaying-a-fixed-turn-with-both-whole-terminal-caps-and-all-spatial-tests.md) change the initial long straight section or its boundary data before attempting a completion. Keeping the initial product metric to arbitrarily small errors and the two wall edges and terminal profile in the last pose is incompatible with one ppm and the required reach. One upper side suffices, and the opposite meridian of the rectangle is completely free. The obstruction uses the same boundary that passes the two-end spatial tests.

For a flat exact isometry, the map of a parallel orthonormal frame into the space of spatial frames has rank at most one, by the Gauss equation. Thus a one-form integrated on three edges forces the same integral back on the fourth edge. We use a form which measures almost twice the turn of both rims and also charges most of the half circle on the end. The shape bound limits what the fourth edge can supply. To keep this estimate with length errors, we first obtain a small connection in a frame selected by a conformal map. This avoids differentiating the length distortion.

## 1. Version with explicit margins

Use coordinates $(x,d)$ on
$$
       {\cal R}=[0,3.34]\times[0,W],\qquad 6.55<W<6.558 .
$$
Here $x$ goes back from the terminal cut. The upper transverse coordinate $d$ goes from height **zero** on the outer wall over the upper profile to height zero on the inner wall. In the limiting product $W=2H+\pi b=6.5573006\ldots$. Work with an embedded surface $Y$ on the rectangle and smooth data, with the following bounds.
$$
        k=1.005,\qquad \epsilon=.00000102,\qquad \Lambda=1+\epsilon,
 \qquad |S|\le k,\qquad
         \Lambda^{-1}|v|\le |DYv|\le\Lambda |v| .                 \tag{1}
$$
The shape operator norm is the largest absolute principal curvature. At $x=0$ and $d=0,W$ assume geodesic edges, with smooth intrinsic reflection in the indicated material coordinates. Assume the horizontal reflections through the full length. Only the region through $x=3.335$ needs the curvature hypothesis.

Along these three edges take $T,U$ to be the positive unit coordinate directions in $x,d$, orthogonal there. Use the outward unit normal $N$ and put $u=U\cdot e_y$ with fixed vertical $e_y$. The edge integral uses
$$
       A=N\cdot dT,\quad C=N\cdot dU,\qquad
       \Psi=2u^4 A+(u^8-1) C .                                    \tag{2}
$$
Let $B(x)$ be **minus** the integral on the three known sides of $[0,x]\times[0,W]$ in positive boundary orientation for $dx\wedge dd$. Use the probability density
$$
    a=2.92,\qquad b_*=3.30,\qquad h_*=b_*-a,\qquad
    w(x)=6(x-a)(b_*-x)/h_*^3
$$
on $[a,b_*]$, extended by zero. We will show
$$
            \int w(x)B(x)\,dx-kW<.75 .                             \tag{3}
$$

For the final delayed pose, with delay $2.20$, in the ideal limit the amount is
$$
 \begin{split}
 B(x)&=2\left(\frac{x-1.15}{3.02}
                     +\min\left(1.95,\frac{x-1.15}{1.01}\right)\right)
                 +\pi(1-35/128), \qquad a\le x\le b_* .             \tag{4}
 \end{split}
$$
Indeed $U$ on the two rims is respectively up and down, so only twice the signed normal bend is measured. In the direction of increasing $x$, the outer wall has negative normal curvature, the inner positive. The latter is traversed in decreasing $x$. On the terminal cut $A=0$, and the normal curvature along increasing $d$ is negative on the half circle. The boundary traverses it in decreasing $d$, with $u=\cos\theta$ for transverse turning angle $\theta$. This gives the remaining term. On putting $z=(3.1195-a)/h_*=.525$, the mean of the clipped angle is $1.95-(h_*/1.01)(z^3-z^4/2)$. Consequently (4) gives
$$
       \int wB-kW>.809
$$
even with $W$ increased to $6.558$. The strict discrepancy allows changes to the original piecewise smooth edges. Section 5 details the application.

## 2. A frame with small connection on a nearly flat rectangle

Write $g$ for the metric of $Y$. Before reflecting, change it to the Euclidean metric near $x=3.34$ by a smooth convex interpolation in $x>3.335$. The bounds on lengths remain valid. Only reflection and the length bounds are needed in this extension. Reflect across all four sides to get a smooth doubly periodic metric. Use a harmonic coordinate $f_1$ equal to $x$ plus a periodic correction, and its conjugate $f_2$. The harmonic coordinate is obtained by minimizing the Dirichlet integral of $x$ plus a mean-zero periodic function. Uniform ellipticity, the periodic Poincaré inequality and scalar elliptic regularity give the unique smooth correction. Reflection symmetry gives constant $f_1$ on the two vertical sides and zero normal derivative on the horizontal sides. Integrate $df_2=*df_1$ on the plane with orientation giving $*dx=dd$ in Euclidean coordinates. Thus $f_2$ is constant on the two horizontal sides.

There are no zeros of $df_1$. In local conformal coordinates a zero would have negative index by the power series of a nonconstant harmonic function. Such coordinates can themselves be obtained by solving for a harmonic function with linear boundary values on a sufficiently small disk and integrating its conjugate. After rescaling to a fixed disk the coefficients converge smoothly to constants, so the gradient stays nonzero on a smaller disk. This local description also gives uniqueness of continuation across charts. The periodic gradient on the torus has total index zero, or one can cancel the windings on opposite sides of a translated full period cell. Thus the positive conformal scale $s$ of $f=(f_1,f_2)$ is defined throughout,
$$
       df_1^2+df_2^2=s^2 g,\qquad \ell=\log s,\qquad
       \Delta_g\ell=K .
$$
We use $\Delta=\operatorname{div}\nabla$. By reflection $\ell$ has vanishing normal derivative on the three edges. Translate and multiply $f$ by a positive constant to give $f_2=0,W$ on the horizontal sides. Here $f_1$ increases on each horizontal side by the initial period choice, so $f_2$ increases on the vertical sides.

Use complex derivatives with $z_*=x+id$. On the original single rectangle with flat area measure,
$$
 \int |f_{z_*}-1|^2=\int |f_{\bar z_*}|^2 .                         \tag{5}
$$
Indeed the difference integrates the Jacobian of $f-(x,d)$, whose second component vanishes on the horizontal edges and whose first component is constant on each vertical edge. The singular values of $Df$ lie in $[s/\Lambda,s\Lambda]$, so
$$
   \big||f_{z_*}|-s\big|+|f_{\bar z_*}|\le s\epsilon .
$$
By $|s-1|\le |f_{z_*}-1|+s\epsilon-|f_{\bar z_*}|$, squaring with the two-term factor 2, (5) and
$|f_{\bar z_*}|^2+(s\epsilon-|f_{\bar z_*}|)^2\le s^2\epsilon^2$, we have
$$
    \|s-1\|_{2,\rm flat}\le\sqrt{2}\epsilon\|s\|_{2,\rm flat},\qquad
    \|Df-I\|_{2,\rm flat}\le2\epsilon\|s\|_{2,\rm flat} .           \tag{6}
$$
The matrix norm in the integral is Frobenius. Since $\sqrt{3.34W}<4.681$, (6) gives $\|s\|_{2,\rm flat}<4.681$, $\|Df-I\|_{2,\rm flat}<.00000956$ and $\|s-1\|_{2,g}<.00000677$ after changing the area element.

### Local bounds on the scale

For clarity we include the details needed to replace $s-1$ by $\ell$ in the energy estimate. In the reflected portion use intrinsic disks of radius at most $.008$ contained in $|x|<3.335$. On one such disk $\|s-1\|_{2,g}<.00001354$ by at most four reflections counted with multiplicity. In polar radius $r$ the radial Jacobi factor $J$ satisfies
$$
    |J/r-1|\le r^2,\qquad |J'/J-1/r|\le 2r .
$$
These follow from comparison with $\sin(kr)/k,\sinh(kr)/k$ by the scalar Jacobi equation. The small disks are ordinary polar disks. Indeed the differential of the exponential map is nonsingular there by the same comparison. A first cut before that radius in the absence of conjugate points would give a short geodesic loop at the center, by joining the two shortest arcs with opposite tangents at a nearest cut point. The opposite-tangent assertion follows by using the two local inverse branches and moving the endpoint to decrease both lengths if the tangents are not opposite. The arcs have disjoint interiors by minimality before the first cut. The loop lies inside the material disk of radius $.009$ by (1), so cannot bound curvature integral at least $\pi$ as required by Gauss–Bonnet. This argument uses the plane before passage to the torus.

For a nonnegative function $v$ write
$$
     m_v(r)=\frac{1}{2\pi r}\int_{\partial B_r}v\,ds .
$$
Differentiating and using the divergence theorem yields
$$
 \left|m_v'(r)-\frac{1}{2\pi r}\int_{B_r}\Delta_g v\,dA\right|
                    \le 2r m_v(r).                                \tag{7}
$$
Since $\Delta_g s\ge-k^2s$ and $\int_{B_r}s\le 1.001\pi r^2+.00001354\sqrt{1.001\pi}\,r$, it follows that
$$
       m_s(r)\ge e^{-r^2}s(0)-.00002\qquad(0\le r\le .008).
$$
Here the origin denotes the disk center. Average with weight $2r/(.008)^2$ through radius $.008$. The mean on the left is at most $1.001+.00001354\sqrt{1.001/\pi}/.008$. Thus $s<1.003$ through $|x|\le3.3265$.

Now $q=.004-\ell$ is positive there. From (7) and $|\Delta_g q|\le k^2$,
$$
       |m_q(r)-q(0)|\le .0002(1+q(0))\qquad (r\le .006).
$$
For a point $p$ in $0\le x\le3.32$, choose $p'$ at distance below $.001$ with $s(p')\ge .992$ using the disk area lower bound and the stated $L^2$ error. Then $q(p')<.0121$. Use $B_{.004}(p)\subset B_{.005}(p')$ and integrate the last mean bounds to obtain
$$
             q(p)\le \frac{(5/4)^2(.0121+.0002(1+.0121))+.0002}
                                 {1-.0002}<.020 .
$$
Thus $s>.98$ on $0\le x\le3.32$ and $\|\ell\|_{2,g}<.000007$ there.

### Energy

Take $\chi=1$ through $x=3.30$ and decrease linearly to zero at $3.32$. Its gradient norm is below 51. Test $\Delta_g\ell=K$ with $\chi^2\ell$, using the homogeneous Neumann conditions. With $J_*=\|\chi\nabla\ell\|_{2,g}$ we get
$$
  J_*^2\le .000007\big(4.681 k^2+102J_*\big),
                   \qquad J_*<.0062 .                             \tag{8}
$$
The area square root is below $4.681$ by (1). Pull the orthonormal coordinate directions of $f$ back to $Y$ and normalize in $g$, obtaining a global frame $T,U$ with the required boundary values. Its connection $\tau=U\cdot dT$ has norm $|\nabla\ell|$ since in $f$ coordinates the metric is $e^{-2\ell}$ times the Euclidean metric. Also
$$
      sY_d=T(f_1)_d+U(f_2)_d,\qquad
      \|Y_d-U\|_{2,\rm flat}<.000017                             \tag{9}
$$
by (6), subtracting $(s-1)Y_d$ and using (1). Here and below the geometric quantities tied to the original embedding need only be used on $x\le3.30$.

## 3. The calibrated form

Use (2) throughout this smaller rectangle. Write $t=T\cdot e_y$, $n=N\cdot e_y$, $\alpha=2u^4$, $\beta=u^8-1$. Then
$$
 \begin{split}
   dT&=\tau U+A N,\qquad dU=-\tau T+C N,\qquad
   dN=-A T-C U,\\
   dA&=\tau\wedge C,\qquad dC=-\tau\wedge A,\qquad
   A\wedge C=K\,dA_g .
 \end{split}
$$
In the last expression $dA_g$ denotes oriented area. We have
$$
 \begin{split}
 d\Psi&=-8u^3nK\,dA_g+\tau\wedge
                 \big[(-8u^3t-\beta)A+(\alpha-8u^7t)C\big] .        \tag{10}
 \end{split}
$$
Indeed $du=-t\tau+nC$. The coefficient pair in brackets has norm at most
$\sqrt{(2.60+1)^2+(2+1.78)^2}<5.3$ by $t^2\le1-u^2$. Since $A,C$ are the components of the shape operator, the second term in (10) is bounded by $5.3k|\tau|\,dA_g$.

On the unknown fourth edge we have a pointwise estimate
$$
              \Psi(U)\le k-u^8K/k .                               \tag{11}
$$
To see it, use the larger and smaller signed eigenvalues $\lambda,\nu$ of $S$. For mixed and second diagonal coefficients $b_1,c_1$ the maximum of $\alpha b_1+\beta c_1$ over frames is
$$
     \tfrac12\big((\lambda-\nu)\sqrt{\alpha^2+\beta^2}
                       +(\lambda+\nu)\beta\big)
                      =u^8\lambda-\nu .
$$
Now $(u^8\lambda-k)(1+\nu/k)\le0$ proves (11). Replacing the vector $U$ by $Y_d$ costs at most $2k|Y_d-U|$, since $\sqrt{\alpha^2+\beta^2}=1+u^8$.

## 4. Averaging and the strict bound

Write $H_*(x)=\int_x^\infty w(q)\,dq$. Apply Stokes to (10) on the partial rectangles and average in $x$. By (11) the result is
$$
 \begin{split}
 \int wB-kW
  &\le \left|\int \left(8H_* u^3 n-wu^8/k\right) K\,dA_g\right|\\
  &\quad +5.3k\int H_*|\tau|\,dA_g+.001 .                          \tag{12}
 \end{split}
$$
In fact $\|w\|_{2,\rm flat}=\sqrt{1.2W/h_*}<4.56$, so the error from (9) is less than $.00016$. Converting the last-edge curvature term from flat to actual area costs at most $kW(\Lambda^2-1)<.000014$. These suffice for the last allowance. The sign in (12) follows by subtracting the three-edge integral in Stokes and using the upper bound on the remaining edge.

Integrate the curvature term in (12) by parts using $\Delta_g\ell=K$. The coefficient vanishes at the right cut and there is no normal derivative of $\ell$ on the other edges. For the derivative bounds use
$$
 \begin{split}
 |8u^3 n|&\le2.60,\qquad |\nabla u^8|\le1.78(k+|\tau|),\\
 |\nabla(8u^3n)|&\le8k+3|\tau| .
 \end{split}
$$
For the last inequality the two shape coefficients after division by 8 are $-u^3 t$ and $3u^2 n^2-u^4$. Their squared norm is convex in $n^2$ at fixed $v=u^2$, and at the extremes is $v^3$ or $v^2(3-4v)^2$, both at most 1. The remaining coefficient has magnitude $24|u^2 nt|\le3$.

Including the tiny area and length factors in (1),
$$
 \|w\|_{2,g},\,\|\nabla H_*\|_{2,g}<4.56,\qquad
 \|\nabla w\|_{2,g}\le\Lambda^2\sqrt{12W/h_*^3}<37.88,\qquad
 \|w\|_\infty<3.95 .
$$
Consequently the right side of (12) is at most
$$
  \left[(8+5.3)k(4.681)+4.4(4.56)+37.88\right](.0062)
             +(3+1.78(3.95))(.0062)^2+.001 <.75 .
$$
This proves (3). The estimate used no derivatives of the relative metric error.

## 5. Which initial and terminal data are excluded

For the application, take the reference of the delayed-turn construction before its last area registration. On the upper right side the last $3.34$ units of the initial straight are a product, with positive clearance $.01$ to the turn. The two side labels there are distances from the terminal cut, in true arclength at height zero. In the initial pose those labels coincide with the axial distances in the ideal product. The smoothings and prepared small changes converge in first jets on the rectangle. Thus the initial metric can be taken arbitrarily close to Euclidean there. Relative area registration has no effect on this comparison since one may always work in the initial material chart before registration, and it fixes all tested boundary data.

For precision one may keep the terminal cut in an exact product germ when smoothing. Continue the rigid terminal straight an arbitrarily short distance beyond the cut and take the smoothing widths still smaller, retaining the cut and a neighboring strip. The cap and the extra straight in the end frame are still rigid. This changes the initial diameter and other limiting estimates by arbitrarily little and preserves the open buffers in the delayed-turn proof. The smoothed cut is a geodesic with the product coordinate transverse arclength $d$. The two low boundary curves at height zero have reflection symmetry on their prescribed open band, including in the balanced negative charts. There it follows from the even metric coefficient $\cosh^2(\mu v)$, and in the rigid overlaps one uses symmetric cutoffs. The coordinate $d$ near the low edges is signed vertical material distance up to translation and sign, so these are exactly the horizontal reflections used above. The transitions on the end profile converge in tangent and turning angle, and the curvature preparation on the walls contributes arbitrarily little total turning. Thus $B(x)$ converges uniformly on the integration interval to (4). The argument needs only $\int wB-kW>.75$ and the three reflected edges, so in particular it also applies with the fixed rigid collars of the construction by taking the cut slightly inside the terminal straight if required.

In the ideal product the initial diameter is above $9.9528$. Indeed the distance from the right endpoint to the opposite bend center plus the bend radius is realized by a point of the opposite bend, since the far radius is down and to the left in the horizontal plane, in the arc starting at the middle straight. Take opposite height endpoints of the two vertical segments and then add the ball diameter. Hence the required tenth of the actual initial diameter gives a curvature bound strictly below $1.005$ for all sufficiently close smoothings. If the initial and final metrics are both within $10^{-6}$ in relative quadratic form of one fixed metric, their mutual length factor is at most $\sqrt{(1+10^{-6})/(1-10^{-6})}<1.00000101$. This leaves room for the initial product comparison in (1).

Finally the obstruction also holds for $C^2$ targets with the stated prescribed smooth data. On the two horizontal edges the low open band is already prescribed. At the end cut the prescribed product on the cap side fixes the two-jet at the cut. Extend that product an arbitrarily short distance into the rectangle before smoothing if necessary. A cutoff across a strip of width $\eta$ costs $o(1)$ in two derivatives since the position and first-derivative differences there are $o(\eta^2)$ and $o(\eta)$ and the second derivatives agree at the edge. The horizontal band by the two corners is itself the product there. Smooth the remaining interior relative to the edge germs in two derivatives. The strict slack in (1) and (3) permits this approximation. It follows that even a single final pose with the specified three-edge data cannot use this initial metric at the required tolerance. The conclusion leaves open a change of initial upper geometry or a change in the prescribed frames.
