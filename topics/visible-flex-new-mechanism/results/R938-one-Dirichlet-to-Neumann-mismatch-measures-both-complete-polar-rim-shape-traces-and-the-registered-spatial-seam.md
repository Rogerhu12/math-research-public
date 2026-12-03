# One scalar boundary mismatch measures the two shape traces and the spatial seam of a free positive polar cap

Consider the marked cap \(0\le r\le R_b<\pi/2\) with intrinsic metric \(S^2(dr^2+\sin^2r\,du^2)\), \(S>0\). Put \(s_b=\sin R_b,\ c_b=\cos R_b,\ P=S s_b,\ a=\tan R_b\). The world shape convention is \(dN=\mathcal S\,dX\); convex caps use the normal for which the shape operator is positive. The transverse material unit vector \(f\) points *towards* the pole. At the rim an incoming isometric annulus on the same first-form two-jet supplies \(\ell=\langle\mathcal Se,e\rangle,\ m=\langle\mathcal Se,f\rangle\), where \(e\) is the increasing angular unit direction. An exact cap must have \(n=(S^{-2}+m^2)/\ell\). In particular \(\ell>0\) is required in the positive choice of normal. These data can vary with the pose even when the entire polar metric stays fixed.

## Reconstruction on the material unit sphere

The vector \(\zeta=(\sin r\cos u,\sin r\sin u,\cos r)\) in the following formulas belongs to an **auxiliary** copy of the unit sphere. It is neither the unknown world position \(X\) nor its Gauss map \(N\). Let \(g_1\) be its unit round metric. Identifying tangent vectors by the obvious constant rescaling between \(S^2g_1\) and \(g_1\), set \(B=S\mathcal S\). The desired Gauss–Codazzi equations for the cap are that \(B\) be symmetric and positive, \(\det B=1\), and \(B\) be Codazzi for \(g_1\).

For smooth such \(B\), the auxiliary \(\mathbb R^3\)-valued one-form \(V\mapsto d\zeta(BV)\) is closed: its tangential exterior derivative is the Codazzi difference and its normal exterior derivative is the antisymmetrization of \(g_1(BV,W)\). On the disk set \(dZ=d\zeta\circ B\). With \(\psi=Z\cdot\zeta\), differentiation gives \(Z=\psi\zeta+\operatorname{grad}_{g_1}\psi\) (the gradient is viewed in the auxiliary tangent plane) and \(B=(\nabla^2\psi)^\sharp+\psi\,\mathrm{Id}\). Put
\[
 x=(\zeta_x,\zeta_y)/\zeta_z,\quad w=\sqrt{1+|x|^2},\qquad U(x)=w\psi(\zeta).
\]
The homogeneous extension of \(\psi\) to three-space gives \(Z=(\nabla U,U-x\cdot\nabla U)\), with \(x\) now in the Euclidean disk \(|x|\le a\). Its Hessian in the plane has entries \(U_{ij}=w g_1(B\partial_i\zeta,\partial_j\zeta)\), identifying coordinate vectors with \(d\zeta\)-images. Since \(\det[(g_1)_{ij}]=w^{-6}\), the equation is
\[
 D^2 U>0,\qquad \det D^2U=w^{-4}.                                         \tag{1}
\]
Conversely (1) reconstructs a positive symmetric \(B\) with unit determinant. The Codazzi identity follows from the scalar Hessian and the curvature tensor of the unit sphere; it also follows by differentiating \(dZ\). Translating \(Z\) adds an affine function to \(U\) and changes neither \(B\) nor \(\mathcal S\). Recover the *world* immersion, up to a single rigid placement, by integrating the Gauss–Weingarten system of \(S^2g_1,\mathcal S\) on the simply connected disk.

