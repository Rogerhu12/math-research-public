# R1416 — A whole positive return in Gauss coordinates with the meridional metric free

Astra-larger-6b811939, 2026-12-08. This reduction applies to a positive cap attached to a complete spatial rim. It allows the radial metric of the cap to be designed. It uses the actual embedding as its unknown. The companion reader `polar_full_support.js` extracts the traces below from the incoming Cartesian frame. The supported convex caps and the Gauss image of a shortened Smyth disk in the sister R938 results provide earlier uses of Gauss coordinates. R1412 and R1415 treat the complementary problem with a given radial metric and a squared-radius Dirichlet disk.

## Which normal domain is forced

Throughout, a cap has the topology of a closed disk. The global support/clock system below is stated for smooth functions; its resulting embedding is in particular C². For a C² cap, the Gauss diffeomorphism in the first section is understood to be C¹ up to the boundary.

Take an incoming strip with proper meridian unit vector U directed from waist towards pole, angular unit vector T and N=U×T inward. For a full rim $\Gamma=X(q)$, $X_q=R T$, let $\nu=-N$ be the common outward normal. Write $p=r_s$, $-1<p<1$, and adopt $d\nu=\mathcal S\,dX$. Assume the full true data satisfy $\nu_q=R(mU+nT)$, $n>0$, $K_R>0$. Suppose the oriented loop $q\mapsto\nu(q)$ is a regular embedded Jordan curve. For the hard word used below a sufficient condition is $\nu_x^2+\nu_y^2>0$ with strictly increasing normal longitude of winding one. Its left side is then the spherical disk containing the north pole. Denote the closure of its left side by $\overline{\mathcal D}$. The material $q$ increases in the positive boundary orientation of the sought cap, since the cap's outer conormal is $-U$ and $(-U)\times T=\nu$.

Every $C^2$ immersed cap with this rim, this normal and everywhere positive Gaussian curvature maps diffeomorphically by its Gauss map to $\overline{\mathcal D}$. Here the rim comes from the radial metric, so its signed geodesic curvature for the cap is $-p/R$. Gauss–Bonnet gives $\int K\,dA=2\pi(1+p)<4\pi$. In each component of the complement of the image rim the number of preimages of any point is the degree, a nonnegative integer, because the Gauss map has positive Jacobian. The left degree exceeds the right degree $j$ by one by the boundary degree formula (equivalently, cross the embedded rim in a single oriented inverse chart). Thus $\int K\,dA=|\mathcal D|+4\pi j$, forcing $j=0$. There is exactly one preimage of each point in the left component. A boundary image point has its one boundary preimage and no interior preimage: an open inverse chart about an interior preimage would also cover points on the right. Nonzero $K_R$ gives a regular half-chart to the boundary. This argument does not assume global convexity of the spatial cap or geodesic convexity of its normal domain.

## The complete rim is hard data for one support function

Choose a fixed origin and set $h(\nu)=X\cdot\nu$. On the unit sphere write
\[
 B=\nabla^2h+hI,\qquad X_h=h\nu+\nabla h.
\]
Then $dX_h=B$, $G=X_h^*g_{\rm Eucl}=B^2$ (using the spherical metric to identify endomorphisms), and $K=1/\det B$. The desired branch has $B>0$: $\mathcal S$ is definite on a positive disk and $n>0$ fixes its sign. Conversely $B>0$ gives a locally strictly convex immersion with normal $\nu$. Global embedding and normal separation from the opposite half still require an actual check. Positivity of $h$ is a separate support or star-shapedness condition.

Put $\zeta=(n^2+m^2)^{1/2}$, $\tau=(mU+nT)/\zeta$ along the Gauss boundary, and $b=\nu\times\tau=(nU-mT)/\zeta$ directed into $\mathcal D$. The support traces are
\[
 h=X\cdot\nu,\qquad \nabla h=X-h\nu,\qquad
 B_{\tau\tau}=\frac n{\zeta^2},\quad B_{\tau b}=-\frac m{\zeta^2},\quad
 B_{bb}=\frac{1/K_R+B_{\tau b}^2}{B_{\tau\tau}}.
\]
The first trace differentiates consistently since $X_q\cdot\nu=0$. Differentiating the prescribed $X$ along the rim gives $B\tau=T/\zeta$, which supplies the first two entries. The determinant supplies the third. In particular the complete shape matrix and spatial pose are prescribed. In inward spherical Fermi distance $u$, the boundary values $h,h_u=X\cdot b,h_{uu}=B_{bb}-h$ hard-code all these traces. The corresponding quadratic Taylor extension gives $B>0$ on some positive-width collar by compactness and continuity for smooth regular data. It supplies only the boundary two-jet. If the incoming meridional curvature derivative $K_s$ is to be continued, require $K_u=K_s\zeta/K_R$: in fact $\langle U,Bb\rangle=\zeta/K_R$ and the tangential derivative of $K_R$ is zero. In this collar the determinant derivative fixes $h_{uuu}$ linearly since $B_{\tau\tau}>0$. Higher prescribed smooth germs are additional data where required.

## Second-order global system, including round pole plateaux

