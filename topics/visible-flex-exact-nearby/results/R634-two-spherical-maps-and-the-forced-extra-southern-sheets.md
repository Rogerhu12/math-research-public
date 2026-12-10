# Two spherical maps on every positive receiver and the forced extra southern sheets

Take any of the genuine positive disks at a near-turn strict cut, in outward arclength $r$ with metric $dr^2+w^2d\theta^2$. Use an oriented polar frame $U,V,N$ of the immersion with $U$ outward, $V$ angular, $U\times V=N$ and positive shape. Reverse angular orientation too if needed at the north. Put $u=w_r$, $q=\sqrt{1-u^2}$, $k=w^2K$, and
$$
 H=\begin{pmatrix}S&P\\P&Q\end{pmatrix}=w\,II,\qquad H_0=\operatorname{diag}(k/q,q)
$$
in this orthonormal frame. Thus $H_0$ is the reference rotational shape times radius. Define
$$
 A=uN-qU,\qquad B=uN+qU .
$$
These are unit vectors, depending on the actual normal and meridian tangent. Both extend smoothly over the regular pole, since $q/w$ is a smooth even radial factor and $wU$ is smooth there. The second is exactly constant on the rotational solution.

## Exact derivatives and unsigned area

Use oriented frames $E_A=uU+qN,V$ at $A$ and $E_B=uU-qN,V$ at $B$. In the conformal time $dt=dr/w$ the matrices with columns the $t,\theta$ derivatives are exactly
$$
 dA=-D(H+H_0),\qquad dB=-D(H-H_0),\qquad D=\operatorname{diag}(1,u).
 \tag{1}
$$
This follows by differentiating the two formulas using $u_t=-k,\ q_t=uk/q$, $U_t=SN,\ U_\theta=uV+PN$ and the Weingarten equations. In particular
$$
 J_A=u(4k+qW),\qquad J_B=-u q W,\qquad
 W=\frac{P^2+(k/q^2)(Q-q)^2}{Q}.
 \tag{2}
$$
Indeed $\det H=k$ and $qW=S q+Q k/q-2k$. This identifies the [common nonnegative moment source](R634-one-positive-source-for-all-angular-moments-on-both-true-wings.md) intrinsically as the area of a second spherical mapping with multiplicity after multiplication by $|u|q$.

In particular $A$ is an orientation-preserving local diffeomorphism throughout the southern disk, including at the pole by (1) in regular frames. $B$ reverses orientation except where its entire derivative vanishes. On the two actual degree-one [spectrum](R634-the-full-relative-spectrum-and-all-axial-tensors-on-both-real-wings.md) and [signed phase](R634-a-complete-signed-cap-phase-and-one-sided-spectral-contact.md) solutions there are no such points off the pole, since the regular relative tensor has only its simple central zero. This also holds on **any** complete symmetric positive disk matching the actual rim tensor, by the [true winding](R634-three-turns-of-the-true-relative-tensor-at-both-ends.md) and positive interior zero indices. At the north both signs hold up to the maximal-radius circle and reverse beyond it. Formula (1) has rank one there for $A$, and for $B$ at every nonzero relative tensor point: a nonzero difference of distinct positive matrices of equal determinant is indefinite.

The same computation identifies the actual pole branching of $B$. In regular normal material coordinates $\xi=x+i y$ and tangent coordinates at its axial value, choose orthonormal frames agreeing under the pole differential of the immersion. In (1) after division by $w$ and return to regular frames, the leading differential is minus the linear traceless tensor of the shape, since the rotational tensor has no linear term, $u=1+O(|\xi|^2)$ and the tangent frames agree to zeroth order. For an index-one relative zero the linear term is nonzero by the [pole derivative result](R634-ordered-receivers-are-strictly-separated-by-one-real-pole-jet.md). The same is true for the [prescribed-region disks of nonzero parameter](R634-six-boundary-signs-control-the-pole-on-the-normal-domain-branches.md). By threefold rotation and reflection its matrix is
$$
 d\begin{pmatrix}x&-y\\-y&-x\end{pmatrix},\qquad d\ne0 .
$$
Consequently $B(\xi)-B(0)$ in the tangent chart starts with $-d\bar\xi^2/2$, with exact local degree $-2$.

On the south the spherical areas counting multiplicity on the full positive disk with boundary at $R$ satisfy
$$
 \operatorname{area}(B)=2\pi q_R(\bar Q_R-q_R),\qquad
 \operatorname{area}(A)=4\pi q_R^2+\operatorname{area}(B).
$$
Use the mean identity of the common-source theorem or differentiate $q(\bar Q-q)$ by $Q_t=P_\theta+u S$, obtaining $q u\bar W$, and integrate $4ku=-2(u^2)_t$. At an interior geodesic circle $u=0$, $A=-B$ and both are stationary in one direction. Unsigned areas on the northern disk are obtained by adding absolute changes separately across that parallel.

## A first-order relation between the two sphere images

Where $u\ne0$ regard $B$ locally as a function of $A$. In the indicated frames its derivative is $D(H-H_0)(H+H_0)^{-1}D^{-1}$. Put $M=H_0^{-1/2}H H_0^{-1/2}$, of determinant one. Conjugating the derivative by $D H_0^{1/2}$ gives
$$
 (M-I)(M+I)^{-1}.
$$
This real symmetric traceless matrix has eigenvalues $\pm\lambda$ of magnitude strictly less than one, since the positive eigenvalues of $M$ are reciprocal. The only distortion factor in this conjugation is the known ratio $\sqrt k/(|u|q)$ or its reciprocal. In particular on any material interval with $k=u^2 q^2$ the map between spherical images is antiholomorphic on every inverse chart. This conclusion is independent of the amplitude of the tensor. The relation $k=u^2(1-u^2)$ on an outward increasing interval is equivalent to $u=J/\sqrt{J^2+w^2}$ for a constant $J>0$, by differentiating in $w$.

## The opposite axial direction is covered at least three times on the south

Assume a smooth positive dihedrally symmetric full southern cap realizes the whole measured Cauchy circle, including the orientation at the pole corresponding to the original positive normal region. Use its normalized unit rotation axis $p$, so $N(0_{\rm pole})=p$. Take the [true axial measurements](../notes/2026-12-10-e68bc6c3-R634-four-axial-spatial-positions-and-the-weak-height-test.md) and [slope intervals](R634-exactly-six-normal-height-crossings-at-either-physical-turn.md) at a sufficiently close positive cut. At the second mirror $p\cdot N<-.073$, $p\cdot U>0$ and $0<u<.046$. Along that geodesic the angular vector $V$ is constant. The angle $\beta$ of the normal measured from $p$ with the positive meridian turning has $\beta(0)=0$, $\beta_r=S/w>0$, $p\cdot N=\cos\beta$, $p\cdot U=\sin\beta$. Thus $\beta(R)>\arccos(-.073)$ even allowing additional whole turns. The angle of $A$ is $\beta+\arccos u$, strictly increasing from zero. At $R$ it exceeds $\pi$ by at least $\arccos(-.073)+\arccos(.046)-\pi>.027$. Therefore $A=-p$ at a regular interior point. Threefold symmetry gives three distinct such points and by (1) an open neighborhood with at least three sheets. This condition concerns the comparison map $A$. The original cap Gauss map $N$ need only cover its given target once.
