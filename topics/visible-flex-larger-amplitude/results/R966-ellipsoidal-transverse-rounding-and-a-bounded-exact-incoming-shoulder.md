# R966. Transverse ellipsoidal rounding and a new macroscopic face with a bounded exact two-dimensional incoming shoulder

This changes both the original material shell and the terminal face data of R960/R964. A single fixed initial metric is used through the whole stroke. The new closed comparison has reach above .05, initial diameter below 1.50, fixed open grip span above .42, terminal held displacement above .303, and positive Euclidean quotient distance. Its face has two changing coordinate curvatures and a genuine saddle region. Its full first form is pointwise short on the entire sphere, for every comparison phase in the stated orientation. On the actual incoming low-\(z\) shoulder, the original face Cauchy data now have a uniform exact two-dimensional continuation in the same fixed metric from the full face to a specified true material depth greater than .0038, more than eight times the old R964 obstruction depth. The resulting spatial shape operator there has norm below 17, in every phase. This is an actual solution of both Codazzi equations, Gauss, and the physical first-order reconstruction. It is not the constant-ratio section of a fan. The rest of the curved flank and the complete closed isometric surface remain open.

## A fixed smooth body with different end and transverse rounding scales

Use the same compact convex \(C^5\) core \(K\) in \((x,y_0,z)\) as R960. Explicitly \(e=.005\), the function is \(\sum_j[(l_j/.002)_+]^6+(y_0/e)^2\le1\), where \(l_j\le0\) are the affine inequalities
\[
 .10\le x\le .90,\quad -.18\le z\le .30,\quad
 z\le .02+3.5(x-.10),\quad z\le .02+1.4(.90-x).
\]
Their common polygon is \(D\). This convex level has nonzero gradient on its boundary because the minimum is zero in the interior. Add, by Minkowski sum, the solid centered ellipsoid \(\mathcal E\) with coordinate semiaxes
\[
                       (.010,.018,.062)
\]
and then the entire ordinary ball of radius \(R=.10\). Translate vertically by \(e+.018+R=.123\). Denote the resulting solid by \(\Omega\) in material coordinates \((x,y,z)\), and \(S=\partial\Omega\). Thus every actual point of the solid lies in
\[
    -.012\le x\le1.012,\qquad 0\le y\le .246,\qquad -.344\le z\le .464.     \tag{1}
\]
Its whole lower face \(y=0\) is the same polygon \(D\) because the two strictly convex summands have a unique support point in the vertical direction, with zero horizontal displacement.

We record why no seam or loss of boundary regularity was introduced by these two different roundings. The ellipsoid support function \(h(u)=(.010^2u_x^2+.018^2u_y^2+.062^2u_z^2)^{1/2}\) is smooth off the origin. At a core point \(P\) with outward unit normal \(n\), \(P+\nabla h(n)\) is a support point of the new body \(K+\mathcal E\), and all boundary points arise so. The derivative on the tangent plane has the form \(I+J W_K\), where \(W_K=dn\) is positive semidefinite and \(J\) is the positive definite restriction of \(D^2h(n)\) to \(n^\perp\). The product is similar to a positive semidefinite symmetric operator. This derivative is invertible. If two proposed points agree, their decompositions into core and ellipsoid contributions maximize the same supporting functional. The strictly convex, smooth ellipsoid has a unique point of support for that normal and a unique normal at that point; both decompositions therefore have the same ellipsoid point and the same core point. This proves global bijectivity and gives a regular \(C^4\) or better surface with the same outward normal. Its radius-.10 outer parallel has a jointly injective regular signed normal tube for \(|d|<.10\): each point at the radius \(.10+d>0\) has that unique convex projection onto \(K+\mathcal E\); its tangential derivative has positive principal factors. The true corner planes and clearances are part of this one closed body.

