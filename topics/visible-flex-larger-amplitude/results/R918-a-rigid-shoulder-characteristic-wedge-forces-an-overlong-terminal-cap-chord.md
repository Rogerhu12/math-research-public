# R918. The fixed right shoulder of R915 forces a material point whose terminal cap chord is too long

For the **new strictly concave R915 sphere**, at its actual terminal phase there is no \(C^2\) exact isometric immersion agreeing with both the prescribed rigid right-end shoulder and the prescribed cap. Take the angular foot on its original right outer transition at \(\psi=1.05\), and the true radial arclength \(u=L-.47\). The entire Cartesian position there must still be its original right rigid position. The prescribed cap at \(u=L\) on the *same angular material meridian* is at squared distance greater than \(.47^2+.002\) from it. The intervening material segment has length precisely \(.47\).

This obstruction uses the negative Gaussian curvature on the new actual shoulder and a degenerately hyperbolic Cauchy problem starting at its rigid angular edge. It needs no radius assumption, no formula for the unknown shoulder, and no derivative in phase. R914 used flat cap rulings on a different fixed metric and does not prove the present result. No uniform instability threshold for arbitrary \(10^{-6}\) nearly isometric immersions is asserted here.

## Which portions really supply the Cauchy data

Use the right upper long graph on the positive axial side. Write \(s\) for its original angular arclength and \(u\) for the original transverse arclength, with \(0<u<L\) in the shoulder. Starting from the exterior rigid guard, use increasing \(\xi\) as arclength *inward* from the point \(X=X_3\) where the right outer transition starts. Put \(k(\xi)=|\kappa_0(s)|\), the positive turning magnitude on this original concave arm. In these material coordinates the original metric, Gauss curvature and the comparison field are
\[
 \begin{split}
 g&=du^2+H(u,\xi)^2d\xi^2,\qquad H=1+k(\xi)d(u),\\
 K&=-k(\xi)\cos\alpha(u)\alpha'(u)/H,\\
 F_*&=\Gamma_0(s)+d(u)j_0(s)+(B+p_r(u))e_y .
 \end{split}                                                         \tag{1}
\]
The right chamber and its open end collars have the identity as their actual rigid motion. The comparison field is the original immersion, a true exact solution for this metric. It supplies Cauchy data only where the proposed terminal field is required, or proved, to equal it.

