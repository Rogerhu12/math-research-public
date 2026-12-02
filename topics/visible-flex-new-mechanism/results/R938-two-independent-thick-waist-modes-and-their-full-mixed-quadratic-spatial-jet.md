# Two independent bending directions and their full mixed quadratic jet on one thick closed input

There is one smooth, closed, embedded rotational initial surface with \(\operatorname{reach}(F_0)>.15D\), \(D=\operatorname{diam}F_0\), for which a frequency-two waist-curvature bending and an independent frequency-four waist-torsion bending are simultaneously regular at both poles. Their two squares and their mixed product all admit spatial second-order isometry coefficients on this same surface. The waist is an actual finite developable with its full labelled flat metric. The construction uses a symmetry exchanging the two caps and permits a nonzero centreline torsion already at first order.

Equivalently, for two small parameters \(x,y\) there are spatial coefficient fields
\[
 F_0+xV+yW+x^2P+xyQ+y^2S
\]
whose pullback metric has zero coefficients of every positive total degree through two. The classes of \(V,W\) mod ambient Euclidean motions are independent. This theorem supplies initial data and a quadratic isometry jet. Higher-order cap compatibility and a finite macroscopic isometric motion remain open.

## A finite belt exchanging the two ends

Write \(u\) for the \(2\pi\)-periodic centreline arclength, \(e_r=(\cos u,\sin u,0)\), \(e=(-\sin u,\cos u,0)\), and \(R=\operatorname{diag}(1,-1,-1)\). Prescribe its unit tangent by
\[
 T(u)=(-\sqrt{1-g(u)^2}\sin\theta(u),\
        \sqrt{1-g(u)^2}\cos\theta(u),\ g(u)),
\]
where \(\theta(-u)=-\theta(u),\ \theta(u+\pi)=\theta(u)+\pi\), and \(g\) is even, \(\pi\)-periodic, of mean zero, and has \(\|g\|_\infty<1\). The horizontal components integrate to zero by the half-turn, the vertical component by its mean. The centred primitive is a closed curve \(c\) and \(T(-u)=-RT(u),\ c(-u)=Rc(u)\). Near the circle its curvature \(\kappa\) is positive. Its Frenet normal and binormal satisfy \(N(-u)=RN(u),\ B(-u)=-RB(u)\); the torsion and \(\eta=\tau/\kappa\) are even.

