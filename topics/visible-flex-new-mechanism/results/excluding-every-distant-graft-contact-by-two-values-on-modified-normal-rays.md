# A whole reach test for a true graft using the unmodified analytic level function

Let \(M=\{G=0\}\) be a compact connected embedded regular \(C^2\) surface, with a consistent unit normal \(\nu=\nabla G/|\nabla G|\) (a defining function on a neighborhood suffices). Suppose \(M\) agrees on its unmodified region, including tangent planes, with a regular analytic level surface \(M_o=\{S=0\}\). Let all remaining points be labelled modified; including extra points in this set is allowed. Assume \(\operatorname{reach}(M_o)\ge\rho>0\). Suppose the ambient function \(S\) is \(C^{1,1}\) on \(\mathbb R^3\) with \(\operatorname{Lip}(\nabla S)\le2\) and
\[
                  |S(y)|\le E \quad\hbox{for every } y\in M .
\]
For the specific entropy graft these hold with \(S=S_\tau\) and \(E\) given by the addressed full-strip bound, since at every altered zero \(S_\tau=\chi S_\tau(P)\) and at every unaltered zero \(S_\tau=0\).

Fix \(0<a<2\rho\). Require:

1. All absolute principal curvatures of \(M\) are at most \(1/\rho\). It is enough to check the modified part when the unmodified local jets agree with those of \(M_o\).
2. At every modified \(x\), \(g(x)=\nabla S(x)\cdot\nu(x)\ge g_*\), with a consistent sign, and
   \[
            a(g_*-a)>2E,\qquad 2\rho(g_*-2\rho)>2E .
   \]
3. For every modified \(x\) and each sign, \(x\pm t\nu(x)\notin M\) for \(0<t\le a\). One sufficient test is a \(C^{1,1}\) defining function \(G\) on a neighborhood containing each entire such segment, with \(|\nabla G(x)|\ge m>0\) and gradient Taylor remainder at most \(L t^2/2\) along the segment, where \(a<2m/L\). Local bounds on separate overlapping neighborhoods suffice if they control the entire segment. Merely controlling the Hessian on the two-dimensional surface does not supply this ambient test.

Then \(\operatorname{reach}(M)\ge\rho\).

Indeed on either directed normal ray the old ambient function gives
\[
         \pm S(x\pm t\nu(x)) \ge -E+t\,g(x)-t^2.
\]
The quadratic \(t(g_*-t)\) is concave, hence its minimum on \([a,2\rho]\) occurs at an endpoint. Condition 2 makes the displayed lower bound strictly greater than \(E\) throughout that interval. Every point there lies outside the entire new zero surface, irrespective of which patch a potential second point would have occupied. For \(t\le a\), Taylor applied to \(G\) at its zero gives \(\pm G(x\pm t\nu)\ge t|\nabla G(x)|-Lt^2/2>0\) under the stated short-segment test.

