# How much of the curved side a closure must transfer

Consider the mixed-curvature translation disk with
\[
 B_\lambda(w)=(0,b_\lambda(w),f(w)/\lambda),\qquad
 b'_\lambda(w)=\sqrt{1-q(w)^2/\lambda^2},\qquad f'=q.
\]
The source calculation uses \(.02\le\lambda\le1\) and \(q(w)=(.004/.3)\tanh(.3w)\) on \(|w|\le .85\). Its implementation is [the disk six-jet evaluator](../scripts/r940_evaluate_a_whole_flat_outer_annulus_and_four_planar_open_seats_on_a_finitely_bending_mixed_curvature_translation_disk.py).

Suppose a compact material region \(V\) in a proposed exact completion has a scalar \(w\) and keeps the spatial height \(e_\lambda\cdot F_\lambda=b_\lambda(w)+c_\lambda\) for some spatial unit vector \(e_\lambda\). The vector and additive offset can vary with the parameter. Assume all the immersions are embedded and have the same metric on \(V\), and that \(V\) contains the disk sites at every \(w\in[-.85,.85]\). The interface through which this representation ceases must intersect each regular active level at least twice. In particular the total spatial length of the boundary of \(V\) at every parameter is greater than **3.34** in the working units.

Indeed, a connected regular level component meeting the hard sites is a circle or an arc ending on the boundary. On a circle, the signed-turning proof for a [preserved horizontal material level](R939-a-continuous-isometric-motion-of-a-closed-embedded-surface-must-change-its-material-horizontal-levels.md) applies using only a collar of that circle. One can make \(e_\lambda\) vertical by a rigid rotation at each parameter. If the circle is closed and simple, \(b'_\lambda(w)^2\) cannot vary continuously over an interval. For \(q(w)\ne0\) it does vary. Thus an active regular level has two boundary endpoints. By the one-dimensional area formula, the boundary integral of the absolute height derivative is at least \(2\int_{-.85}^{.85}b'_\lambda(w)\,dw\). The single zero \(w=0\) does not affect the integral. The elementary inequality \(\tanh s<s\) for \(s>0\) gives \(|q|<.0034\) on this interval. Thus \(2\int b'_\lambda\,dw\ge3.4\sqrt{1-.17^2}>3.34\). This argument also applies to a connected collection of tiles with the same prescribed height. Shared internal seams cancel. A constant-height planar exit contributes zero to this bound. A switch of representation across a nonconstant-height curved interface is allowed.

## An explicit finite side chart

There is an exact construction on a strip that need not invert \(f\) at its critical points. On a region in a Euclidean plane with coordinate \(r\), choose \(C^2\) data \(\phi(r)\) with \(\det D^2\phi=0\). Put \(t=\lambda^{-2}\). The metric \(h_t=|dr|^2+(t-1)d\phi^2\) is the metric of the developable graph of \(\sqrt{t-1}\,\phi\), so it has a planar development \(U_t\) on a simply connected regular region. For piecewise smooth strips it suffices to develop each smooth part with the matching planar frame. On any regular component of the level set \(\phi(r)=f(w)\), take
\[
     F_t=(U_t(r),b_\lambda(w)).
\]
Its full metric is \(|dr|^2+(1-q(w)^2)dw^2\), since \(d\phi=q\,dw\) on the tangent plane. The level-set regularity condition is \(|\nabla\phi|+|q|>0\). In particular \(\phi=z\) gives the complete original \(B_\lambda\) edge, including its point \(q(0)=0\), together with its straight orthogonal collar.

The second form has a useful expression at the same critical points. Choose the normal determined by increasing \(\phi-f\), and use the convention \(II=-N\cdot D^2F\). For \(L=|\nabla\phi|^2\),
\[
 II[(dr,dw)] =
 \frac{D^2\phi[dr,dr]/(1+(t-1)L)
       -q'(w)dw^2/(1-tq(w)^2)}
 {\sqrt{L/(1+(t-1)L)+q(w)^2/(1-tq(w)^2)}}.
\]
This follows by taking the ambient Hessian of the regular level function in the product metric \(h_t+(1-tq^2)dw^2\). It requires no third derivative of \(f\).

For a cylindrical strip in \(r\) with \(\phi=pv+H(s)\) in orthonormal coordinates \((v,s)\), put \(a=\sqrt{1+(t-1)p^2}\). One planar development has coordinates
\[
  \left(a v+\frac{(t-1)pH(s)}a,\quad
        \int^s\frac{\sqrt{1+(t-1)(p^2+H'(\xi)^2)}}a\,d\xi\right).
\]
Adjacent strips may be composed across affine overlaps by rigid motions of their developed planes. For example \(\phi=z+H(x)\) turns its gradient from \(e_z\) to \(e_z+c e_x\). A disjoint strip orthogonal to the latter gradient can bring it to zero at the far end. Where \(\phi\) is constant and \(q(w_i)\ne0\), each root \(f(w_i)=\phi\) gives an open planar sheet. For the original even primitive \(f\), the two sheets at a positive level must be counted separately. The formulas specify an actual full-edge transfer with lateral seams. They do not supply the adjacent pieces, a global thickness bound, or a closed surface.

There are two further restrictions on this construction.

1. In an open portion on which \(q\ne0\) and the range of \(q^2\) contains an interval, a planar seat varying over that whole range is impossible for the whole parameter family. Planarity forces the Hessian of \(b_\lambda\circ f^{-1}\circ\phi\) in \(h_t\) to vanish. At \(\nabla\phi\ne0\), this makes \(D^2\phi\) proportional to \(d\phi^2\). Its gradient direction is locally constant, so \(\phi\) depends on a single planar coordinate \(s\). The squared ratio of projected to axial speed along the transverse generating curve becomes
\[
        \frac{a(w)+t q(w)^2}{1-t q(w)^2},
        \qquad a=(ds/dw)^2-q^2 .
\]
If this ratio is a constant \(C_t\) in \(w\) for all \(t\), then \(a=C_t-t(1+C_t)q^2\). Comparing two distinct \(t\)'s on a nonconstant range of \(q^2\) forces the common \(C_t=-1\), contradicting the squared ratio.
2. At a nonflat regular developable point where the straight ruling direction \(d\) satisfies \(\nabla\phi\cdot d\ne0\), the local representation returns to the familiar planar-direction transport. Parametrize the projected ruling as \(r=C(s)+\phi\,\xi(s)\) by extrapolating to \(\phi=0\) on its supporting line and normalizing with \(d\phi(\xi)=1\). The gradient is constant along the line and its variation across the rulings is orthogonal to \(d\). Differentiating \(\phi(C)=0\) and \(\nabla\phi\cdot\xi=1\) gives \(C'\) and \(\xi'\) parallel in the plane. The same verification applies to the developed plane, where the gradient of \(\phi\) is constant along each developed ruling. At a regular cross-section the world chart again has the form \(C_t(s)+f(w)\xi_t(s)+b_\lambda(w)e_\lambda\). If \(d\phi(d)=0\) throughout an open patch with rank-one Hessian, the gradient direction is fixed and the patch is cylindrical in the projected coordinates.

Thus reaching planar exits for selected height values is compatible with the exact metric. A successful cap must still transfer the other active level arcs, or change the single-axis assumption on a genuine interface crossing them.