For half-width \(a>0\) use the [exact rectifying belt](R938-an-exact-nonplanar-material-belt-and-cubic-matching-of-two-different-caps.md), \(X(\xi,v)=c(u)+v(B+\eta T)\), \(\xi=u+v\eta(u)\). The small-amplitude condition \(a\|\eta'\|_\infty<1\) gives the unique true material labels \((\xi,v)\). Then
\[
 X(-\xi,-v)=RX(\xi,v),\qquad
 (l,m,n)=\frac{\kappa}{1+v\eta'}(1,-\eta,\eta^2).
\]
In particular a single upper cap matching this belt determines the lower one by the exact fixed material reflection and ambient rotation. The belt also has the spatial half-turn about its vertical axis under \(\xi\mapsto\xi+\pi\), so only even angular Fourier frequencies are needed. The first tangent-angle choice \(\theta=u+(x/2)\sin2u\) produces unit \(x\cos 2u\) curvature variation and zero torsion variation. For \(g=y\cos4u\), the circular Frenet formula \(\delta\tau=g+g''\) gives \(-15y\cos4u\) and zero first curvature variation. Thus these two centreline controls are geometrically independent. More generally an additional \(\sin(ju)\) in \(\theta\) or \(\cos(ju)\) in \(g\) at any higher order independently changes the degree under consideration in the centreline cosine curvature or cosine mixed shape, with nonzero linear factors for every even \(j\ge2\). Lower-order terms in the exact belt are carried along in these statements.

## A thick reference with both required resonances

Use the [inverse canonical material](R938-a-functional-inverse-construction-of-closed-inputs-with-an-exact-waist-mode.md). Start from the continuous piecewise smooth profile
\[
 w_*(s)=0\ (s\le0),\qquad
 w_*(s)=\tan(2s)\ (0\le s\le\pi/8),\qquad
 w_*(s)=1\ (s\ge\pi/8).
\]
Its dimensionless \(q_*=w_*^2-w_*'/2\) is \(0,-1,1\) on the three open portions. For an even nonnegative smooth unit-mass mollifier supported in \([-1,1]\), let \(w_\epsilon(s)=(\rho_\epsilon*w_*)(s-2\epsilon)\). It is zero on an open initial waist collar, one on an open tail, and between zero and one throughout. Its canonical potential is
\[
 q_\epsilon=q_*(\,\cdot-2\epsilon)*\rho_\epsilon
       -\big((w_*^2*\rho_\epsilon)-(w_* *\rho_\epsilon)^2\big)(\,\cdot-2\epsilon).
\]
Since \(w_*\) is Lipschitz with constant four, the variance term is nonnegative and at most \(16\epsilon^2\) (the range over one convolution window has length at most \(8\epsilon\)). Thus \(|q_\epsilon|\le1+16\epsilon^2\) and \(q_\epsilon\to q_*\) in \(L^1\) on each compact interval. Fundamental matrices of \(Y''=qY\) and of all the finitely many linear modes below converge uniformly on compact intervals by the integral equation and Grönwall. The actual seam can be taken at \(s_\epsilon=\pi/8+3\epsilon\), where the new potential is already one.

At the limiting seam \(Y=\cos(\pi/8),\ Y'=-\sin(\pi/8)\) and \(\chi=\sqrt{Y^2-Y'^2}=2^{-1/4}\). For a fixed \(j\), use the canonical unit-sphere pair \(A'=j B,\ B'=j q A\). Write \(H_j^A,H_j^B\) for the actual pole irregularity \(j(A+B)\) at the seam of the respective unit waist columns \((1,0),(0,1)\). The limiting values are
\[
 H_j^A=j[\cos(j\pi/8)-\sin(j\pi/8)],\qquad
 H_j^B=j[\sin(j\pi/8)+\cos(j\pi/8)] .
\]
For every \(\epsilon\), \(H_2^A=0\) **exactly**, by the inverse solution \(A=\exp(-2\int w_\epsilon),\ B=-w_\epsilon A\). For the other sector, represent a sine angular \(A\) with its conjugate negative-cosine \(B\); it has the same linear two-column system. Since the original waist radius is one, physical width \(a\) corresponds to a unit-sphere canonical belt length \(a/\chi_\epsilon\). A centreline pure mixed mode therefore has at the upper attachment \((A,B)=(ja/\chi_\epsilon,1)\) up to its nonzero normalization. Choose
\[
 a_\epsilon=-\chi_\epsilon H_4^B/(4H_4^A).
\]
There is no division by zero for small \(\epsilon\), since \(H_4^A\to-4,\ H_4^B\to4\). This gives \(a_\epsilon\to 2^{-1/4}/4>0\) and an exactly regular torsional frequency-four field. At the limit the other columns needed below are
\[
 H_4^A=-4,\quad H_8^A=-8,\quad
 H_2^B+2(a/\chi)H_2^A=2\sqrt2,\quad
 H_6^B+6(a/\chi)H_6^A=-9\sqrt2 .
\]
They all remain nonzero on the same sufficiently small-\(\epsilon\) interval. The circular cylinder of the chosen full width and its two identical reflected caps complete the initial material before either bending parameter is varied.

For the limiting negative layer its radius and height increase monotonically, and the far sphere has positive centre height since \(Y'/Y<0\) there. Hence the largest distance from the origin is at its upper or lower pole. Integrating \(z'=\chi/Y^2\) on the core and using the exact sphere gives
\[
 D_*=2\left[\frac{\chi}{4}+\chi\tan(\pi/8)
        +\frac{1+\tan(\pi/8)}{\chi}\right]
     =2\chi\big[2+\tfrac14+\tan(\pi/8)\big]<4.49 .
\]
The limiting circular and meridional principal curvature magnitudes on the core are bounded by \(1\) and \(1/\chi^2=\sqrt2\), respectively. For the smooth references on the entire nonspherical part \(Y_\epsilon\le1+o(1)\), \(Y_\epsilon\ge\cos(\pi/8)-o(1)\), and \(\chi_\epsilon\to2^{-1/4}\). The formula \(\kappa_{\rm mer}=\chi_\epsilon q_\epsilon Y_\epsilon^3/(\chi_\epsilon^2+Y_\epsilon'^2)^{3/2}\) and the analogous circular curvature bound \(|\kappa_{\rm circ}|\le Y_\epsilon\) give a global bound \(B<1.45\) for small \(\epsilon\), including the spherical and cylindrical portions. Uniform convergence of the core meridians and widths, together with the sphere formula (its centre height stays positive), gives \(D<4.55\). The true monotone-height signed-normal injectivity theorem of the inverse construction yields \(\operatorname{reach}(F_0)\ge1/B>.15D\), since \(1.45\cdot4.55\cdot.15<1\). This is a full initial tube estimate.

## Why two mean seam equations follow from Euclidean monodromy

At a spherical latitude let \(p=\sin d>0,\ h=-\cos d,\ \sigma=\sin d>0\). The radial tangent and the circumferential unit tangent are \(T_m=h e_r+\sigma e_z\) and \(e=e_\theta\), with signed normal \(T_m\times e\). Use a common initial frame and position at \(u=0\). For constant perturbations \(c,d_m\) of the circumferential and mixed second forms on that circle, the variation of angular rotation in world coordinates obeys
\[
 \Omega'(u)=p c\,T_m(u)-p d_m\,e(u),\quad \Omega(0)=0,\qquad
 \dot X'(u)=p\,\Omega(u)\mathbin{\times}e(u).
\]
These identities follow by differentiating the angular frame system \(e_u=-hT_m+plN,\ (T_m)_u=he+pmN\). Thus the vertical component of the full-circle infinitesimal rotation is \(2\pi p\sigma c\). For \(c=0\), \(\Omega=-p d_m(e_r(u)-e_r(0))\), and the total vertical translation is \(-2\pi p^2d_m\). For \(d_m=0\), the horizontal part of \(\Omega\) is a multiple of \(e(u)-e(0)\), whose cross product with \(e(u)\) integrates to zero. The angular endpoint map consisting of vertical rotation (in a chart at the identity) and vertical translation consequently has invertible derivative \(\operatorname{diag}(2\pi p\sigma,-2\pi p^2)\) on these two constants.

In particular two spatial shape jets on the annulus and disk, whose lower orders agree and whose given-order nonconstant \(l,m\) traces agree, cannot differ in the two means at that order. The annulus has identity Euclidean angular monodromy through the order in question by propagation from the actual closed belt, and the smooth disk has identity monodromy through that order by simple connectivity. At the first differing order the two endpoint values differ by precisely the linear map just computed, forcing both constants to vanish. This reasoning also works for actual data sufficiently close to the circular latitude whenever the two differences are constants and both angular monodromies are the identity: continuous dependence of the angular ODE in \(C^0\) makes the averaged two-by-two Jacobian along the line segment of traces invertible. No hypothesis on the total torsion of an arbitrary centreline is used to discard a seam equation.

## The mixed quadratic spatial jet

The curvature first mode on the upper cap has cosine \(l,n\) and sine \(m\) at frequency two; the torsional one has sine \(l,n\) and cosine \(m\) at frequency four. These statements follow from the belt initial data and the separate real linear transfer. They both match genuine regular spherical fields. At degree two the linear unknowns enter with the very same boundary columns. For clarity the complete list of positive forced sectors is

| Parameter monomial | Angular type of \(l\) | Frequencies | Adjustable central data |
|---|---|---|---|
| \(x^2\) | cosine | 4 | curvature 4 |
| \(xy\) | sine | 2, 6 | mixed 2, 6 |
| \(y^2\) | cosine | 8 | curvature 8 |

The table includes the quadratic corrections from the exact belt as well as annular and disk forcing. For the cap it follows directly by taking Fourier products of the two first modes in Gauss and the two linear Codazzi equations. On the belt it can also be checked by symmetry separately for the two parameters. Reflection in the original waist plane sends \(g\) to \(-g\) and exchanges the upper and lower belt ends. Composing with \(R\) gives a vertical-plane reflection mapping the upper end to itself and \(\xi\) to \(-\xi\), with \(g\) reversed. Hence upper \(l\) is even under angular reflection at orders \(x^2,y^2\), and odd at order \(xy\); upper \(m\) has the opposite parities. The Fourier frequencies are sums and differences of the original frequencies since the differentiated circular frame and the exact scalar belt formulas are rotationally equivariant. Alternatively, at the centreline \(\kappa=[(1-g^2)\theta'^2+g'^2/(1-g^2)]^{1/2}\) and \(\tau\) is odd under \(g\mapsto-g\); expansion of \(\kappa/(1+v\eta')\), \(-\eta\kappa/(1+v\eta')\) at the inverse material label gives exactly the same positive sectors. Centreline mean contributions from \(g^2\) are retained.

For each listed frequency solve the forced annular system, with the central scalar in the last column initially set to zero, and match its regular disk particular. Such a smooth polar particular exists by the [finite polar polynomial construction](R938-the-mean-polar-mode-at-every-order-and-the-fourth-to-fifth-waist-jet.md). At this order it also follows directly from \(\partial_{\bar\zeta}q_2=\lambda^2\partial_\zeta H_2\): the first Hopf differential is a holomorphic polynomial from frequencies two and four, \(H_2=|q_1|^2/(2\lambda^4)\), \(\lambda=2/(1+|\zeta|^2)\). The right hand side is a polynomial in \(\zeta,\bar\zeta\), so termwise \(\bar\zeta\)-integration produces a regular polynomial particular on the entire finite stereographic disk even when \(d>\pi/2\). For each positive \(j\ge2\), its free complex multiple of \(\zeta^{j-2}\) matches the first annular trace; the remaining linear spherical mismatch is the stated Robin equation. Its coefficient is respectively \(H_4^A,\ H_2^B+2(a_\epsilon/\chi_\epsilon)H_2^A,\ H_6^B+6(a_\epsilon/\chi_\epsilon)H_6^A,\ H_8^A\), up to the nonzero centreline control normalization. All are nonzero. Thus every positive sector is solved, and every other positive sector is unforced with zero solution. The preceding Euclidean-monodromy computation matches both remaining means. Gauss determines the remaining meridional second form on the seam through the same order.

Finally integrate the parameterwise truncated Euclidean frame and position connection on the annulus and genuine disk. Its curvature vanishes through degree two by Gauss–Codazzi, and its angular periods vanish through degree two by the closed belt and regular disk. Fixing one common point and frame at each interface gives spatial coefficient fields agreeing with their first and second spatial jets across the seams; rotate the upper construction to the other end by \(R\). Differentiating the Gram identities for this connection gives the asserted two-parameter metric identities. The two first classes are independently nonrigid since one changes the material centreline curvature and the other its material torsion, both invariant under Euclidean motions (with the sign of torsion fixed in a neighborhood of the identity).

The room in the initial full tube is uniform for each fixed sufficiently small \(\epsilon\). The table does not solve the resonant cubic equations, or establish an isometric family reaching a prescribed terminal waist. In particular this reference's diameter is substantially larger than that in the previously certified single-mode fourth-jet example, so its old normalized amplitude cannot be transferred.
