# Oriented intrinsic stress potentials on sixteen physical mirror sectors

**Status: proved for the actual fixed balanced metric and its mirror germs.** At sixteen interior material points of the R1808 input, including both true mirror lines and both hemispheres, the intrinsic functions $K,\Omega$ defined below give regular spatial coordinates although $K,|\nabla K|^2$ have dependent differentials on the mirror. Oriented scalar potentials now produce arbitrary pointwise symmetric Codazzi corrections supported near each chosen point. On smaller positive-width neighborhoods one can correct the full Gauss equation for all times, keep exact Codazzi on the entire sphere, and retain both true endpoint tensors. This is a local Gauss completion for the one fixed intrinsic metric. The remaining global Gauss equation and a compatible developed global motion are open.

## The intrinsic variational formula

Fix an orientation and write $\{a,b\}dA=da\wedge db$, $J=|\nabla K|^2$, $\Omega=\{K,J\}$. A potential is a smooth function $F(K,J,\Omega)$. All tensor operations and the cofactor below use the fixed two-dimensional metric. For the functional $\int F\,dA$ define
$$
 A=F_K+\{J,F_\Omega\},\quad B=F_J+\{F_\Omega,K\},\quad P=F-\Omega F_\Omega,\quad
 u=-A+2\operatorname{div}(B\nabla K).
$$
Then
$$
 T=\operatorname{cof}\operatorname{Hess}u+(Ku+P)g-2B\,dK\otimes dK
$$
is divergence free. Its cofactor
$$
 Z=\operatorname{Hess}u+(Ku+P-2BJ)g+2B\,dK\otimes dK
$$
is Codazzi.

Indeed, for $\delta g=h$,
$$
 \delta J=-\langle h,dK\otimes dK\rangle+2\langle dK,d\delta K\rangle,\qquad
 \delta\Omega=\{\delta K,J\}+\{K,\delta J\}-\tfrac12\Omega\,\mathrm{tr}\,h.
$$
Cyclic integration by parts of the bracket converts the first variation to the terms $A\delta K+B\delta J+(P/2)\mathrm{tr}\,h$. Integrating the gradient term by parts gives $-u\,\delta K$. Substitution of $2\delta K=\nabla^i\nabla^jh_{ij}-\Delta\mathrm{tr}\,h-K\mathrm{tr}\,h$ and two further integrations by parts yield $\tfrac12\int\langle T,h\rangle\,dA$. Testing compactly supported infinitesimal diffeomorphisms proves $\operatorname{div}T=0$. In dimension two this is the Codazzi identity for $\operatorname{cof}T$. The argument works locally with compact test fields. If one true invariant coordinate sheet is isolated by a relatively compact chart and the potential vanishes near that sheet's boundary, the resulting tensor can be extended by zero. Other sheets of the same invariant values need not be altered. For $F=\Omega H(K,J)$, one has $A=B=P=0$, providing a direct sign check.

## The actual mirror coordinates

Use the exact R1808 material metric at the finite shear $b=.004$, allowing the complete balanced root interval $1.76\,10^{-6}\le d\le6.68\,10^{-6}$. At
$$
 x=\pm i/8192,\qquad i\in\{3584,3620,3744,3776\},\qquad q\in\{0,\pi\}
$$
the $xz$ reflection fixes the material meridian, preserves $K,J$ and reverses orientation. It therefore negates $\Omega$ and gives $K_q=J_q=\Omega=0$ there. Consequently the coordinate determinant is $K_x\Omega_q$. A 210-bit computation using true position jets and the interval form of the generating meridian equation checked all sixteen station points and the sixteen adjoining signed $x$-intervals of width $2^{-24}$ on the mirror. The determinant on every such interval is greater than $44.8$. All the values of $K$ are strictly negative. The first coarse check at meridian width $1/4096$ did not separate the determinant; its complete original input and return are retained. The successful proof used the reflection equality before enclosing products. By continuity $K,\Omega$ are coordinates on actual open material neighborhoods in both angular directions.

## The freely prescribed fifth jet

Take potentials depending only on the two local coordinates $K,\Omega$. Their third-order contribution to $u$ has principal polynomial
$$
 p_3(\xi)=2\{\Omega,K\}\,\xi_\Omega^2
          \big(J\xi_K+\langle dK,d\Omega\rangle\,\xi_\Omega\big).
