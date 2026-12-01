# An invertible projective change on a spatial slab and the ordered contact moments on its full extension

The returned helical shell has an observed terminal Gram maximum and an ordered-ball maximum on different material faces. A fractional-linear change can change the two directed contact ratios by different factors while it preserves the tangent character of the extra second derivative on an entire slab. This construction changes the physical image. Its material labels, target first form and time parameter stay fixed.

## A global spatial map

Fix a center \(o\), a nonzero covector \(a\), and a scale \(L>0\). Set \(r=x-o\), \(z=a\cdot r/L\). Define the odd function \(H\) by \(H(z)=z\) for \(0\le z\le1\), \(H(z)=3/2\) for \(z\ge2\), and on the joining interval set
\[
 H(1+u)=1+u-\tfrac52u^4+3u^5-u^6,\qquad 0\le u\le1.
\]
Its derivative is \(1-(10u^3-15u^4+6u^5)\) there. Thus the first two derivatives fit at both ends, \(H'\ge0\), and \(|H|\le3/2\). On the positive joining interval the derivative of \(H-zH'\) is \(z(30u^2(1-u)^2)\ge0\). This quantity starts at zero, ends at \(3/2\) and is odd. Let \(w(t)\in[0,1]\) be any \(C^2\) time weight and take \(|\lambda|\le1/2\). The family
\[
 s(x)=1+w(t)\lambda H(z),\qquad
 \Phi_t(x)=o+(I+w(t)B)\frac{r}{s(x)}
\]
permits a symmetric spatial matrix \(B\) with largest absolute row sum strictly less than one. Both \(s\) and \(s-zs'\) are at least \(1/4\). Before the last matrix, the axial coordinate is \(z/s(z)\). It has derivative \((s-zs')/s^2>0\) and goes to the corresponding infinity at each end. Each transverse fiber then scales by the positive factor \(1/s\). The scalar inverse and this fiber inverse give a global \(C^2\) diffeomorphism. The last linear map is positive definite and invertible throughout the time interval. Derivative bounds for reach transfer, when used, must be taken on the actual bounded set containing the surface and its comparison chords.

## Curvature and the two ordered balls in the projective region

For fixed time write \(J_x=D\Phi_t(x)\). On \(|z|\le1\) the denominator \(s\) is affine. Differentiating \(s(\Phi-o)=(I+wB)r\) gives
\[
 D^2\Phi_x(v,v')=-\{ (ds\,v)J_xv'+(ds\,v')J_xv\}/s(x).
\]
For tangent vectors its image lies in the new tangent plane. With the consistent normal \(n'_p=J_p^{-T}n_p/L_p\), \(L_p=|J_p^{-T}n_p|\), the full second fundamental form becomes \(II'_p=II_p/L_p\), and the first form is computed from \(J_p^TJ_p\). For both endpoints \(p,q\) in this slab, \(d=q-p\) gives
\[
 d'=\Phi(q)-\Phi(p)=\frac{s(p)}{s(q)}J_p d,\qquad
 \frac{2\tau|n'_p\cdot d'|}{|d'|^2}
 =\frac{2\tau|n_p\cdot d|\,s(q)}
 {s(p)L_p\,d^T J_p^T J_p d}.
\]
The opposite order uses \(J_q,L_q,n_q\) and \(s(p)/s(q)\). A single source in the slab suffices for its first and second forms. The displayed chord formula needs both endpoints there. The same physical \(\Phi_t\) and its full Hessian apply throughout the intervening and exterior regions.

## Divided differences for both short-chord moments

Use a signed material coordinate of length \(h>0\) between two labels and a differentiable old position \(Y\). Put \(U=(Y_1-Y_0)/h\), \(F=(U-Y'_0)/h\), \(G=(Y'_1-U)/h\), \(r_j=Y_j-o\), and \(b=a\cdot U/L\). Write \(f=1/s\), \(z_j=a\cdot r_j/L\), \(d=f[z_0,z_1]\), \(d_-=f[z_0,z_0,z_1]\), \(d_+=f[z_0,z_1,z_1]\), with confluent values at equality. Suppress the constant final matrix. Its action on all three rows can be applied at the end. For \(\psi(x)=o+r f(z)\),
\[
 U'=f(z_1)U+r_0 d b,\quad
 F'=D\psi_0 F+d bU+r_0 d_- b^2,\quad
 G'=D\psi_1 G+d bU+r_1 d_+ b^2 .
\]
For instance \(f(z_1)-f(z_0)=hb d\) and \(d-f'(z_0)=hb d_-\); these two identities give the first two expressions. Subtract the alternative identity \(U'=f(z_0)U+r_1db\) from \(D\psi_1Y'_1\) for the third.

No subtraction of almost coincident surface positions is necessary for the new moments. With \(\ell=w\lambda\),
\[
 d=-f_0 f_1\ell H[z_0,z_1],\qquad
 d_- = f_0 f_1\{-\ell H[z_0,z_0,z_1]
     +f_0\ell^2 H'(z_0)H[z_0,z_1]\}.
\]
The last formula with \(f_1,H'(z_1)\) and the rear divided difference gives \(d_+\). The first divided difference of \(H\) is the integral of \(H'\) along the scalar interval. For the confluent second differences integrate \((1-u)H''\) and \(uH''\) over the unit parameter \(u\). Split at all joins \(z=\pm1,\pm2\). On each resulting interval the three integrands have degree at most five, so the three-node Gauss rule there is mathematically exact. The formulas also apply when \(b=0\). The two previously accumulated floating-point quadratures of the old physical arc remain approximations to the old moments. The real identities give their propagation rule and do not certify their quadrature or evaluation error.

At an unchanged phase, the identity field recovers the old shell. At a changed phase the solver can vary the six entries of \(B\) and \(\lambda\) simultaneously. At the zero step their position columns are the symmetric linear fields and \(-w rH(z)\), evaluated with both material derivatives on the same physical surface. All ordered partners, both extrema of the relative Gram spectrum and both signed principal curvatures still require evaluation for each physical candidate. An old whole-image separation obtained from a thick-versus-thin terminal pair can cease to hold during a reach repair. It can be recomputed from the new physical endpoint without imposing it as a step bound.