To finish, Federer's characterization identifies the reach with the infimum, over distinct \(x,y\in M\), of
\[
             R(x,y)=\frac{|y-x|^2}{2|\nu(x)\cdot(y-x)|},
\]
using \(+\infty\) for zero denominator. The surface is compact \(C^2\), hence has a positive tubular neighborhood. More explicitly, if \(x_j,y_j\to p\) with \(x_j\ne y_j\), graphing in tangent coordinates and Taylor expanding gives
\[
 \limsup \frac{2|\nu(x_j)\cdot(y_j-x_j)|}{|y_j-x_j|^2}
      \le \max_{|v|=1}|{\rm II}_p(v,v)|.
\]
This uniform moving-base expansion follows in a single \(C^2\) graph chart from continuity of its second derivatives, after expressing the differences in the tangent and normal components at \(x_j\). Thus if the infimum were \(R<\rho\) it would be attained at a distinct pair \(x,y\); a nongeneric diagonal sequence cannot attain it. The denominator is then nonzero. Locally choose the sign of \(n=\pm\nu\) at \(x\) so \(n\cdot d>0,\ d=y-x\). At the minimizing pair \(Q=|d|^2-2R\,n\cdot d\) is stationary in both variables. Differentiating in \(x\) gives \(\langle(I-RS_x)v,d\rangle=0\) for each tangent \(v\), with \(S_x=-D n\). Since \(R\|S_x\|<1\), \(I-RS_x\) is invertible and \(d\) is normal at \(x\). The equation \(Q=0\) yields \(d=2Rn\). Differentiating in \(y\) gives \(\langle d-Rn,w\rangle=0\) for every tangent \(w\) at \(y\), so the chord is also normal there. If both points are unmodified the old tangent-chord inequality contradicts \(R<\rho\). Otherwise use the modified endpoint as the source of the ray (in either orientation) and the other as its point at distance \(2R\). Conditions 2 and 3 already excluded that point. See Federer, *Curvature measures*, §4.18, [DOI](https://doi.org/10.1090/S0002-9947-1959-0110078-1).

## Explicit ambient short-segment estimate in the genuine Frenet graft

The following gives one way to verify the required three-dimensional neighborhood bound without estimating the steep outer vertical cutoff where no zero lies. Use the notation of the entropy graft theorem. Write \(w\) for the entire transverse shoulder width, \(w_i\) for the protected inner width, and \(z_i\) for the depth on which the vertical cutoff is one. Assume on \(|u|\le w\)
\[
 |S_\tau(P)|\le E,\quad |\nabla S_\tau(P)-2r n|\le g_0,
\quad |Z|\le q,\quad |\nabla G|\ge m \text{ at each modified zero}.
\]
Here \(Z\) is its height in \(X(s,u,z)=\gamma+uB+zN\), and \(|\nabla G|\ge m\) follows, for instance, from the positive vertical derivative at that zero. Let \(|\kappa|\le K,\ |\kappa'|\le K_1\). Suppose the entire normal disk bundle of the genuine core of radius \(b_\gamma>\sqrt{w^2+q^2}+a\) is embedded and nonsingular. Such a bound follows from the near tangent estimate and the nonlocal true-centerline distance test of the local graph theorem applied to full normal disks. Every point of distance less than \(b_\gamma\) from the core belongs to this bundle by compactness and first variation at a nearest curve point. In particular the whole segment of length \(a\) from any modified point lies in its coordinates. For a separate direct verification of the radius used in the calculation, let \(A\) be the small-arclength cutoff and \(D_f\) the lower chord bound on all pairs with arclength separation at least \(A\). For \(0<h\le A\),
\[
 |\gamma(s+h)-\gamma(s)|^2=\int_0^h\!\int_0^h T(s+t)\cdot T(s+v)\,dt\,dv
 \ \ge h^2-K^2h^4/12.
\]
Use \(T(s+t)\cdot T(s+v)\ge1-K^2(t-v)^2/2\). Projecting the single integral onto the normal plane at \(s\) gives a norm bound \(Kh^2/2\). The curve's tangent-chord quotient is therefore at least \((1-K^2 A^2/12)/K\) for near pairs and \(D_f/2\) for far pairs. Thus the code's conservative open core-tube radius \(\min\{(1-K^2 A^2/6)/K,D_f/2,1/K\}\) is valid whenever positive.

Put \(b=\sqrt{w^2+q^2}+a\), \(J_0=(1-\sqrt{1+K^2}\,b)^{-1}\), requiring a positive denominator. The derivative of \(X\) has columns
\[
 (1-\kappa z)T-uN+zB,\quad B,\quad N .
\]
Its difference from the orthogonal matrix with columns \(T,B,N\) has norm \(\sqrt{(\kappa z)^2+u^2+z^2}\le\sqrt{1+K^2}\,b\) throughout the required disk bundle of radius \(b\). Hence \(\|DX^{-1}\|\le J_0\). If
\[
                            q+J_0 a < z_i ,
\]
every point of the entire segment remains within the vertically constant part of the cutoff. At positions with \(|u|>w\) the full correction vanishes. Elsewhere along the segment it is exactly the pulled-back scalar \(\Psi(s,u,z)=\chi(u)h(s,u)\), \(h=S_\tau(P)\). All following bounds apply to the whole segment, including any passage across a lateral edge where \(\chi\) and its derivatives vanish.

Write \(d=\sqrt{1+w^2}\), \(C_1=\sup|\chi'|,\ C_2=\sup|\chi''|\), and define
\[
 P_2=\frac{A+\sqrt{A^2+4}}2,\ A=Kd+w,\qquad
 X_2=\frac{B_0+\sqrt{B_0^2+4(K^2+2)}}2,\ 
 B_0=K+b\sqrt{1+K^2}+b(K_1+K^2+1).
\]
These are operator bounds for the vector-valued parameter Hessians \(D^2P\) and \(D^2X\), respectively. For \(P\) the only nonzero blocks are \(ss,su\) with norms \(\le Kd+w,1\). For \(X\) the \(ss\) block has norm \(\le B_0\) because \(B''=\kappa T-B\) and \(N''=-\kappa'T-(\kappa^2+1)N\); the two mixed blocks \(su,sz\) have norms \(\le1,\sqrt{1+K^2}\). Applying the scalar \(2\times2\) nonnegative block norm bound gives the displayed constants.

One has \(\|Dh\|\le g_0d\) by normal orthogonality, and \(\|D^2h\|\le2d^2+(2r+g_0)P_2\). The local coordinate correction therefore has
\[
 p_1=g_0d+C_1E,\qquad
 p_2=2d^2+(2r+g_0)P_2+2C_1 g_0d+C_2 E
\]
as first and second parameter derivative bounds. Differentiating the Cartesian composition with \(X^{-1}\) gives the ambient bound
\[
                 L=2+J_0^2(p_2+J_0 p_1 X_2)
\]
for the Hessian of the full defining function \(G=S_\tau-\Psi\) throughout each indicated normal segment. Thus the earlier short-ray condition follows if \(a<2m/L\). The unaltered analytic portions of these segments have the smaller Hessian bound 2. For the usual quintic profile \(\chi=1-10t^3+15t^4-6t^5\) on a shoulder of width \(d_w=w-w_i\), the constants \(C_1=15/(8d_w),\ C_2=6/d_w^2\) suffice. If using a different profile one must supply its own derivative bounds.

One fully directed fallback bound on \(g_*\) uses only the same constants and does not require a sample of the new normal. At a modified source put \(A_0=\nabla S_\tau(x)\), \(B_0=\nabla\Psi(x)\), so \(\nu=(A_0-B_0)/|A_0-B_0|\). The global Hessian bound on \(S_\tau\) and the height bound give \(|A_0|\ge v=2r-g_0-2q\). At this source \(|u|\le w,\ |z|\le q\), so the derivative computation above sharpens to \(\sigma_{\min}(DX)\ge j=1-\sqrt{(1+K^2)q^2+w^2}\). If \(j>0\), the coordinate gradient bound gives \(|B_0|\le B=p_1/j\). Provided \(v>B\), the scalar product of \(A_0\) with \(A_0-B_0\) is positive and its component perpendicular to \(\nu\) has norm at most \(B\), since that perpendicular component equals the one of \(B_0\). Therefore
\[
       g(x)=A_0\cdot\nu \ge \sqrt{v^2-B^2}.
\]
The script rounds this square root down. If the inequality is too weak, a sharper directed bound on the actual new normals over both shoulders is still needed. Principal curvature control is a separate hypothesis. These tests concern the entire grafted torus; the existing reach bound of the unmodified entropy skin by itself does not certify them.