If the prescribed open rigid overlap ends within the straight exterior guard, equality propagates across the remainder of that guard to \(X_3\) for every interior \(u\). Indeed \(k=0\) in the straight guard and \(ds^2+du^2\) are Euclidean coordinates. The rigid overlap contains genuine nonplanar points with \(II_{uu}=\pm\alpha'(u)\ne0,\ II_{su}=II_{ss}=0\) for each \(0<u<L\). The flat developability theorem quoted in R914 (De Lellis–Pakzad, 2020 preprint, Definition 1 and Theorem 1, p. 3) continues the constant Cartesian gradient along the only ruling, the angular material line, through the whole connected guard. Integrating along the line gives the same rigid position. An exact \(C^2\) field then has the same full boundary two-jet at \(\xi=0\). This reasoning requires actual rigid data on an open complete radial end collar, as in R915. Specifying only some isolated end points of a different physical problem would not imply it. [De Lellis and Pakzad, primary preprint](https://www.math.ias.edu/delellis/sites/math.ias.edu.delellis/files/Holder-developable-arxiv.pdf)

On the actual first part of the inward outer transition \(k(\xi)=\xi^7 d_0(\xi)\), with \(d_0>0\) smooth one-sided up to zero. To check the order, the ideal incoming horizontal increment is \(\psi+\sin\beta-\sin\theta_0\), where \(\cos\theta_0=\cos\beta/\sqrt{1-C\sin^2\psi}\). Since \(C>0,\ \sin\beta\cos\beta>0\), \(\beta-\theta_0\) starts with a strictly positive multiple of \(\psi^2\); ideal horizontal increment starts with \(\psi\) and has nonzero derivative there. The softened horizontal clock has derivative proportional to \(S_5(v)=10v^3-15v^4+6v^5\) at this end, and hence the ideal increment starts in degree four in the physical horizontal increment. Actual arclength has a positive smooth derivative there since \(\cos\theta_0\to\cos\beta>0\). Differentiating the resulting degree-eight angle change gives exactly the order claimed. All these expansions concern the *original* metric. Before the chosen \(\psi=1.05\) mark, \(k>0\) at every interior point of this transition.

## Degenerate one-sided uniqueness at spatial \(C^2\)

Fix a compact radial interval strictly inside \(0<u<L\). The real \(\alpha'>0,\ \cos\alpha>0\) there. The \(u\)-lines are geodesics and already give the geodesic-space chart needed by R898. We give the higher-degeneracy argument because R898's quadratic boundary order does not directly apply. Locally write \(m=7\), \(K=-\xi^m a_0(\xi,u)^2\), with \(a_0>0\) and one-sided \(C^1\) bounds including its reciprocal. From the actual formula for \(H\),
\[
 H-1,\ H_u,\ H_{uu}=O(\xi^m),\qquad H_\xi,H_{u\xi}=O(\xi^{m-1}).
\tag{2}
\]
The real radial clock has sufficient regularity at its internal joins for these first coefficient derivatives. For example its shoulder-angle derivative is \(C^1\) through the softened clock joins and through the onset \(U\); on the compact interior radial interval \(\alpha'\) stays strictly positive, also at \(U\).

Suppose \(F\) is a competing exact \(C^2\) immersion agreeing on the rigid side. Choose a fixed unit \(e_0\) close to the common spatial normal at a point of the initial radial interval. For \(z=e_0\cdot F\) and \(z_*=e_0\cdot F_*\), the common \(z_{uu}\ne0\) and \(1-|\nabla z|_g^2>0\) persist on a small one-sided neighborhood. The former uses the actual nonzero normal curvature \(\alpha'\) and the geodesic \(u\) direction. Use the partial Legendre transform \(p=z_u,\ Z=z-pu\), so \(u=-Z_p\), with common independent coordinates \((\xi,p)\) on a smaller initial rectangle. The transformed functions are \(C^2\). The height identity \(\det\nabla_g^2 z=K H^2(1-|dz|_g^2)\) follows from the Gauss equation and \(\nabla_g^2 z=(e_0\cdot n)II\). For a \(C^2\) immersion the moving-frame Gauss identity holds distributionally, and both determinant sides are continuous; this is the same regularity argument as in R898.

With metric coefficients evaluated at \(u=-Z_p\), the transformed equation is
\[
 Z_{\xi\xi}+2c Z_{\xi p}+(c^2-\xi^m a^2)Z_{pp}=b,\quad
 c=(H_u/H)Z_\xi,\quad b=(H_\xi/H)Z_\xi-H H_u p,\quad
 a^2=a_0^2 H^2(1-p^2-Z_\xi^2/H^2)>0 .                                \tag{3}
\]
Indeed \(z_{uu}=-1/Z_{pp}\), \(Z_{\xi p}=z_{\xi u}/z_{uu}\), and \(Z_{\xi\xi}=z_{\xi\xi}-z_{\xi u}^2/z_{uu}\); substitution of the covariant mixed and \(\xi\xi\) Hessian entries gives (3). The actual \(a,c\) are \(C^1\), with positive lower bound on \(a\); no third derivative of \(F\) enters. In particular \(c,c_p=O(\xi^m)\) and \(c_\xi=O(\xi^{m-1})\).

Subtract (3) for the two fields, retaining the competitor's leading coefficients, and put \(V=Z-Z_*\). The lower-order difference is \(l_1 V_\xi+l_2 V_p\), with \(l_1=O(1)\), \(l_2=O(\xi^{m-1})\). To see this use the mean value formula in \((-Z_p,Z_\xi)\) on a smaller common domain, multiplying by the bounded second derivatives of the comparison. The \(u\)-derivative in \(b\) is \(O(\xi^{m-1})\) by (2); those in \(c\) and \(c^2-\xi^m a^2\) are \(O(\xi^m)\). The first-jet variations entering \(l_1\) are bounded. Use \({\cal D}=\partial_\xi+c\partial_p\); the same lower-order bounds persist since \({\cal D}c=O(\xi^{m-1})\).

The common starting Cauchy data give \(V=V_\xi=V_p=0\) on the starting interval. Mere equality of two \(C^2\) boundary jets would by itself only give \(V_\xi=o(\xi)\); this is insufficient for the order seven. Instead \(V_p=O(\xi)\) follows from \(C^2\) and the starting data, while \(V_{\xi p},V_{pp}\) are bounded. The actual subtracted equation in (3) yields at each fixed \(p\)
\[
             |V_{\xi\xi}|\le C|V_\xi|+C\xi^m .
\]
Integrating from zero gives \(V_\xi=O(\xi^{m+1})\) uniformly on compact smaller intervals. This rate is supplied by the equation, without differentiating it in the material variables.

Set \(U={\cal D}V,\ W=\xi^{m/2}aV_p\). On \(\xi>0\) their real equations have the symmetric principal part
\[
 \begin{split}
 {\cal D}U-\xi^{m/2}a W_p&=O(1)U+O(1)W,\\
 {\cal D}W-\xi^{m/2}a U_p
       &=\big[m/(2\xi)+({\cal D}a)/a-c_p\big]W .
 \end{split}
\]
In the first line the crucial lower-order term is
\(O(\xi^{m-1})V_p=O(\xi^{m/2-1})W\), bounded since \(m\ge2\). The two coefficient speeds are \(c\pm\xi^{m/2}a\). Choose a shrinking \(p\)-interval whose endpoints move strictly inward faster than the respective speeds on a small one-sided rectangle. Its lateral energy flux is nonpositive. Integrating the two equations against \(U,W\) gives for \(\mathcal E(\xi)=\int(U^2+W^2)\,dp\)
\[
      \mathcal E'(\xi)\le[m/\xi+C]\mathcal E(\xi).
\]
At \(\delta>0\) the preceding pointwise estimates give \(U=O(\delta^{m+1})\), \(W=O(\delta^{m/2+1})\), hence \(\mathcal E(\delta)=O(\delta^{m+2})\). The factor \((\xi/\delta)^m e^{C(\xi-\delta)}\) is therefore harmless when \(\delta\downarrow0\). It follows that the two heights agree on a one-sided neighborhood. Use three linearly independent choices of \(e_0\) close to the original normal and invert \(u=-Z_p\) to obtain equality of all three physical coordinates. A finite cover starts equality on a band for any compact initial radial segment. No analyticity, temporal smoothness or preassigned higher boundary jet of the unknown was used.

## Propagation to a specified real point of the outer transition

Define the increasing original meridional coordinate
\[
       \zeta(u)=\int_0^u\sqrt{\alpha'(v)/\cos\alpha(v)}\,dv .
\]
It extends continuously to \(L\). At \(u=0\) the integrand is bounded; near \(L\), \(1-\!S_5(u/L)\) vanishes to order three with positive coefficient and the softened quarter adds a nonnegative complementary angle. There \(\pi/2-\alpha(u)\) is bounded below by a positive constant times \((L-u)^3\), while \(\alpha'=O((L-u)^2)\). Thus the integrand is \(O((L-u)^{-1/2})\).

On every interior curved part the original solution has, up to one common choice of unit normal, \(II_{uu}=\alpha'\), \(II_{\xi u}=0\), \(II_{\xi\xi}=-H k\cos\alpha\). Its two material characteristic lines are the null directions of this second form, hence
\[
        \left|\frac{d\zeta}{d\xi}\right|=\sqrt{k(\xi)H(u,\xi)}
                       \le\sqrt{k(\xi)(1+d_L k(\xi))}.
\tag{4}
\]
To see the characteristic identification, linearize the height determinant at the comparison first and second jets: the principal matrix is the cofactor of \(\nabla_g^2 z=(e_0\cdot n)II\). In two dimensions the covector annihilating a material tangent is characteristic precisely when the second form vanishes on that tangent. The partial Legendre change leaves these directions unchanged when pulled back at the common state. The positive factor in the direction calculation does not involve a lower bound on the unknown immersion's reach.

It follows that a target mark \((u_*,\xi_*)\) is fixed if
\[
 S_*=\int_0^{\xi_*}\sqrt{k(1+d_L k)}\,d\xi
             <\min\{\zeta(u_*),\zeta(L)-\zeta(u_*)\}.                 \tag{5}
\]
For completeness choose a compact initial subinterval of \((0,\zeta(L))\) whose endpoints are closer to those full end values than the strict margin in (5). Start with the common band just proved. Move each lateral boundary inward at the bound in (4) plus a small positive constant, small enough that the mark remains strictly inside. On every truncated positive-\(\xi\) range these boundaries and the intervening radial intervals are compactly contained in \(0<u<L\), where \(K<0\) and \(II_{uu}\ne0\) for the comparison. At any limiting point of agreement use three independent heights with \(z_{uu}\ne0\). Equation (3) there is strictly hyperbolic, with \(C^1\) leading coefficients depending only on the competing transformed first jet, bounded lower-order difference coefficients, and positive separation of its characteristic speeds. In an interior chart use the equality of the two states and their jets on the last common cross-section. The principal directions then agree with the comparison directions (4); by continuity their slopes remain inside the strict inward lateral bounds on a small neighborhood of each lateral endpoint. Pulling the material boundary to the Legendre coordinates preserves the sign of the characteristic energy flux there after orienting the interval in increasing \(p\). Equivalently one may use the smaller characteristic cones based on the last common cross-section, bounded by strictly faster lateral speeds. The usual squared energy for the two components of the difference now has a bounded coefficient on that neighborhood, so zero incoming data continue into it. Cover the compact cross-section, including the two moving side points, by finitely many such neighborhoods. This extends equality beyond any alleged first failure. This uses only strict local margins at a point of existing agreement and continuity of the actual second jets, not an a priori common characteristic field away from agreement. It proves (5) on the entire specified interval.

The real mark in (5) will be \(\psi=1.05,\ u_*=L-.47\). With \(\theta=\theta_0(1.05)\) on the outer transition, the following bounds are convenient:
\[
   .728<\theta<.735,\quad .665<\sin\theta<.670,\quad
   \sin\theta_0(.55)>.913,\quad .938<\sin\beta<.940,\quad
   \cos\beta>.343,\quad \sin(1.05)<.868 .                             \tag{6}
\]
They follow by inserting \(C=(1-\cos^2(1.22)/\cos^2(.16))/\sin^2(1.16)\) in the R915 outer formula. These loose strict inequalities can also be obtained using the alternating Taylor bounds through degrees 13 and 14 for sine and cosine at the displayed rational arguments and at .728,.735, comparing cosines to bound \(\theta\).

For the angular integral Cauchy–Schwarz gives \(S_*\le\sqrt{\Delta\theta(\Delta s+d_L\Delta\theta)}\) with \(\Delta\theta=\beta-\theta\), since \(\int k\,d\xi=\Delta\theta\). Inward ideal horizontal width from the guard to cap-angle parameter \(b\) is \(b+\sin\beta-\sin\theta_0(b)\). The actual softened clock traverses horizontal ideal width with derivative at most one and has entire extra horizontal width less than .002 on this outer transition. Indeed the ideal width is \(\gamma+\sin\beta-\sin p_o<1.95\), and the real overhead factor is \(.001/.999\). Multiplication by \(\sec\beta\) gives an arclength overhead less than .006. For the ideal arclength, \(\sec\theta_0(\psi)=\sqrt{1-C\sin^2\psi}/\cos\beta\le \cos\psi/\cos\beta\), and the inward term \(-\sec\theta_0\,d\sin\theta_0=-d\theta_0\) integrates to \(\Delta\theta\). Thus
\[
 S_*\le
 \sqrt{(\beta-\theta)\big[(1+d_L)(\beta-\theta)+\sin(1.05)/\cos\beta+.006\big]}
 <\sqrt{.492[\,2.101(.492)+.868/.343+.006\,]}<1.327 .                \tag{7}
\]

For the lower radial capacity first count the actual shallow section. Its radius parameter is \(U_0=8.24\), \(\epsilon=.008\), \(L=U_0+1.02\pi/2+10^{-6}\). The term \(\epsilon S_5(u/L)\) alone gives
\[
  \zeta(U_0)\ge
  \sqrt{30\epsilon L}\left[\frac{(U_0/L)^2}{2}
                              -\frac{(U_0/L)^3}{3}\right]>.23 .
\]
Everywhere \(0<\alpha'\le1\) in the open interval, so changing variable to \(\alpha\) gives \(d\zeta\ge d\alpha/\sqrt{\cos\alpha}\). The endpoint slope bound gives \(\alpha(L-.47)\ge\pi/2-.47>1.10\); also \(\alpha(U_0)\le.008\). Since \(-\log\cos z\ge z^2/2\) and \(1/\sqrt{\cos z}\ge1+z^2/4\),
\[
 \zeta(u_*)>.23+1.10-.008+(1.10^3-.008^3)/12>1.42 .
\tag{8}
\]
For the upper radial capacity the unblended quarter has width \(\rho\pi/2+e\), \(\rho=1.02,\ e=10^{-6}\), begins at zero and has slope at most \(1/\rho\). Therefore
\(\pi/2-\alpha(L-z)\ge(1-2\epsilon/\pi)(z-e)/\rho\) at \(e\le z\le .47\). Using \(\sin v\le v\) in the last angular integral gives
\[
 \zeta(L)-\zeta(u_*)\ge
   \int_{\alpha(u_*)}^{\pi/2}\frac{d\alpha}{\sqrt{\cos\alpha}}
   \ge2\sqrt{\pi/2-\alpha(u_*)}
   \ge2\sqrt{(1-2\epsilon/\pi)(.47-e)/\rho}>1.35.                    \tag{9}
\]
Equations (7)–(9) verify the strict two-sided interior of (5), with room to truncate the radial interval and give both sides a strict inward slope. Thus this particular material point and its neighboring open patch have exactly their original spatial position, frame and two-jets in *any* exact completion of these rigid right data.

## The actual cap at the very same angular material mark

Let \(x(s_*)\) be the true R915 central abscissa of this mark and
\[
                    E=x(s_*)+d_L\sin\theta
\]
its true original cap abscissa. It is important to calculate the cap angle at \(E\), not at \(x(s_*)\). The inward horizontal distance from \(X_3\) satisfies, by (6) and the nonnegative softened overhead,
\[
 X_3-E\ge1.05+\sin\beta-(1+d_L)\sin\theta
        > 1.05+.938-2.101(.670)>.580 .
\]
The distance to the mark with \(\psi=.55\) on this transition is at most
\(.55+\sin\beta-\sin\theta_0(.55)+.002<.579\), using (6). Also \(E>x(s_*)\), so \(E\) lies strictly on the same outer transition with \(.55<\psi(E)<1.05\). Right-end normalization and the upper-cap sign at terminal time give the *positive* quantities
\[
 \begin{split}
 F&=f_1(E)-E=\int_E^{X_e}(1-\cos\psi(X))\,dX
                       \ge .55-\sin(.55)>.0273,\\
 G&=G_1(E)=\int_E^{X_e}\sin\psi(X)\,dX
                       \ge 1-\cos(.55)>.1474 .
 \end{split}                                                         \tag{10}
\]
The subscript 1 refers to \(\tau=1\), actual \(t=.9\). Both lower bounds use the entire portion from \(\psi=0\) to .55 and \(dX\ge|d\psi|\) there. The exterior guard contributes zero. There is no separate choice of pose for this cap point.

Put \(l=.47,\ D_d=d_L-d(L-l),\ D_p=p_*-p_r(L-l)\). On this last interval \(\alpha(L-v)\ge\pi/2-v\), hence \(D_d\ge\sin l>.452\) and \(0\le D_p\le l^2/2=.11045\). The true original meridian from the fixed point to the cap has length \(l\) and spatial curvature bounded by \(\alpha'\le1\). Its original chord \(b_0\) obeys \(|b_0|^2\ge4\sin^2(l/2)\ge l^2-l^4/12\). Indeed the tangent scalar product at arc separation \(v\le l<\pi\) is at least \(\cos v\); integrate over the two arc variables.

At the terminal phase the original chord components are
\((D_d\sin\theta,D_p,-D_d\cos\theta)\) and the required chord differs by \((F,-G,0)\). Thus
\[
 \begin{split}
 |b_1|^2-l^2&\ge
    2D_d\sin\theta F+F^2+G(G-2D_p)-l^4/12\\
 &> 2(.452)(.665)(.0273)+(.0273)^2
              +.1474[.1474-(.47)^2]-(.47)^4/12
    >.002 . 
 \end{split}                                                         \tag{11}
\]
For the third term the function \(g\mapsto g(g-2D_p)\) is increasing on the relevant \(g\ge .1474>D_p\). The last comparison in (11) is an inequality of terminating rationals. This positive excess is in the squared-distance units of the actual original sphere. The alleged exact immersion carries the genuine intervening radial material segment to a spatial curve of length \(l\), which cannot have this chord.

The original exact cap and middle pieces and the independently valid transverse shooting result of R915 remain as proved. The obstruction is to paying their other Gram entries **together with the true prescribed rigid radial end collar**. It applies already at the single terminal phase. Relaxing that collar, changing where the cap actually starts to compress, or changing the fixed metric alters the Cauchy or endpoint problem and requires a new check. In particular the \(+.002\) chord excess follows after exact Cauchy propagation; no claim is made that a near-isometry with only a uniform Gram error has the same fixed point.