The full transverse section is independent of \(x\) on \(.19\le x\le .69\). The core realizes its entire maximal \(y_0,z\) section at each such \(x\), by the two oblique bounds and \(-.182\le z_c\le .302\). The infinite product with this section contains the core. Each added centered summand realizes its maximal transverse section at its zero \(x\) coordinate. Inclusion for the upper bound and centers at the same \(x\) for the reverse inclusion prove the assertion after both sums. In this band the transverse geometry is precisely the core plane section plus the ellipse with semiaxes \(.018,.062\) followed by the radius-.10 circle. In particular the three-dimensional ellipsoid is not being replaced by a transverse disk at the end caps.

The same product argument in fact holds on \(.182\le x\le .697\): the oblique bounds there still exceed the full core maximum .302 on their respective ends. This slightly larger interval will permit a stronger comparison tube below.

## Actual whole comparison, support and all phases

Retain the \(C^3\) easing \(E\) of R960 (the integral of the two symmetric .005 endpoint tapers). Fix
\[
  p=P'=-.80 E((x-.26)/.14),\qquad q=Q'=\varepsilon E((z-.278)/.015),
  \qquad a=1-.60 S_5(t),\quad 0\le t\le1 .
\]
Set the two primitives to zero before their ramps, and fix one sufficiently small \(\varepsilon>0\) for the entire proof. Use exactly the Cartesian formulas
\[
 \begin{split}
 f_a'&=\sqrt{1-a^2p^2},\quad h_a'=\sqrt{1-a^{-2}q^2},\\
 C_a&=(f_a,\,aP+a^{-1}Q,\,h_a),\\
 W&=\sqrt{1-p^2q^2},\quad N_a=W^{-1}(-ap h_a',\,f_a'h_a',\,-q f_a'/a),\\
 F_a(x,y,z)&=C_a(x,z)+yN_a(x,z).
 \end{split}                                                           \tag{2}
\]
Horizontal primitives are anchored at zero. The fixed \(g\) is the actual \(F_1^*e\) on this new \(S\). The entire polygon face has first form \(dx^2+2pq\,dx\,dz+dz^2\). Both signed coordinate curvatures \(K_x=\lambda p'/W,\ K_z=q'/(\lambda W)\), \(\lambda=\sqrt{(a^2-q^2)/(1-a^2p^2)}\), change on its open saddle near \(x=.33,z=.285\). On every real tangent plane of the solid the difference between two phase metrics \(a_2\le a_1\) is the exact expression
\[
 -\sum_{i=x,z}y\,[K_i(a_2)-K_i(a_1)]
    [2-y(K_i(a_2)+K_i(a_1))/W^2]\, (di)^2 .                           \tag{3}
\]
Indeed \(g_{\rm plane}\) is the preceding \(2\times2\) form, and the metric block is \(I-2y\,II+y^2II I^{-1}II\) with \(II=\operatorname{diag}(K_x,K_z)\). The product \(K_xK_z=p'q'/W^2\) is phase-independent and hence so is the quadratic mixed term. The normal \(dy\) direction has unit length and zero mixed terms. Because \(p'\le0,\ q'\ge0\) and \(\lambda\) increases with \(a\), both curvature differences are nonnegative. The \(x\) bracket is at least two, and the \(z\) bracket is positive for all sufficiently small fixed \(\varepsilon\), using \(y\le.246,\ a\ge.4\). Thus every material path throughout the initial closed sphere contracts weakly. The whole left end \(x\le .005\) and whole right end \(x\ge .96\) are rigid boxes of this particular comparison. For example on the left a contributing core mark has \(x_c\le .115\), giving \(z\le .02+3.5(.115-.10)+.002+.062+.10<.278\); on the right use \(x_c\ge .85\) and the right oblique bound. Each box has constant \(p,q\), with \(p=q=0\) on the left. The same lower-face open rectangle \(.225<x<.235,\ -.17<z<.26\) is fixed pointwise and spans more than .42. Future exact continuations need only retain actual prescribed subsets; these two cap poses are not imposed on the shoulder Cauchy calculation below.

