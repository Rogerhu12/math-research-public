# An intrinsic, support-preserving Codazzi correction on the actual balanced physical sphere

**Status: proved for the fixed R1808 metric within the shape-equation scope.** On every compact subannulus of the analytic material cylinder between the R1820 waist and polar disks there is a finite-order linear differential operator taking a one-form $f$ to a symmetric stress of divergence $f$, with support contained in $\operatorname{supp}f$. It follows that one can retain the actual moving second forms of the two caps and waist on fixed open material neighborhoods, continue them as a smooth-in-time Codazzi family on this entire fixed sphere, and confine the Gauss error to the intervening annuli. On any finite collection of additional, disjoint material disks about negative-curvature points, the Gauss equation may also be imposed on smaller disks, with independent choices of local shape paths and with both full endpoint forms unchanged. At positive curvature the same assertion applies if the two endpoint shapes have the same sign. The result supplies free two-dimensional stress directions for a direct finite Gauss search. Their shape data require a common spatial development before one may use the resulting placements.

## Actual intrinsic curvature coordinates

Write $K$ for Gaussian curvature, $J=|dK|_g^2$, and $W=K_xJ_q-K_qJ_x$ in the signed R1736 material cylinder. Use the same actual R1808 model, fixed $b=.004$ and true finite root $d_*$, throughout. The nonvanishing assertion below is for this physical metric after its boost. The R1744 unboosted witness alone does not supply it.

At the material waist $x=0$, three rational angular directions independently give
$
\begin{array}{c|c|c}
(\cos q,\sin q)&W&\partial_x W\\ \hline
(4/5,3/5)&.002192\ \pm2.75\,10^{-7}&2315.3\ \pm .0368\\
(12/13,5/13)&.007944\ \pm4.31\,10^{-7}&2524.0\ \pm .0569\\
(20/29,21/29)&.0002000\ \pm5.55\,10^{-8}&-437.5\ \pm .0733
\end{array}
$
Each enclosure covers the full physical $d_*$ interval in 16 closed subintervals using 256-bit Arb. In particular the first value alone is strictly positive.