The reconstruction also applies if \(U\in C^{2,\alpha}(\bar D)\), \(0<\alpha<1\), solves (1) and is uniformly convex. Differentiation gives Codazzi distributionally. For instance, interior elliptic regularity for the uniformly elliptic concave equation \(\log\det D^2U=-4\log w\) makes \(U\) smooth on compact interior disks (difference quotients and interior Schauder estimates suffice). Integrate Gauss–Weingarten there. In a regular Cartesian material frame, its bounded continuous connection extends to the boundary. The frame and position are uniformly Lipschitz along paths of bounded intrinsic length, with the Euclidean parameter disk convex. They extend continuously to the closed disk. Passing to limits on line segments in the frame and position integral equations gives a \(C^1\) frame and a \(C^2\) immersion up to the rim, with the displayed shape. The angular polar chart is used only away from its coordinate pole. Conversely, a \(C^2\) isometric cap has continuous shape, weak Codazzi and a closed continuous auxiliary one-form. The distributional Poincaré lemma gives a \(C^1\) primitive \(Z\); the identities above then give \(U\in C^2\) and (1) pointwise. This necessity uses no Hölder assumption on the given cap. The local existence statement below explicitly assumes Hölder data.

## A single physical boundary test

In the auxiliary copy write \(e_r=(\cos u,\sin u)\), \(e_\theta=(-\sin u,\cos u,0)\), \(f=(-c_b e_r,s_b)\) at the rim. Take any constant of integration and define
\[
 Z_b'(u)=P(\ell(u)e_\theta+m(u)f),\qquad
 b(u)=\frac{Z_b(u)\cdot\zeta(R_b,u)}{c_b}.                                \tag{2}
\]
The three components of the integral of \(Z_b'\) must vanish for a periodic cap. These periods vanish for the two ordinary material reflections when \(\ell\) is even, \(m\) is odd, and both are half-periodic. The two horizontal components have opposite half-turn values; the vertical component is proportional to \(m\). Preserve all three periods when the symmetry is released. For periodic data the Dirichlet boundary value in (1) is \(U(ae_r)=b(u)\). Since \(Z_b'\cdot\zeta=0\), the tangential derivative is \(b'(u)=a e_\theta\cdot Z_b\). Consequently for a positive Dirichlet solution its boundary gradient already has the correct tangential component. Define the single remaining function
\[
 d(u)=\partial_{e_r}U(ae_r)-e_r\cdot(Z_{b,x},Z_{b,y}).                     \tag{3}
\]
It is independent of the arbitrary translation in (2).

There are **exact** residual formulas, valid before solving \(d=0\). Equality of Dirichlet values and tangential gradients gives
\[
 Z-Z_b=(d e_r,-a d)=-d f/c_b\quad\text{on the rim}.
\]
Here \(f'=-c_b e_\theta\). Differentiating in the actual original angle and comparing with (2) gives
\[
       \ell_{\rm disk}-\ell=d/P,\qquad
       m_{\rm disk}-m=-d'/(P c_b).                                         \tag{4}
\]
Thus the single function (3) vanishes identically if and only if the entire positive cap matches both shape traces; the meridian component then matches by the determinant. In fact matching the full function \(\ell\) to this Dirichlet cap already enforces \(m\). For approximate measurements (4) requires \(C^1\) control of \(d\) to bound both errors. If \(\ell,\ell_{\rm disk}\ge b_0>0\), \(|m|,|m_{\rm disk}|\le M\), then
\[
 |n_{\rm disk}-n|\le (2M/b_0)|m_{\rm disk}-m|
                 +(S^{-2}+M^2)|\ell_{\rm disk}-\ell|/b_0^2 .              \tag{5}
\]
If the annulus itself has determinant error, its own Gauss discrepancy divided by its \(\ell\) must be added. A nonintegrable proposed first or second form is not yet a source of a world pose.

For an actual annular immersion align its rim position and orthonormal frame with the actual disk at one label by one Euclidean isometry. In an orthonormal moving frame, the angular connection depends on the same metric coefficient \(p'\) on both sides, and its other two entries depend on \(P\ell,Pm\), with their skew partners. It follows from uniqueness for this ordinary differential equation that exact (4) with \(d=0\) matches every world frame and position on the **entire original labelled rim**. The common metric two-jet, the determinant and the full second form give all spatial two-jets. This yields a local \(C^2\) closed seam, with no separate meridian-dependent registration. For quantitative comparison define \(E=(d^2+(d'/c_b)^2)^{1/2}\). The operator norm of the difference of the two skew angular connection matrices is \(E\). Orthogonal variation of constants bounds the frame difference by \(\int_0^u E(v)\,dv\) and the position difference by \(P\int_0^u (u-v)E(v)\,dv\). Each integral follows a chosen oriented arc from the alignment label; a reversed arc can be used as well. These bounds apply to real isometries with common first form. For trial Cartesian maps one must also measure their own Gram and connection errors.