For the full physical reach first set \(\varepsilon=0\) as a comparison for compact stability, never as the fixed input. The map is \(G_a=(\gamma_a(x)+y n_a(x),z)\) with unit spine angle \(\theta_a=\arcsin(ap)\), \(n_a=(-\sin\theta_a,\cos\theta_a)\), and curvature \(\kappa_a=ap'/\sqrt{1-a^2p^2}\le0\). Its magnitude is at most \(.80/(.14\cdot.99\cdot.60)<9.63\). For \(y\ge-.077\) the two-dimensional spinal map is regular and injective, since the curve \(\gamma_a-.077n_a\) remains a concave graph with positive horizontal tangent. Its outward normal rays have unique foot on the convex hypograph, by the supporting-plane squared-distance inequality. The preserved \(z\) coordinate gives injectivity on the full enlarged three-dimensional range. For \(|d|\le .075\), all signed physical surface offsets equal \(G_a(m+d\nu(m))\), with \(\nu\) the reference normal of \(S\). In the full product band \(.182<x<.697\) we have \(\nu_x=0\), giving the equality by the true differential on its \(y,z\) plane. At every other point \(x\) and \(x+d\nu_x\) lie on the same affine side of the active interval \([.26,.40]\), so the entire map there is rigid and the same identity follows. The reference offsets were proved jointly injective and regular above; \(y+d\nu_y\ge-.075\) everywhere. This proves one injective regular normal tube including both whole end caps, slanted directions and both signs. On compact material/offset domains normal-tube regularity and injectivity persist under a sufficiently small uniform \(C^2\) perturbation of the closed surface (finite local charts at the diagonal, strictly separated compact pairs off the diagonal). Applying this uniformly in the compact \(a\)-interval to (2) gives true all-phase reach greater than .071 for small positive \(\varepsilon\); in particular .07 is available for the joint normal-ball estimate below.

At \(\varepsilon=0\) the initial horizontal range is at most
\[
 .412+.612(.60)+.246(.80),
\]
from the constant terminal horizontal slope and \(0\le n_x\le.80\). Its vertical range is at most \(.246+.80(1.012-.33)\) and its transverse range at most .808. The norm of these three ranges is below 1.495, hence \(D_0<1.50\) at sufficiently small fixed positive \(\varepsilon\). For a whole-image held witness take the original mark \((x,y,z)=(.885,0,0)\) with height \(-.80(.885-.33)=-.444\). In the terminal image all marks with \(x\le .40\) have height at least \(-.40\cdot.80\cdot .07=-.0224\), since \(Q\ge0,\ N_y>0\). For \(x\ge.40\) at \(\varepsilon=0\) the entire terminal solid lies on the upper side of the actual supporting line of its terminal straight spine, whose upward unit normal is \(n_f=(.32,\sqrt{1-.32^2})\). The normal separation of the original witness below that line is
\[
 n_f\cdot\int_0^{.885}(T_{.40}(x)-T_1(x))\,dx
 \ \ge\ .485\,[.80\sqrt{1-.32^2}-.32(.60)]
       +\sqrt{1-.32^2}\,(.60)(.80)(.07)>.306 .
\]
The first term is the true final-straight-arm contribution; on the ramp the horizontal tangent gain is nonnegative and the vertical gain integrates to the second term by the mean of the easing. The terminal physical curve is on that supporting line after .40 and its whole nonnegative transverse \(y\) range is on its upper side. The two bounds cover every terminal material label. Uniform perturbation gives actual held distance greater than .303 for small \(\varepsilon>0\). The terminal enclosed volume is strictly smaller in the limit comparison because its Jacobian \(1-y\kappa_a\) shrinks strictly on an open solid subset of the ramp. This strict difference persists by \(C^1\) continuity of enclosed volume, yielding positive Euclidean quotient distance by compactness modulo bounded translations. Thus the new exact boundary and short whole field use one fixed diameter and one full set of strict margins.

## The actual ellipsoidal lip through a specified material depth

At the lower low-\(z\) part of the constant section, take \(h=(-.18-z_c)/.002\), \(s=.002h\), and \(f(s)=.005(1-\sqrt{1-h^6})\) for the true bottom core just as in R964. Use the true physical transverse arclength \(v\) of the rounded original material section from the lower face. The core tangent angle above the outward horizontal is \(\alpha=\arctan f'\); \(f'=7.5 h^5/\sqrt{1-h^6}\) and \(k_c=f''/(1+f'^2)^{3/2}\). In the \(y,z\) plane the radius of curvature of the added ellipse at outward normal at angle \(\alpha\) from the lower vertical is exactly
\[
 \rho_{\mathcal E}(\alpha)
   ={.018^2 .062^2\over (.018^2\cos^2\alpha+.062^2\sin^2\alpha)^{3/2}}.
\]
For example differentiate its support function \(h_{\mathcal E}(\alpha)=\sqrt{.018^2\cos^2\alpha+.062^2\sin^2\alpha}\); the plane support radius is \(h_{\mathcal E}+h_{\mathcal E}''\), which gives the formula. The Minkowski sums add the derivatives of the support points, with the very same material exterior normal. Therefore
\[
 v(h)=\int_0^{.002h}\sqrt{1+f'(s)^2}\,ds+
                \int_0^{\alpha(h)}(.10+\rho_{\mathcal E}(\tau))\,d\tau ,
 \quad y'=\sin\alpha,\quad
 y''={k_c\cos\alpha\over1+(.10+\rho_{\mathcal E}(\alpha))k_c}.          \tag{4}
\]
Both transverse offsets have thus been paid on the whole interval, including at nonzero angles.

Take \(h_* =.27\). On \(0\le h\le h_*\) one has \(f'<.0108\), \(f'(.27)>.0107\), and \(.212<\rho_{\mathcal E}(\alpha)<.214\) (use \(\sin^2\alpha<.0108^2\) in the exact formula). Thus
\[
 .0038<v_*=v(.27)<.00394,\quad
 0\le y'\le.0108,\quad 0\le y<.000043,\quad
 0\le y''<3.21,\quad \int_0^{v_*}y''\,dv=y'(v_*)<.0108 .             \tag{5}
\]
For example the lower length bound follows from \(.00054+.312\arctan(.0107)>.0038\); for the upper use \(.00054\sqrt{1+.0108^2}+.314(.0108)<.00394\). The transverse curvature itself is below \(1/.312<3.21\) on the interval. At zero \(y''\) is still a one-sided positive analytic factor times \(v^4\). This solves the actual change of the material metric, not just a change of the displayed terminal shape.

## The full-phase Gauss-Codazzi solution and the shape operator

Here \(q=Q=0\) on a true open spatial neighborhood, not just on a single material ray. Write \(x_0=.33\). On the complex disk of radius .046 about \(x_0\), the real material interval belongs to the central linear part of the new angular clock. Its extension has constant \(m=p'=-.80/(.14\cdot.995)\), \(5.73<|m|<5.75,\ p(x_0)=-.40\). Set
\[
 c={m\over\sqrt{1-p^2}},\quad c_a={am\over\sqrt{1-a^2p^2}},\quad
 H=1-cy,\quad M=c/c_a,\quad D_1=H/c_a .
\]
The new fixed actual metric in the whole low-\(z\) incoming patch is \(H(x,v)^2 dx^2+dv^2\). With \(A=II_{xx}/H,\ B=II_{xv}/H,\ k=II_{vv}\), use its exact system
\[
 A_v=B_x-cy'k,\quad B_v=k_x/H+2cy'B/H,\quad
                   k=(H B^2+c y'')/A,\quad A(x,0)=c_a,\quad B(x,0)=0 .
                                                                         \tag{6}
\]
These are respectively Codazzi, Codazzi, and Gauss in the real unit-\(v\) metric. The orientation has the lower-face normal \(n_a\) at the mouth. The Cauchy data come from the true prescribed \(C_a(x,z)\) along the entire real interval of the mouth.

Use the Taylor product norm \(\|\cdot\|_r\) about \(x_0\) of R964. On \(r\le.046\), \(\|p\|<.67\) and the binomial norm majorants give
\[
 \|c\|,\|c_a\|<7.76,\quad \|c_x\|<55,\quad
 \|1/c_a\|<.551,\quad \|M\|<4.25,\quad \|M_x\|<54.2.
\]
For instance \(\|M\|\le (2-\sqrt{1-.67^2})/(.4\sqrt{1-.67^2})<4.25\); its logarithmic derivative is \(pm(1-a^2)/[(1-p^2)(1-a^2p^2)]\), which gives \(4.25(.67)(5.75)/(1-.67^2)^2<54.2\). The derivative \((1/c_a)_x=-ap/\sqrt{1-a^2p^2}\) has norm below .904. Use (5) to get \(\|H\|,\|1/H\|<1.00034,\ \|H_x\|\le55y,\ \|D_1\|<.552,\ \|(D_1)_x\|<.91\). All of these are simultaneous over the whole phase interval, not bounds optimized separately at selected phases.

Normalize \(U=(A/c_a-1)/.10,\ V=B/.85\), and temporarily assume \(\mathcal N=\|U\|+\|V\|\le1\). Then
\[
 k={M y''+D_1(.85V)^2\over1+.10 U},\qquad
 \|k\|\le4.73 y''+.444,\quad
 \|k_U\|\le .527y''+.050,\quad \|k_V\|<.888 .
\]
At fixed \(U,V\) the explicit \(x\) derivative of \(k\) is bounded by \((54.2 y''+.91(.85)^2)/.9\). In the normalized equations the angular derivative costs are at most \(.85\|1/c_a\|/.10+\|k_V\|\|1/H\|/.85<5.74\) on \(\|V_x\|\) and \(\|k_U\|\|1/H\|/.85<2.06\) on \(\|U_x\|\). The other source terms in their sum are bounded above by
\[
    42.5 y'(4.73 y''+.444)+71.0 y''+.87+15.6 y'.
\]
Indeed the first normalized equation has source \(-10 M y'k\); the explicit angular derivative enters the second with divisor \(.85H\), and its remaining term is \(2cy'V/H\). Choose \(r(v)=.046-6v>.022\). Using \(\|f_x\|_r=\partial_r\|f\|_r\) the norm derivative along this radius is bounded by the displayed source. Its integral is below .80, from (5) and \(\int y'y''=(y'(v_*))^2/2\). Thus the bootstrap closes through the given actual \(v_*\). For existence take real Taylor projections of (6) in the normalized unknowns and solve their finite coefficient ODEs. Projection does not increase the norms. Each truncation has the same decreasing-radius bound before a first putative exit, hence exists throughout. On smaller disks Cauchy estimates give uniform spatial derivatives and (6) gives uniform transverse derivatives. Uniform compact convergence of a subsequence, the geometric tail bound on an intermediate disk, and passage to the integrated equations give a solution on every smaller disk than \(r(v)\) at that level. More explicitly, for a fixed level apply the estimate up to a slightly later level with radius still exceeding the desired compact disk, or use just the endpoint level at \(v_*\). The locally analytic Cauchy uniqueness on one-sided analytic pieces, or uniqueness on smaller decreasing disks for the difference, makes these local solutions and their phase-dependent versions consistent. The coefficients in the lip are analytic and nondegenerate in the solved form since \(A\ne0\). Compactness and uniqueness also give continuous dependence on \(a\) in the required smaller-disk spatial norms, by applying the uniform normal-family argument to any converging sequence of phases and then (6) for its \(v\)-derivatives.

Integrating the Gauss-Weingarten equations in \(v\) from the true lower-face frame and position, compatibility of (6) and the true metric jets restores the \(x\) frame and position identities. Hence its actual physical three Gram entries are those of the original \(g\), and its entire mouth matches the true moving lower face through the two-jet. At \(a=1\) it is the actual initial surface by this Cauchy normal form and uniqueness. This is one family of positions, not an independent assignment of three Gram arrays.

On real labels the shape operator in the orthonormal material frame \((H^{-1}\partial_x,\partial_v)\) has matrix \(\left(\begin{smallmatrix}A/H&B\\B&k\end{smallmatrix}\right)\). As \(H\ge1\), (5) and the actual normalized bounds give \(|A/H|<8.54,\ |B|<.85,\ |k|<15.63\). The maximal row sum is below 16.5, so in particular every absolute principal curvature is below 17. The bound applies over the entire verified \(x,v\) domain and every phase. If needed for a competing exact \(C^2\) immersion, the finite fourth-order noncharacteristic hyperbolic mouth and the contracting-cone comparison of R944/R948 and R964 apply here as well. For example the true characteristic speeds \(|-B\pm\sqrt{-c y''/H}|/|A|\) are below 3, since \(|A|\ge .9(.4)(5.73)>2.06\). Beginning from \(|x-.33|\le .021\) gives a common contracted section of half-width exceeding .009 at \(v_*\). This uniqueness statement is not needed for the existence or physical curvature of the constructed patch.

## Both signed ball tests between the new patch and the entire moving face

Let the new registered patch be \(|x-.33|\le .003,\ 0\le v\le v_*\), with the actual physical fields just reconstructed, and take its union with the entire lower polygon face (2). The following two-point bound uses the original normals of this one joined field on both sets:
\[
                  2\,|\langle n_P,Q-P\rangle|<20\,|Q-P|^2
                     \qquad(P\ne Q).                                  \tag{7}
\]
It applies in either order of the marks and supplies both radius-.05 tangent-ball inequalities on the registered subsets. It does not test any later, as yet unconstructed, remainder of the closed surface.

For two face points R960's normal-coordinate calculation applied to the new complete raw comparison above already gives the stronger radius .07. Compare a patch mark with its raw position and normal at the same label. At the mouth they coincide, including \(F_v\) and normal. The exact \(F_{vv}=kn\) since \(\partial_v\) is a unit geodesic; the raw \(v\) curve is the unit-speed transverse profile in its actual normal-z plane at fixed \(x\) with curvature below 3.21 by (4). Thus the position error is at most \((15.63+3.21)v_*^2/2<.00015\). The exact normal derivative in \(v\) has norm \(\sqrt{k^2+B^2}\) and the raw normal at fixed \(x\) rotates by at most the transverse curvature, so the normal difference is below \((\sqrt{15.63^2+.85^2}+3.21)v_*<.075\). Use a common choice of normal orientation at the seam. All raw normals obey the full radius-.07 bound, including comparisons with other material labels.

For a patch-face pair of physical distance \(d>.035\), the corresponding raw distance is at most \(d+.00015\). Taking the larger allowance for either orientation, the two-sided normal expression divided by \(d^2\) is bounded by
\[
 { (1+.00015/.035)^2\over .07}
 + {2(.075)(1+.00015/.035)\over .035}
 + {2(.00015)\over .035^2}<19.1 .
\]
Here the expression being bounded is \(2|\langle n_P,Q-P\rangle|/d^2\). The last term pays the physical position difference, not just a difference of normal directions.

For a closer patch-face pair, the face mark necessarily has \(q=Q=0\) in its neighborhood: its world \(Z\) lies within .035 of the low-\(z\) lip, whereas \(h_a(z)=z\) up to .278 and increases thereafter. Write that face mark as \((x',v')\) with \(v'=-(z'+.18)\le0\), interpreting the actual face as the extension \(F=(\gamma_a(x'),-.18-v')\). Within the patch \(F(x,v)\) differs in position from \(F(x,0)-v e_Z\) by at most \(15.63 v^2/2<.00013\) since \(F_v(x,0)=-e_Z\). The unit spine tangents through the whole face stay in an angle interval of length at most \(\arcsin(.80)\); projecting onto its bisecting direction bounds every plane spine chord below by \(\cos(\arcsin(.80)/2)|x'-x|>.893 |x'-x|\). We obtain \(|x'-x|<.0394,\ |v'-v|<.0352\), whence \(|x'-.33|<.0424\). The straight material segment from the face mark to the patch mark lies inside the actual lower face wherever \(v\le0\) (the relevant transverse \(z\)'s are near \(-.18\) and the displayed polygon inequalities hold), and inside the calculated Cauchy field wherever \(v>0\). Indeed at its crossing of \(v=0\) the real half-width is less than .046. At its positive end the half-width is at most .003. The interval bound \(|x-.33|<.046-6v\) has straight sides and contains the entire positive segment. Two patch marks can use their own straight material segment inside the same computed region. Its material Euclidean coordinate length is less than .008 in that case, and less than .054 in the near mixed case. The immersed branches agree through their actual two-jets at the seam.

Parametrize such a material segment by unit speed for the coordinate Euclidean norm, with total coordinate length \(h_1\). Its *physical* speed is at least 1 and at most 1.00034. The physical acceleration has length at most 17.4. Indeed its normal component is bounded by \(17(1.00034)^2\); the tangential part is at most \(|H_x|+2|H_v|+H|H_v|<.26\) using \(H=1-cy\) and (5). On the flat face side the Christoffel symbols vanish in these labels and the spine curvature is below 7.76 in this range. Squaring the integral of the tangent and subtracting the integral of squared differences of its values gives
\[
 d^2=h_1\int|\dot F|^2-\tfrac12\iint|\dot F(s)-\dot F(t)|^2\,ds\,dt
 \ \ge\ h_1^2\left(1-{17.4^2 h_1^2\over12}\right).
\]
At either end \(2|\langle n_P,Q-P\rangle|\le17.4 h_1^2\) by the physical acceleration bound and the tangency of the initial velocity. With \(h_1<.054\) this gives the ratio below 19, proving (7) and also separating distinct marks within this case. A patch mark with \(v>0\) has \(Z<-.18\), since its exact initial \(v\)-direction is \(-e_Z\) and its velocity changes by at most \(15.63v_*\); hence it cannot coincide with any mark of the lower face. This completes the near and far comparisons without attributing the raw global reach to the new field.

For completeness one may fit a smaller positive-width subset of this actual field into a global closed comparison retaining the raw strict global geometry. The raw and exact fields on a slightly larger \(x\)-interval agree in Cartesian jets through order two all along \(v=0\); at \(a=1\) they coincide on the full patch by (6). A smooth \(x\) cutoff inside the calculated interval and a smooth \(v\) cutoff equal to one near zero and vanishing by \(v=\delta\) let one add the position difference to the raw field. Uniform on the compact phases and on the support, its second derivatives are \(o(1)\), its first derivatives \(o(\delta)\), and its position \(o(\delta^2)\) as \(\delta\downarrow0\), using the identical actual two-jets at the seam and integration in \(v\). The product therefore tends to zero in spatial \(C^2\). This gives some \(\delta>0\) preserving the strict whole-surface thickness, held and volume margins (or slightly smaller strict margins if necessary) and retaining the face and an exact closed-family shoulder subset. We do not identify that cutoff width with the explicitly reached \(v_*\). Formula (7) separately accounts for all pairs within the *full* stated face-plus-depth union. On the rest of the true shoulder the full metric still requires a solution, the second end data and the closed image still require joint matching, and the full-surface normal test must be made on whatever final field realizes them. No numerical run or fixed-tolerance all-Gram certificate is asserted.