Here is the calculation. Put $T=\tanh x$, $P=B\phi(T)$ with the physical R1736 perturbation included, $G_0''=(P^2-P'/2)G_0$, $G_0(0)=1$, $G_0'(0)=0$. The original radius, amplitude and height obey
$$
r=1/G_0,\qquad h'=-2Ph,\qquad z'=Lr^2,\qquad b_{\rm mer}=h(G_0'/G_0+P/2)/L .
$$
Use exact rational Taylor coefficients at $x=0$ for $T,P,G_0,r,h$ and both conventions of $L$ inside a common Arb interval. At each prescribed rational pair $(\cos q,\sin q)$ all original trigonometric jets are rational. Form the two original positions, then take the true boosted initial position $(cP_1+dM_1+bM_3,P_2,P_3)$ in the R1808 position notation, $c=\sqrt{1+d^2+b^2}$. With $N=F_x\times F_q$, the true scalar curvature is given by
$$
 K=\frac{(N\cdot F_{xx})(N\cdot F_{qq})-(N\cdot F_{xq})^2}{(N\cdot N)^2}.
$$
The same first derivatives give $J$ by the inverse metric. Taylor algebra through total degree five suffices also for $\partial_xW$. The property $W\ne0$ somewhere on the cylinder follows if a value or its first meridian derivative is strictly separated from zero. The exact source and full directed returns accompany this result.

All functions are analytic on the connected open material cylinder. Thus $\{W\ne0\}$ is dense there, and every nonempty open subset of a connecting annulus contains a point where $(K,J)$ are coordinates. In particular no nonzero local Killing field exists on a connected open subset: any such field preserves $K,J$, hence vanishes on its dense regular subset. This use of analyticity stops before the two material poles.

## The local stress operator

Write $\mathcal L V=\mathcal L_Vg$. On each regular patch let
$$
 \mathcal A h=(dK,dJ)^{-1}\big(DK_g[h],\,DJ_g[h]\big).
$$
Naturality under the local flow of $V$ gives $\mathcal A\,\mathcal L V=V$. The operator has order at most three. Explicitly,
$$
 DK[h]=\tfrac12(\operatorname{div}\operatorname{div}h-\Delta\operatorname{tr}h-K\operatorname{tr}h),
 \qquad DJ[h]=-h(\nabla K,\nabla K)+2\langle dK,d(DK[h])\rangle .
$$
Use the actual metric and its area form in all formal adjoints. Since $\mathcal L^*=-2\operatorname{div}$, one has $\operatorname{div}(-2\mathcal A^*f)=f$. The corresponding stress projection $P(T)=T+2\mathcal A^*\operatorname{div}T$ equals $T$ wherever it already has zero divergence in a neighborhood. All corrected stresses are exactly divergence free. Every operator here is local, so supports do not enlarge.

To include mirror points and curvature-critical points, one can construct a higher finite-order local $\mathcal A$ without dividing by $W$. The following elementary finite-type argument records the regularity and scope. Use the curvature convention $[\nabla_i,\nabla_j]V_k=R_{ijk}{}^\ell V_\ell$. For $h=\mathcal L V$ put $A_{ij}=\nabla_iV_j-h_{ij}/2$, a skew tensor. On the rank-three bundle $E=T^*M\oplus\Lambda^2T^*M$ define
$$
 D_i(V_j,A_{jk})=(\nabla_iV_j-A_{ij},\ \nabla_i A_{jk}+R_{jki}{}^\ell V_\ell).
$$
Commuting the two derivatives of $V$ and using the first Bianchi identity gives
$$
 D_i(V,A)=\big(h_{ij}/2,\ (\nabla_jh_{ik}-\nabla_kh_{ij})/2\big).
$$
Thus $D$-parallel sections correspond exactly to local Killing fields. Let $\mathcal R$ be its curvature. Commuting this inhomogeneous equation expresses $\mathcal R(V,A)$ in terms of at most two derivatives of $h$. Differentiating and using the same equation expresses each $(D^j\mathcal R)(V,A)$ in terms of at most $j+2$ derivatives of $h$; the tensor indices use the ordinary Levi–Civita connection.

At any fixed point the common kernel of these curvature rows over all $j$ is zero. Otherwise radially parallel transport a nonzero common-kernel vector from that point along short geodesics. In radially parallel frames for both bundles all Taylor coefficients of the curvature applied to that vector along each such ray vanish. The coefficients are analytic, so curvature annihilates the transported vector on a normal neighborhood. The radially parallel gauge has connection components $A_i(x)=\int_0^1 t x^j\mathcal R_{ji}(tx)\,dt$ in normal coordinates, as follows by differentiating $tA_i(tx)$ under the radial gauge condition. These components annihilate the same constant vector, so it defines a nonzero parallel section. Its first component gives a nonzero local Killing field, contrary to the intrinsic coordinate result.

Since the fiber has dimension three, finitely many curvature rows already have trivial common kernel. The same finite rows retain full column rank on a neighborhood. A smooth algebraic left inverse now recovers $(V,A)$, hence $V$, from the indicated finite jet of $h$. This constructs $\mathcal A\,\mathcal L=\mathrm{Id}$ there. A finite covering and a smooth partition of unity patch these left inverses on a neighborhood of each compact subannulus. Formal adjunction gives the stated support-preserving right inverse and projection on that subannulus. At regular coordinate points the order-three construction suffices. The argument gives no small common order or numerical inverse norm on the exceptional sets. General treatments of the finite-type Killing equation and the transport connection are given by [Khavkine](https://arxiv.org/abs/1805.03751) and [Foote, Han and Oh](https://arxiv.org/abs/0906.0821).

## Two-dimensional exact stress controls

For any smooth scalar function $F=F(K,J)$ put
$$
 \beta=-2F_J,\qquad u=-F_K-\operatorname{div}(\beta\nabla K),\qquad
 T=\operatorname{cof}_g(\nabla^2u)+(Ku+F)g+\beta\,dK\otimes dK.
$$
Here $\operatorname{cof}_g A=(\operatorname{tr}_g A)g-A$ on symmetric covariant tensors in dimension two. All divergences use the physical $g$. One has
$$
 \operatorname{div}\operatorname{cof}_g(\nabla^2u)=-K\,du,\qquad
 \operatorname{div}(\beta\,dK\otimes dK)
 =\operatorname{div}(\beta\nabla K)dK+\tfrac12\beta\,dJ .
$$
The coefficient of $dK$ in $\operatorname{div}T$ is $u+F_K+\operatorname{div}(\beta\nabla K)=0$, and that of $dJ$ is $F_J+\beta/2=0$. Thus $B=\operatorname{cof}_g T$ satisfies both Codazzi equations. There is no division by a curvature invariant. For example, target support in a closed $K$-range avoiding the two pole curvature values yields a global field by extending by zero near both poles. On a regular inverse sheet over a sufficiently small open invariant-coordinate ball, a compactly supported function can be used just on that sheet and extended by zero. This realizes arbitrary two-variable potentials there. The construction imposes relations between the resulting tensor components.

In particular take $F=-H(K)$. Then
$$
 B=H''(K)\nabla^2K+H'''(K)dK\otimes dK+(KH'(K)-H(K))g .
$$
At a regular $(K,J)$ point the three symmetric forms on the right span the three-dimensional fiber. In an orthonormal frame with first direction $\nabla K/|\nabla K|$, the first two tensors $g,dK\otimes dK$ are diagonal and independent. The mixed component of $\nabla^2 K$ is nonzero because $dJ=2\nabla^2K(\nabla K,\cdot)$ is independent of $dK$. Invariant cutoff functions with separately prescribed scalar jets give all three pointwise directions. The two-variable formula permits genuinely varying the potential along the same curvature level. Its evaluation can require derivatives of $K$ through order four and of the actual position through order six. Discretizing these derivatives introduces errors even when the continuously defined fields satisfy Codazzi identically.

## Prescribed patches and the remaining scalar equation

Put $B^0_t=(1-t)B_0+tB_1$ for the actual endpoint forms; it is Codazzi for all $t$. In the two free annuli use cutoffs to join its associated stress to those of the true moving R1820 outer portions of the protected patches. The sources of divergence are supported only where the cutoffs vary, in compact strictly interior transition subannuli on which the finite-order right inverse just proved applies. Project the cut-and-pasted stress there, extending the compactly supported correction by zero. The source vanishes identically at $t=0,1$; the correction vanishes then as well. The source and all its time derivatives use the same fixed spatial operators. The resulting second form is Codazzi on the complete material sphere, agrees with the true moving second forms on the protected open waist and polar disks, and has exactly the original endpoint second forms. The polar patches retain their original regularity. This proof also allows nonsymmetric local input shapes whenever the original data agree on the prescribed open germs.

A finite collection of additional free sites may be treated independently. First, any prescribed symmetric value at one point extends as a local analytic Codazzi field. In a coordinate rectangle take the stress component $T^{22}$ freely and prescribe $T^{11},T^{12}$ on the initial $x^1=0$ line. The two divergence equations solve for their $x^1$ derivatives with analytic coefficients and tangential derivatives. The analytic Cauchy theorem gives the local field. A relative cutoff and the support-preserving divergence correction on its transition region leave the field exactly unchanged on the smaller disk and outside the larger disk. For disjoint disks these corrections have disjoint supports.

One can prescribe the **full local Gauss equation** as well. At a negative-curvature site write each true endpoint shape in an orthonormal eigenframe as $\operatorname{diag}(\lambda_i,K/\lambda_i)$, $\lambda_i>0$. Interpolate the oriented frames by rotations and interpolate the positive eigenvalue geometrically. This connects the actual shapes at the site with fixed determinant and operator norm bounded by the endpoint maximum. At a positive-curvature point where the signs agree, use signed positive-definite logarithmic interpolation. In either case choose a smooth-in-time oriented initial Cauchy direction with nonzero normal curvature along the compact path at the point. In indefinite signature use its positive eigenline. In definite signature any direction works.

Choose local analytic material coordinates at the site, rotated linearly with the chosen Cauchy direction. On its initial segment prescribe the two angular-column second-form components using the chosen pointwise values plus $(1-t)$ and $t$ times the variations of the two actual endpoint traces from their central values. Each endpoint trace is taken on its own endpoint segment in the corresponding coordinate frame at the same segment parameter. The data agree with both full actual endpoint Cauchy traces; their angular normal coefficient remains nonzero on a uniformly shorter segment. Eliminate the other diagonal entry by the true Gauss determinant and apply analytic Gauss–Codazzi Cauchy evolution. The rotated finite coordinate neighborhoods contain one fixed smaller material disk by compactness. Actual endpoint solutions follow by uniqueness. A cutoff farther out and the compact divergence correction preserve these new germs, the previous three germs, all global Codazzi equations and both endpoint forms simultaneously. Since $3.017\,r_*<1$ at the true endpoints, the eigenvalue interpolation and a uniform shrink also preserve the same strict focal bound on the added disks. The disk sizes and cutoff correction estimates depend on the finite set. In particular a dense sequence of stations has no supplied uniform norm bound.

The affine interpolation alone has
$$
 \det_g B_t^0-K=-t(1-t)\det_g(B_1-B_0).
$$
On the straight R1820 waist its complete angular column agrees with the true waist throughout, since the angular curvature is affine and the mixed component in its orthonormal frame is the same fixed multiple of it. A global exact solution would also need to cancel the scalar determinant defect in both free annuli, then be developed with a consistent pose and tested on the actual closed geometry. The separate R1820 position family and the present Codazzi family do not supply a single solution to both requirements.