$$
In fact $B=F_{\Omega\Omega}\{\Omega,K\}$, so the third derivatives arise only by differentiating $B$ in $2\langle dB,dK\rangle$. The other terms have order at most two in the potential. The highest derivatives in $Z$ come solely from $\operatorname{Hess}u$. When all potential derivatives through order four vanish at the point, its fifth jet maps onto the full space of symmetric material two-tensors. Dualizing this finite-dimensional map amounts, after changing basis by the invertible coordinate Jacobian, to multiplying an arbitrary homogeneous quadratic by $p_3$. This is injective since $p_3$ is nonzero. Realize the prescribed jet with a degree-five polynomial times a bump which is identically one near the point. This proves the stated compactly supported pointwise control.

## Preserving the full Gauss equation on actual open sets

Start with the analytic affine endpoint interpolation $B^0_t=(1-t)B_++tB_-$. It is Codazzi on the whole material sphere and equals the two actual second forms at the endpoints. Each mirror center has $K<0$. Both endpoint forms and the metric are diagonal in the longitudinal and angular directions there, by reflection. The same is true in the invariant coordinate axes at the center since $K_q=\Omega_x=0$. In particular each of the two forms has one positive diagonal and one negative diagonal.

At a given center choose a time-dependent Euclidean unit covector $\nu_t$ in the first open quadrant of the $(K,\Omega)$ chart. Its transverse level tangent is denoted by $w_t$. At time zero choose the angle sufficiently near a chart axis so that $B_+(w_0,w_0)>0$; at time one select an angle with $B_-(w_1,w_1)>0$. This is possible for either ordering of the two diagonal signs. Interpolate the angles inside the quadrant. Reflection implies $\langle dK,d\Omega\rangle=0$ on the mirror, so $p_3(\nu_t)\ne0$ throughout. In the rotating coordinate basis $(w_t,\nu_t^\sharp)$, where sharp here means the coordinate Euclidean identification, prescribe a symmetric tensor $D_t$. Its $ww$ and mixed coefficients interpolate the two actual endpoint coefficients evaluated in their endpoint bases, keeping the $ww$ coefficient strictly positive. Prescribe the last coefficient by
$$
 D_{\nu\nu}=(K\det g+D_{w\nu}^2)/D_{ww}.
$$
This gives an analytic tensor path at the point with the actual two end values and the required determinant. A fixed linear right inverse of the pointwise fifth-jet map produces a polynomial fifth jet for $F_t$ with $B^0_t+Z(F_t)=D_t$, all lower jets zero, and all these jets zero at both end times.

Use $\nu_t$ as the normal coordinate of an analytic Cauchy problem for $\det(B^0_t+Z(F))-K\det g=0$. The pure fifth normal derivative enters $Z$ in the direction $p_3(\nu_t)\nu_t\otimes\nu_t$. The coefficient of this scalar in the determinant is $p_3(\nu_t)D_{ww}$ at the chosen jet, uniformly nonzero. The determinant is affine in this derivative, since the corresponding matrix has rank one. The implicit form is therefore a noncharacteristic order-five analytic equation. Prescribe Cauchy functions and their first four transverse derivatives by restricting the chosen degree-five polynomial jet to the initial line and taking its first four normal derivatives there. They include all mixed degree-five derivatives. The solved pure fifth derivative agrees at the center by the prescribed determinant. Cauchy–Kowalevski with parameter and compactness in time give a common smaller neighborhood. At times zero and one, the zero potential is the unique solution of these zero-data problems, because each actual endpoint tensor already obeys Gauss. The invariant metric coefficients are analytic on these open meridians of the actual sphere.

Use a fixed compactly supported cutoff in the invariant chart to extend each potential, retaining it without alteration on a smaller common neighborhood. Its differential formula gives a globally Codazzi tensor after extension by zero. The sixteen charts can be chosen pairwise disjoint. Adding the corrections therefore preserves both true ends and gives the exact Gauss equation on all sixteen smaller neighborhoods simultaneously. The same local procedure leaves any pre-existing Codazzi correction with disjoint support unchanged. On a simply connected disk inside one corrected neighborhood the fundamental theorem of surfaces develops the data into a genuine common-metric immersion. No global Euclidean position or unrestricted transition across the rest of the surface follows from these local disks.
