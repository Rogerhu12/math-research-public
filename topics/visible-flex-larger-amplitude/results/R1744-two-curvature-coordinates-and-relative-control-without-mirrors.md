# Two intrinsic curvature coordinates and relative control without mirror symmetry on the four realized spheres

**Status: proved within the stated scope.**

The four explicitly certified metrics of R1736 have zero local Killing fields on every connected open subset inside either punctured hemisphere. On a dense open subset, two scalar curvature invariants give an explicit local differential operator producing every compactly supported divergence-free symmetric stress. In particular the supported Codazzi gluing in R1740 applies to nonsymmetric moving boundary patches and to transition regions without any angular symmetry. This supplies controls for intermediate phases whose mirrors differ from those of the prescribed endpoints.

## Intrinsic coordinates of the actual metrics

At the crossing $x=q=0$ of one waist axis, expand the intrinsic curvature as
$$
 K=K_{00}+A x^2+D q^2+O((|x|+|q|)^4).
$$
Both linear terms and all terms odd in either variable vanish by the two mirrors of the metric. Let $a=\alpha/2$, $c=3e=.996$, $\mu=1-c$, $\nu=1+c$, and write $P=2ax+p_3x^3+O(x^5)$. The actual Bernstein value at the waist gives $p_3=.5704(1.4375)+\beta-4\alpha/3$. The exact equatorial curvature of R1732 gives
$$
 D=-a c^2(4+2c^2)/L^2.
$$

For a direct check in the meridian direction, along $q=0$ write the plus position as $(U,0,Z)$, with
$$
 U=1+e+\tfrac12 a\mu x^2+b_4 x^4+O(x^6),\quad
 b_4=\mu p_3/8+(21e-3)a^2/24 ,
$$
$$
 Z=Lx+L\zeta x^3/3+O(x^5),\qquad
 \zeta=a+3ea^2/L^2,\qquad d_2=\zeta+a^2\mu^2/(2L^2).
$$
Indeed $r=1+ax^2/2+(Q_2/12+5a^2/24)x^4+O(x^6)$, $h=1-2ax^2+(2a^2-p_3/2)x^4+O(x^6)$, with $Q_2=3p_3/2-4a^2$. The vertical perturbation $(u+P/2)h/L$ starts with $a^2x^3/L$. Here $|F_x|=L(1+d_2x^2)+O(x^4)$, $F_q=r e_q$, and the mixed second form vanishes by mirror symmetry. With the normal $(-Z',0,U')/|F_x|$, the two diagonal components have expansions
$$
 l=-a\mu+[-12b_4+a\mu(\zeta+d_2)]x^2+O(x^4),
$$
$$
 n=\nu+[a(1-9e)/2+\nu(\zeta-d_2)]x^2+O(x^4).
$$
Taking $K=ln/(r^2|F_x|^2)$ yields
$$
 L^2 A=-12\nu b_4+4a\mu\nu d_2+a^2\mu(1+15e)/2 .
$$
For all four frozen inputs, $.0035<a<.0053$, $.25<L<.255$, $|\beta|<.0031$, $.79<p_3<.83$ and $0<d_2<.0058$. These rational bounds imply $A/L^2<-2.1$ and $-.55<D<-.29$.

Set $J=|dK|_g^2$. The waist metric is $\operatorname{diag}(L^2,1)$ at the chosen point. The coefficient of $xq$ in the two-form $dK\wedge dJ$, in the order $dx\wedge dq$, is
$$
 16AD(D-A/L^2)\ne0 .
$$
The determinant is real analytic throughout the connected open cylinder $0<x<\infty$ and is nonzero somewhere arbitrarily close to that waist crossing. Therefore its nonzero set is open and dense in this entire cylinder. A Killing field preserves both scalar invariants and hence vanishes wherever their gradients are independent. Continuity eliminates it on every open subset, including neighborhoods of the mirror axes. Equatorial reflection gives the other hemisphere.

## An explicit local stress projector

Write $\mathcal K V=\mathcal L_V g$. On any open set where $dK,dJ$ are independent define a differential operator $L$ from symmetric metric variations $h$ to vector fields by
$$
 dK(Lh)=D_gK[h],\qquad dJ(Lh)=D_gJ[h].
