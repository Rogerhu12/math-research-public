# The constant seam mode closes for finite nearby shapes

Let the upper annulus carry the fixed rotational metric \(dt^2+p(t)^2du^2\), with true inward meridional arclength and material angle of period \(2\pi\). It meets the genuine unit spherical disk along \(r=d>0\). The circle at the waist has \(p=1,\ p'=0\), and the reference curvature there in the meridional direction is zero. Use the sign and shape components \(l,m,n\) of [the first through third-order result](R938-quadratic-closure-and-the-cubic-resonance-at-a-regular-waist-mode.md). Write \(e=X_u/p,\ T=X_t\). Suppose the reference annulus and disk are the two pieces of the same original surface of revolution. The coefficient \(p\) is positive at their common circle.

**Finite trace lemma.** Suppose two periodic rotation connections on that material circle arise from a genuine closed upper annulus and a genuine regular disk. Use the same material coordinates, signs, and orientation on both sides. Assume the two \(m\) traces coincide and their \(l\) traces differ by a constant \(c\). In a fixed uniform neighborhood of the reference circular traces, \(c=0\).

To prove this, choose a single spatial starting frame at angle zero, using a proper rigid alignment for the second frame. The angular frame equations in this convention are
\[
 e_u=-p'T+plN,\qquad T_u=p'e+pmN,\qquad N_u=-pl e-pmT.
\]
For one of the traces \((l,m)\), let \(H(l+h,m)\) denote the rotation after integrating once around the circle, measured relative to the starting frame. The intermediate functions with constant increment \(h\) only specify ordinary differential equations on this circle. The derivative of angular holonomy at the circular reference in the direction \(h\) is rotation by the infinitesimal spatial vector
\[
 \pm\int_0^{2\pi}pT_0(u)\,du=\pm 2\pi p\sin(d)\,e_z.
\]
Indeed, differentiating the linear frame ODE and multiplying by the inverse reference frame transports the generator in the \(e,N\) plane to rotation about the spatial meridian tangent. On this reference latitude the horizontal radial part of \(T_0\) integrates to zero and its vertical part equals \(\sin(d)\). Its unperturbed monodromy is the identity. In the fixed frame gauge take the vertical component of the axial vector of \((H-H^T)/2\) with the sign chosen to make this derivative positive. The observable is zero at the identity. The integral form of the frame equation and its differentiated equation give continuity of this derivative in the sup norms of \(l,m,h\). Shrink the neighborhood so the derivative stays above \(\pi p\sin(d)>0\) on the line segment between the two traces. The endpoints both have identity monodromy. Strict monotonicity now gives \(c=0\).

An exact Gauss–Codazzi annulus can be used here before imposing its disk match. A closed arclength planar waist provides the periodic angular frame and position at \(t=0\). On the universal cover the flat Euclidean frame connection integrates. Holonomy of each latitude is conjugate to that of the waist and is the identity, so both the spatial frame and position descend. The regular disk has the same property by simple connectedness. If the circle has equal \(l,m\), the Gauss equation gives equal \(n\) near the reference, where \(l>0\). A single rigid position and frame alignment at one seam point identifies the traces around the circle by the displayed ODE and \(X_u=pe\). The common metric and full second form give the same spatial second derivatives in the common chart through the seam. Thus the joined cap is \(C^2\). Reflection and the common planar waist cylinder give a closed \(C^2\) surface if both waist jets agree. The actual smooth planar curvature \(1+\sum_{k\ge2,\ {\rm even}}a_k\cos(ku)>0\) supplies these jets when it has mean one and \(m=n=0\) at the waist: its unit tangent is antiperiodic after \(\pi\), so its position closes.

**A finite scalar boundary condition.** Impose reflection symmetry in \(u\), and prescribe the twofold waist curvature coefficient \(a\). Match every nonconstant Fourier coefficient of \(l\) and every sine coefficient of \(m\) at the polar seam, temporarily leaving the sine coefficient of frequency two free. For any actual annulus and disk solving this reduced problem in the stated neighborhood, the omitted scalar vanishes if and only if the two complete shapes match and give the joined surface above. The mean is automatic exactly when the other traces agree. The annular problem uses the finite equations
\[
 (p l)_t=m_u+p'n,\qquad (p^2m)_t=p n_u,\qquad
 n=(K+m^2)/l .
\]
A regular disk can be represented in \(\zeta=\rho e^{iu},\ \lambda=2/(1+\rho^2)\) by
\[
 \partial_{\bar\zeta}q=\lambda^2\partial_\zeta H,\quad
 H=\sqrt{1+|q|^2/\lambda^4},\quad
 (l,m,n)=(H-\Re w,\Im w,H+\Re w),\qquad w=q e^{2iu}/\lambda^2.
\]
This fixes the actual pole as a regular Cartesian point. It gives a direct two-ended boundary formulation without continuation of the elliptic cap as a one-sided initial-value problem.

In particular, take \(L=p(l-l_0)/a,\ M=p^2m/a,\ D=(n-n_0)/a\). The formula
\[
 D=\frac{a(M/p^2)^2-n_0 L/p}{l_0+aL/p}
\]
extends regularly to \(a=0\). Then \(L_t=(M/p^2)_u+p'D,\ M_t=pD_u\). For the disk put \(Q=q/a\). Its normalized mean correction is
\[
 (H-1)/a=\frac{a |Q|^2}{\lambda^4(H+1)} .
\]
For a normalized polar Fourier field \(Q=\sum_m Q_m(\rho)e^{imu}\), the scalar equations are
\[
 Q'_m-\frac{m}{\rho}Q_m
 =\lambda^2\left(G'_{m+2}+\frac{m+2}{\rho}G_{m+2}\right),
 \qquad G=(H-1)/a .
\]
Here \(G_k\) is the complex Fourier coefficient; no doubling is made for a nonzero index. At \(a=0\), regular homogeneous disk freedom occurs exactly for \(m\ge0\), represented by \(Q_m\propto\rho^m\). Smooth finite approximants \(\rho^{|m|}P_m(\rho^2)e^{imu}\) are regular in the actual Cartesian disk chart. In the numerical boundary map \(M\) is the sine amplitude of \(p^2m/a\), so the omitted scalar is its difference and has this same normalization.

If a continuous branch of exact matches stays close to the original embedding in \(C^2\), the original reach margin persists locally. For any \(r<\operatorname{reach}(F_0)\) the signed normal map on the compact tube \(M\times[-r,r]\) is an injective immersion with a uniform positive lower singular-value bound. The signed normal maps vary in \(C^1\) with the embeddings in \(C^2\). Their injectivity persists: any hypothetical colliding preimages on a convergent sequence either have distinct limiting preimages, contradicting original injectivity, or converge to the same point. In the latter case a fixed coordinate half-ball and a fixed nonsingular linear approximation give a local lower Lipschitz bound for all the nearby maps. The same applies to the lower endpoint, upper endpoint, and ordinary interior charts. Every closest point within distance \(r\) supplies a signed normal segment, so nearby surfaces have reach at least \(r\). This argument uses an actual matched branch. The finite trace lemma neither solves the reduced nonlinear boundary problem nor controls reach of a distant state. An omitted-flux value, a truncated Fourier match or a sampled tube test is not such a branch.