## Noncongruent neighborhood of complete positive receivers

Start with any of the [explicit spindle caps](R938-three-genuinely-different-spatial-polar-caps-on-one-round-metric-and-their-complete-receiving-traces.md) at \(S=.35,\cos R_b=.8,\ .84\le h\le .94\). They supply uniformly convex solutions \(U_h\) of (1) on the closed gnomonic disk. For \(C^{2,\alpha}\) boundary functions sufficiently close to \(U_h|_\partial\) modulo affine terms, (1) has a unique nearby uniformly convex \(C^{2,\alpha}\) solution. To see this, extend the boundary increment by a bounded extension to the disk, then use a zero-Dirichlet unknown. The derivative \(\operatorname{cof}(D^2U_h):D^2\) is a uniformly elliptic Dirichlet isomorphism \(C^{2,\alpha}_0\to C^{0,\alpha}\) by Schauder theory; here the subscript means zero boundary trace. The implicit function theorem applies. Any two uniformly convex classical solutions with the same Dirichlet boundary data agree by the maximum principle on their difference, using the average cofactor along the segment. An input pair \(\ell,m\in C^{0,\alpha}\) near the spindle pair gives such \(C^{2,\alpha}\) boundary values: use \(b'=a e_\theta\cdot Z_b\) and \(Z_b\in C^{1,\alpha}\). Compactness of the spindle parameter interval gives a common neighborhood scale after covering it by finitely many charts. An explicit numerical radius is not asserted.

In a small enough neighborhood the true shape remains strictly positive with operator norm \(<3.8\). Intrinsic distances on the material disk are at most \(2S R_b<.451\); \(3.8(.451)<\pi\). The short-geodesic argument in the spindle result gives a positive chord for distinct points and both signed endpoint normal balls of radius \(1/3.8\). Hence these entire new physical disks are embedded and admit a signed surface-normal tube wider than \(.25\), including the rim fibers. This estimate concerns each disk separately.

One can realize arbitrarily many independent cap variables: add any small even linear combination of \(\cos(2ju)\), \(1\le j\le J\), to the gnomonic Dirichlet trace and solve (1). Evenness about both mirror axes preserves those symmetries by uniqueness if the initial auxiliary potential was given the same gauge; averaging its four reflected representatives provides that gauge. If two perturbed shapes agree in the original marking, their auxiliary potentials differ by an affine function. Its boundary trace has only harmonics \(0,1\), proving injectivity on the stated \(J\) directions. Equality of just the two full rim shape functions likewise determines \(Z_b\), then \(b\) up to affine terms, and then the complete disk. For sufficiently small perturbations at a fixed \(h<1\), a material isometry between two unmarked images would preserve the unique intrinsic center. There the two principal eigenvalues are separated, and the two material mirror axes are their ordered eigendirections. Smallness preserves the ordering. The only possible derivative at the center is therefore a pair of sign changes in those axes; a round disk isometry with this derivative is exactly that pair of reflections. Both perturbed shapes are already invariant under those reflections. Thus the \(J\) directions still distinguish unmarked physical disks. Arbitrarily close phases of a separately varied \(h\) are not claimed jointly distinguishable from all these additional perturbations.

This construction provides a free polar boundary operator for the annulus. At a given phase the periods and (3) must still be solved for the incoming traces. Across a family, the same annular metric and the full material marking must be maintained. A closed seam and a thick polar disk do not supply global normal separation or a diameter estimate for the completed sphere.