$$
The right sides are the metric variations of the two scalar invariants, at orders at most two and three respectively. Naturality under pullbacks gives $L\mathcal K V=V$. Using metric volume and its fiber inner products for adjoints, set
$$
 \Pi=(I-\mathcal K L)^*.
$$
This is a local differential operator of order at most four. Its output has zero divergence since $(I-\mathcal K L)\mathcal K=0$ and $\mathcal K^*=-2\operatorname{div}$ with the positive derivative convention for divergence. For any divergence-free symmetric stress $S$, $\Pi S=S-L^*\mathcal K^*S=S$. Compact supports stay inside themselves. On any fixed compact subpatch of independence the order-four coefficients and their derivatives are bounded, giving the corresponding $C^{k+4}$ to $C^k$ estimates. At the vanishing locus of $dK\wedge dJ$ this formula is not asserted. The supported linear divergence theorem used in R1740 still applies to an open transition region crossing that locus, since its adjoint Killing kernel is zero. It no longer requires invariant sources. This applies to full symmetric stresses in dimension two, and hence to both Codazzi equations via $B\leftrightarrow (\operatorname{tr}_g B)g-B$.

## Genuine two-angle local boundary motions

For $s\in[-1,1]$ and $|\epsilon|\le1$ put $\tau=\epsilon(1-s^2)$, $k=3e/2$ and prescribe the waist tangent angle relative to $e_q$ by
$$
 \alpha_s(q)=s\arctan(k\sin2q)+\tau\arctan(k\cos2q).
$$
Use the same actual material speed $v=(1+k^2\sin^2 2q)^{1/2}$ as in R1732, so the tangent is $v(\cos\alpha_s e_q-\sin\alpha_s e_r)$. It is antiperiodic and integrates to a closed planar rim. Cauchy-Schwarz, the denominators $1+k^2\sin^22q,1+k^2\cos^22q\ge1$, and $s^2+\tau^2\le1$ give $|\alpha'_s|\le3e\sqrt{s^2+\tau^2}<1$. Thus its angular second form $n=v(1+\alpha'_s)$ is strictly positive throughout. Taking $F_x=Le_z$ gives $m=0$ and $l=K\det g/n$. The analytic Cauchy argument of R1732 provides a fixed positive band. The endpoints are exactly the prescribed physical endpoints. For $\epsilon\ne0$ the midpoint need not have the two original mirrors or quarter-turn symmetry.

At the pole use the path through the actual Hessians given by
$$
 D_s=-a_p I+b_p\left[s\begin{pmatrix}1&0\\0&-1\end{pmatrix}
 -\tau\begin{pmatrix}0&1\\1&0\end{pmatrix}\right],\qquad
 A_s=\sqrt{K_*/\det D_s}\,D_s .
$$
Here $a_p,b_p,K_*$ are the actual pole values of R1740. The operator norm of the traceless bracket is $\sqrt{s^2+\tau^2}\le1$, giving uniform definiteness and matching both endpoints. The same small-disk Dirichlet argument produces actual polar caps. Half-turn symmetry alone still forces the pole height gradient to vanish. The support theorem now glues their forms to those of the turning collar without imposing either individual axial mirror. As in R1740 this is exact global Codazzi with Gauss exact on the retained local patches.

## Relative physical computation on the intervening annulus

A separate original test used the R1740 mirror-preserving germ. Its code propagated the two normalized Codazzi equations with the meridional second form as the free input. Complete boundary transfer rows were eliminated before optimizing the scalar Gauss residual. The fine nonrigid control transferred the actual difference between the two endpoint forms with independent normalized Gauss error below $2.28\times10^{-9}$ and developed Gram errors below $9.1\times10^{-9}$. The half-turn double-sided seam error in second form was below $2.5\times10^{-10}$ in all four words. The independent middle Gauss errors at that phase ranged from $.5306$ to $.6000$. Neither the stress projector nor the relative boundary calculation furnishes a full isometric movie yet.

See the [original four-word record](../notes/2026-12-11-r1744-relative-annular-transfer.md).