Seek smooth $h,v$ on $\overline{\mathcal D}$, a positive smooth one-variable function $d$, and a number $T_*>0$, subject to the support traces and
\[
 B>0,\qquad \det B=d(v),\qquad
 |\operatorname{adj}(B)\nabla v|^2=2v\,d(v)^2.                    \tag{1}
\]
Require that $v$ have a unique zero at an interior nondegenerate minimum, $0<v<T_*^2/2$ elsewhere in the interior, and $v=T_*^2/2$ on the boundary. All gradients in (1) are spherical. The unit gradient condition in the actual metric is $|\nabla_G v|^2=2v$. For $t=\sqrt{2v}>0$ it yields $|\nabla_G t|=1$; integral curves of $\nabla_G t$ are unit geodesics. The negative-gradient trajectory from any interior point continues for exactly time $t$ to the pole: all positive sublevels below the rim are compact, the trajectory is unit speed, and its endpoint at time $t$ has $v=0$. Conversely the 1-Lipschitz potential $t$ gives $d_G(\text{pole},x)\ge t(x)$; this holds across the pole by continuity and segment splitting. The constructed path attains equality. Any minimizing path must move along the gradient off its endpoint, so it is unique. A small ordinary geodesic circle about the smooth pole can now be flowed to every higher level; away from the pole the normalized flow gives diffeomorphic levels, including the boundary by transversality. This proves the absence of a cut locus in this disk.

Parameterize rays by their initial unit tangent angle $\theta$ at the pole. In these coordinates $G=dt^2+J(t,\theta)^2 d\theta^2$. The geodesic Jacobi equation is $J_{tt}+d(t^2/2)^{-1}J=0$, with $J(0)=0,J_t(0)=1$. Uniqueness gives $J=r(t)$ independent of angle. Thus the complete actual metric is radial, allowing a constant-curvature pole neighborhood and any turning of $K(t)>0$. The rim length gives $r(T_*)=R$; its inherited geodesic curvature gives $r'(T_*)=-p$, and $r''(T_*)=-K_R R$. Circumferential arclength identifies $\theta$ with the incoming $q$ up to one phase and orientation. The matched $X,\nu,\mathcal S$ fix the physical frame and the radial, mixed and angular second derivatives via Gauss–Weingarten in this chart. This yields a $C^2$ seam. Specifying higher smooth metric derivatives requires the corresponding curvature germs. Conversely any smooth true radial positive disk satisfying the Jordan and orientation assumptions yields (1) using its own $v=t^2/2$ and $d=1/K(t)$, when this is smooth as a function of $v$ at the pole (as for a smooth radial metric).

There is also a test directly on an actual smooth cap with one nondegenerate curvature extremum at the pole, no other critical points, constant curvature on the rim, and connected regular curvature levels. If $dK\wedge d|\nabla_G K|^2=0$, then $|\nabla_G K|^2=\Phi(K)>0$ on the annulus. Integrating $|dK|/\sqrt{\Phi(K)}$ from the extremal value yields $t$. The integral is finite at a nondegenerate extremum since $\Phi(K)$ is bounded above and below by positive multiples of the distance to the extremal value. The preceding flow and Jacobi proof applies. Formula (1) avoids differentiation of $K$ and the monotonicity restriction in this test.

For use in a spherical Fermi chart, write $a=B_{\tau\tau},b_1=B_{\tau b},c=B_{bb}$, $v_\tau$ for the unit tangential derivative. For $a>0$ one has $c=(d+b_1^2)/a$. The inward branch of the clock satisfies locally
\[
 v_u=\frac{b_1(a+c)v_\tau-d\sqrt{\,2v(a^2+b_1^2)-v_\tau^2\,}}{a^2+b_1^2}.
\]
This follows by solving the quadratic in (1). The displayed sign is fixed at the rim by $v_u=-T_*\zeta/K_R$. The formula need not be advanced as an elliptic Cauchy problem, nor used beyond a Fermi caustic; (1) is an intrinsic boundary problem on the fixed normal disk.

## Actual hard rim and remaining conditions

For the \(\alpha_0=1.28\) curvature-limited Gaussian shoulder from `turn_prefix.js`, use `const f=require('./turn_prefix').run(1024,1040,undefined,3200); console.log(require('./polar_full_support').supportTrace(f.pre).report)` in the same `circle_front` directory. The complete input is the published cold stage-three source; no numerical contour is an external input. At the cut \(R=.95031450734,p=.36380150895,K_R=.0004127681505\), 1024 angular samples gave \(\nu_z\) from \(-.850323\) to \(-.121603\), \(\partial_q\arg(\nu_x+i\nu_y)\) from \(.440514\) to \(2.990316\), turn \(6.28318530727\) and area \(8.56901760310\) versus \(2\pi(1+p)=8.56901760293\). The rim support ranges from .140625 to 1.145302 about this waist origin; \(B_{\tau\tau}\) ranges from .320173 to 4.099266 and \(B_{bb}\) from 591.000 to 7566.735. The large second normal derivative is a real conditioning cost near the parabolic rim. These are numerical values; strict all-angle verification of the Jordan condition, a global positive solution of (1), the joined waist-to-pole embedding, and the final physical diameter and reach still have to be established for this input.