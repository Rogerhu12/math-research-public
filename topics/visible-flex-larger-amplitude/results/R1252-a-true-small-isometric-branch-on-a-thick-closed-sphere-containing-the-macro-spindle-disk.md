# R1252. A true small isometric branch on a thick closed sphere containing the macro spindle disk

**状态：已证明；同一张含实际宏 spindle 核的厚闭面具有任意小的真实非刚等距支。宏核在这条支上逐点静止，宏观材料位移仍欠同一个全局材料时钟。**

The finite spindle disk of R1243 and a true small shape-changing branch can be placed on one closed embedded surface, with one metric and with a uniform normal tube. The construction uses an actual planar patch of the recipient and the fixed outer end of the annulus in R1025. The nonlinear annulus is solved after its physical radius and reference slope have been chosen. No deformation of a curved patch is being declared isometric merely because it is small.

Here is the precise conclusion. There is a smooth reference embedding $X:\mathbb S^2\to\mathbb R^3$, namely the milder recipient of R1243 before its optional time-dependent modification, with
$$
 \operatorname{diam}X(\mathbb S^2)<2.432,\qquad
 \operatorname{reach}X(\mathbb S^2)\ge .33.
 \tag{1}
$$
It contains the actual enlarged spindle disk with
$$
 a_0=\frac{27}{40},\qquad R=\frac{23}{20}.
 \tag{2}
$$
For every $\epsilon>0$ there are a positive definite metric $g$ on the same material sphere and a family $F_t$, $0\le t\le1$, with the following properties.

* Every $F_t$ is a closed $C^2$ embedding, the family is continuous in the strong $C^2$ topology, and $F_t^*e=g$ exactly.
* On the entire disk in (2), and on a fixed open enlargement of it, $F_t=X$ pointwise for every $t$.
* The motion is confined to one disk strictly inside an actual planar patch of $X$. Four additional small identifying marks are stationary. Everywhere else the recipient is unchanged.
* Uniformly in $t$, $\|F_t-X\|_{C^2}<\epsilon$, after reducing the choices as necessary. The norm is taken in one fixed finite smooth atlas. Every phase has diameter $<2.44$ and reach $>.325$.
* For every $0<t\le1$, the images $F_t(\mathbb S^2)$ and $F_0(\mathbb S^2)$ are not congruent under $E(3)$, reflections included. In particular their Hausdorff distance modulo $E(3)$ is strictly positive.

The metric is designed once and then frozen. For that one chosen metric, restricting to arbitrarily short nonzero phase intervals already gives arbitrarily small genuine shape changes. A different use of the assertion is to place such a metric and its whole movie in any prescribed $C^2$ neighborhood of $X$.

For the endpoint quantities of this topic the conclusion is
$$
 \delta_E>0,\qquad
 \operatorname{reach}(F_t)>.325>.1D_0,\qquad D_0<2.44,
 \tag{3}
$$
and there is no macroscopic lower bound for $\delta_{\rm mat}$. In fact the construction can be made to satisfy $\delta_{\rm mat}\le2\epsilon$. The five marked spindle points used in R1243 are stationary in this movie.

## 1. The donor result that has the required outer boundary

The donor needed here is [R1025, *Two height axes yield a nonlinear static annulus with a genuinely tilted planar disk*](R1025-two-height-axes-yield-a-nonlinear-static-annulus-with-a-genuinely-tilted-planar-disk.md), using the complete finite annulus selected in [R1021, *A finite physical annulus with two oscillator resonances, all integer high modes separated, and an independently adjustable tilt of the disk*](R1021-a-finite-physical-annulus-with-two-oscillator-resonances-all-integer-high-modes-separated-and-an-independently-adjustable-tilt-of-the-disk.md).

We state the exact interface from those results. Its reference slope is positive on one finite physical annulus
$$
 0<\bar r_-<\bar r_+<\infty
$$
and extends smoothly by zero at both ends. Both ends have a genuine flat extension. The two selected modes are four and five. R1021 chooses the finite profile and its endpoint-preserving controls so that the coefficient $I_-$ of the relative disk inclination is nonzero. Under a positive global scaling of the slope by $\nu$, the inclination coefficient is
$$
 I(\nu)=\nu^{-1}I_-+\nu I_+ .
 \tag{4}
$$
Both coefficients are finite for the fixed donor. Under a physical change of radii $r=\lambda\bar r$, with the modal heights pulled back, the common extra factor is $\lambda^{-2}$. Thus the coefficient remains nonzero for every sufficiently small fixed positive $\nu$, after fixing any $\lambda>0$.

For each such fixed physical input R1025 gives a positive interval of nonlinear design parameters $\zeta$ and an actual developed annulus $Y_\zeta$. The metric there is
$$
 g_\zeta=(1+p_\zeta(r)^2)\,dr^2+r^2\,d\theta^2.
 \tag{5}
$$
The complete two height equations, the two true transmission traces, the rotation and translation periods, and the return equations are solved. The annulus has smooth flat extensions at both ends. Its outer plane is normalized to be fixed pointwise. Its inner Euclidean disk is placed by one actual affine rigid motion $S_\zeta$, including its true translation. Relative to the normal of the outer plane, its tilt satisfies
$$
 |\vartheta_\zeta|
   =|I_{\lambda,\nu}|\,\zeta^2+O(|\zeta|^3),
 \qquad I_{\lambda,\nu}\ne0.
 \tag{6}
$$
All quantities in (6) belong to that selected donor, not to an unrelated oscillator or a formal first-order field.

One may enlarge the outer end by a planar annulus. In Cartesian material coordinates $x=(r\cos\theta,r\sin\theta)$, take the outer boundary radius to be $\rho$, larger than the actual donor endpoint. Translate and rotate the fixed outer frame so that the filled disk $Y_\zeta:\{|x|\le\rho\}\to\mathbb R^3$ satisfies
$$
 Y_\zeta(x)=(x,0)
 \quad\hbox{on an open outer collar},\qquad
 Y_\zeta(x)=S_\zeta(x,0)
 \quad\hbox{on the inner disk}.
 \tag{7}
$$
Its induced metric is radial on the whole filled disk: (5) on the annulus and the Euclidean metric on its planar extensions. The word “flat” at an original endpoint is used before extension in its exact sense: every jet of the remainder vanishes. After extension, the collar in (7) is an actual open set.

These are conclusions of the two-axis construction in R1025. They are stronger than just two homogeneous flat-ended linear solutions. In particular R1025 proves that its two auxiliary curvature sources vanish, obtains the actual horizontal translation period, and matches the Cartesian jets at its internal cut. Its last section proves uniform $C^2$ convergence to the radial reference on the complete filled disk, including the inner pose. Those facts are the donor interface used below.

The primary analytic background is Boyang Hu, *Smooth isometric bending of a closed sphere* (2026), Hexagon preprint **2611.00534v1**, not an arXiv identifier. The pertinent statements are Proposition 2.3 on planar reconstruction, Theorem 2.5 on geometric closure, and Theorem 10.3 on a nonradial height with flat ends; the nonlinear inverse and its residual corrections are in §§7–9. The two-axis, two-mode extension and its nonzero inner tilt are the specific results of R1021 and R1025, not an additional assertion of Hu's single-mode theorem. [Primary record](https://hexagonmath.org/2611.00534v1); [complete original geometry source](https://hexagonmath.org/api/v1/works/2611.00534v1/source?path=02-geometry.tex); [complete original endpoint source](https://hexagonmath.org/api/v1/works/2611.00534v1/source?path=10-endpoint-and-sphere.tex).

## 2. Scaling the input before solving

We need the donor to fit in an arbitrarily small pre-existing planar patch without introducing a small radius of curvature. This follows from independent choices of physical radius and reference slope.

Choose a planar material chart of the recipient, with its actual embedding equal to $(x,0)$. Choose a closed round disk strictly inside that chart. First fix $\lambda>0$ so that $\lambda\bar r_+$ and one added outer planar collar fit strictly inside the chosen disk. The new positive inner radius
$$
 r_-=\lambda\bar r_->0
$$
is now fixed. A potentially large ratio $\bar r_+/\bar r_-$ causes no limiting operation.

Let $\bar p$ denote the selected finite donor slope, before its final positive amplitude scaling. Put
$$
 p_{\lambda,\nu}(r)=\nu\bar p(r/\lambda),\qquad
 h_{\lambda,\nu}(r)=
     \lambda\nu\int_{\bar r_+}^{r/\lambda}\bar p(v)\,dv .
 \tag{8}
$$
Extend $h_{\lambda,\nu}$ by its inner constant and by zero outside the outer endpoint. Flatness makes these extensions smooth. If
$$
 M_0=\|\bar p\|_\infty,\qquad M_1=\|\bar p'\|_\infty,
$$
then on the whole Cartesian disk
$$
 \begin{split}
 \|h_{\lambda,\nu}\|_\infty
       &\le\lambda\nu(\bar r_+-\bar r_-)M_0,\\
 \|\nabla h_{\lambda,\nu}\|_\infty&\le\nu M_0,\\
 \|D^2h_{\lambda,\nu}\|_{\rm op,\infty}
       &\le\frac{\nu}{\lambda}
          \max\{M_1,M_0/\bar r_-\}.
 \end{split}
 \tag{9}
$$
The last line uses the exact Hessian eigenvalues $h''$ and $h'/r$ of a radial graph, with zero Hessian on the two planar extensions. Consequently the reference graft tends to the original flat disk in $C^2$ as $\nu\downarrow0$, for the already fixed $\lambda$. All higher derivative norms are finite for each such choice.

The homogeneous axial equation of R1021 is conjugated by a nonzero scalar under these two constant rescalings. Its real endpoint lines, all integer spectral estimates and the chosen travel angles remain the corresponding input data. Equation (4), with the common $\lambda^{-2}$ factor, lets us select $\nu>0$ sufficiently small for both (9) and $I_{\lambda,\nu}\ne0$. Fix this one $\nu$.

Apply R1025 to this input. Its reference inverse constants and its positive nonlinear radius may depend on the now fixed $\lambda,\nu$. Take one nonzero $\zeta$ sufficiently small that its developed disk is as close as required in $C^2$ to the reference graph
$$
 X_{\lambda,\nu}(x)=(x,h_{\lambda,\nu}(|x|)),
$$
and that (6) is nonzero with $|\vartheta_\zeta|<\pi/4$. Then freeze $p_\zeta,Y_\zeta,S_\zeta$, all their recovered parameters, and all coordinates.

This is the order of choices: a finite donor, a physical fitting radius, a small positive reference slope, and finally a nonzero nonlinear design parameter. The nonlinear solution itself is never subjected to an anisotropic world dilation. No claim that such a dilation preserves its nonlinear first form is needed. Nor is a uniform inverse as $\lambda$ or $\nu$ tends to zero being assumed. The slope and the metric controls may change along the design solve; they do not change during the movie.

## 3. A graft with an exactly stationary exterior

Let $Q_\phi$ be the ambient rotation by $\phi$ about the line normal to the recipient's planar patch through the center of the graft. In the coordinates of (7), it is the usual rotation about the vertical axis. Let $q_\phi x$ denote the corresponding rotation of the material plane. For $0\le\phi\le\pi$, put
$$
 Y_{\zeta,\phi}(x)=Q_\phi Y_\zeta(q_{-\phi}x).
 \tag{10}
$$
The induced metric of $Y_\zeta$ is radial, so
$$
 Y_{\zeta,\phi}^*e
    =q_{-\phi}^*(Y_\zeta^*e)=Y_\zeta^*e
 \tag{11}
$$
on the whole material disk. Equation (11) is an identity for all three first-form coefficients.

On the entire outer collar,
$$
 Y_{\zeta,\phi}(x)
       =Q_\phi(q_{-\phi}x,0)=(x,0).
 \tag{12}
$$
Thus the value and every Cartesian derivative there are independent of phase. Replace the original planar disk of the recipient by (10), and leave the entire exterior pointwise fixed. There is no boundary matching equation left over: the maps coincide on an open annulus. On the inner disk the map is the true rigid motion
$$
 x\longmapsto Q_\phi S_\zeta(q_{-\phi}x,0).
 \tag{13}
$$
The full material domain remains the same sphere. At its center (13) is an ordinary affine map in Cartesian coordinates; no polar singularity occurs.

Set $t=\phi/\pi$ and define $F_t$ by this replacement, together with the stationary modifications described below. Freeze
$$
 g=F_0^*e .
 \tag{14}
$$
On the active disk (11) proves the equality with $g$. On its complement the map is independent of $t$. Equation (12) proves the common metric and the actual Cartesian map agree across the complete collar. Thus $F_t^*e=g$ on the whole sphere.

There is also a useful uniform estimate. The radial reference graph is equivariant:
$$
 Q_\phi X_{\lambda,\nu}(q_{-\phi}x)=X_{\lambda,\nu}(x).
$$
Rotations preserve Euclidean tensor operator norms. Therefore, using the Cartesian $C^2$ norm on this round disk,
$$
 \sup_{0\le\phi\le\pi}
 \|Y_{\zeta,\phi}-X_{\lambda,\nu}\|_{C^2}
 =
 \|Y_\zeta-X_{\lambda,\nu}\|_{C^2}.
 \tag{15}
$$
One fixed multiplicative chart constant suffices for any chosen global atlas. Equations (9) and (15) give uniform smallness on the whole closed surface. The moving maps are smooth jointly in the disk coordinates and in phase; the exact fixed collar gives strong $C^2$ continuity after grafting.

## 4. The actual macro spindle recipient and its complete normal tube

Use the milder body constructed in the final part of [R1243](R1243-an-oblique-spherical-spindle-disk-on-a-thick-nonconvex-closed-comparison.md). Its smooth convex inner core is closed by graphs constant on positive-radius disks near its two axial endpoints. The rear unit-ball cut and its smoothing leave those terminal planar neighborhoods available. Passing to the outward parallel at distance $b=.33$ preserves an open planar patch there. This is a genuine patch of the complete surface in (1).

The protected disk has the exact formula
$$
 \begin{split}
 S_{a_0}(u,\psi)
   &=\left(a_0\cos u\cos(\psi/a_0),
           a_0\cos u\sin(\psi/a_0),I_{a_0}(u)\right),\\
 I_{a_0}(u)&=\int_0^u\sqrt{1-a_0^2\sin^2v}\,dv,\\
 \sin u&=\sin l\sin q,\qquad
 \psi=\operatorname{atan2}(\sin l\cos q,\cos l),
 \qquad 0\le l\le R.
 \end{split}
 \tag{16}
$$
Its first form is $dl^2+\sin^2l\,dq^2$. R1243 retains a fixed small open enlargement, so the graft disk and the stationary marks may be chosen disjoint from all of it. In particular (16) is exactly the same map at every phase, including all material labels. The old negative-curvature portion outside the terminal planar patch is also unchanged by the graft and the marks.

For clarity, we give the complete stability argument behind the numerical margins. On the unmodified reference $X$, fix
$$
 \rho_*=\frac{327}{1000}<.33
$$
and let
$$
 \mathcal N_0(p,s)=X(p)+s\,n_X(p),
 \qquad (p,s)\in P:=\mathbb S^2\times[-\rho_*,\rho_*].
 \tag{17}
$$
The reach bound in (1) makes this map injective. Its differential is nonsingular. In the product norm $g_X+ds^2$, the tangent stretches have the lower bound
$$
 1-\frac{\rho_*}{.33}=\frac1{110}>0;
 \tag{18}
$$
the normal-direction stretch is one. Here we use the elementary focal consequence of reach, $|k_i|\le1/.33$, or the same stretch estimate from R1243's full normal product.

The following constants describe an actual $C^2$ neighborhood; no sampled normal-pair test is involved. Cover the compact product $P$ by finitely many coordinate cores inside convex coordinate neighborhoods. In neighborhood $j$, choose an invertible matrix $A_j$ equal to the derivative of $\mathcal N_0$ at its center, and shrink the neighborhood so that
$$
 \|D\mathcal N_0-A_j\|<\tfrac14\sigma_{\min}(A_j).
$$
Let $\lambda_*=\min_j\sigma_{\min}(A_j)>0$. There is a Lebesgue radius $\eta_*>0$, for one fixed product distance on $P$, such that every pair at distance less than $\eta_*$ lies in one such convex neighborhood. For the remaining pairs put
$$
 m_*=\min_{\operatorname{dist}_P(z,z')\ge\eta_*}
          |\mathcal N_0(z)-\mathcal N_0(z')|>0.
 \tag{19}
$$
Positivity follows from compactness and injectivity, including pairs with different signed distances and points on different parts of the sphere.

For maps $Z$ sufficiently close to $X$ in $C^2$, their normals are well defined and
$$
 \|\mathcal N_Z-\mathcal N_0\|_{C^1(P)}
       \le C_N\|Z-X\|_{C^2}.
 \tag{20}
$$
This follows directly in each surface chart from
$n_Z=(Z_1\times Z_2)/|Z_1\times Z_2|$, the positive lower bound for the reference area factor, and differentiation once. The finite constant $C_N$ and the size of this neighborhood are fixed from $X$, its atlas, and $\rho_*$.

Choose the total perturbation so small that the left side of (20) is less than
$$
 \min\{\lambda_*/4,m_*/3\}.
 \tag{21}
$$
For two nearby coordinate points, integration along their straight coordinate segment and comparison with $A_j$ gives
$$
 |\mathcal N_Z(z)-\mathcal N_Z(z')|
      \ge\tfrac12\sigma_{\min}(A_j)
                    |\operatorname{coord}(z)-\operatorname{coord}(z')|.
$$
For a far pair (19), the two position errors in (21) give a separation greater than $m_*/3$. The same derivative comparison proves nonsingularity. Thus $\mathcal N_Z$ is an injective immersion of the entire compact signed normal product $P$, hence an embedding. Every point at distance less than $\rho_*$ from the closed surface has a nearest point and its displacement from that point is normal. Injectivity of this one product makes that nearest point unique. Therefore
$$
 \operatorname{reach}(Z(\mathbb S^2))\ge .327>.325 .
 \tag{22}
$$
This controls both signs, all close pairs, all separated pairs, and all pairs meeting the graft or any stationary mark.

Impose also $\|Z-X\|_{C^0}<.003$. Then
$$
 \operatorname{diam}Z(\mathbb S^2)
       \le\operatorname{diam}X(\mathbb S^2)
                    +2\|Z-X\|_{C^0}
       <2.438<2.44.
 \tag{23}
$$
A positive $C^2$ threshold achieving (20)–(23) can be written as the minimum of the initial normal-coordinate neighborhood, $.003$, $\lambda_*/(4C_N)$, and $m_*/(3C_N)$, with strict inequalities. Equations (9) and (15), and the small stationary marks below, put every phase inside this one neighborhood. Constants are taken before the donor amplitude is selected. In particular the all-phase radius in (22) is a property of the actual closed graft, not a bound inherited only on the old spindle subset.

## 5. Stationary marks and noncongruence of the whole images

There is enough room in the actual planar patch for the active closed disk and four disjoint additional small disks. Make the latter disjoint also from an open outer collar of the graft. Their radii may be chosen first and fixed.

Use the construction of the identifying marks in [R1235](R1235-an-inward-flat-end-on-the-oscillator-cap-gives-a-genuine-shape-change-for-one-closed-rotational-weld.md). At the four distinct planar centers $x_i$, choose smooth cutoffs which are one near $x_i$ and supported in their respective disks. On each disk replace the plane by the stationary graph
$$
 h_i(x)=\chi_i(x)\left(c_i+d_i|x-x_i|^{2+\alpha_i}\right),
 \qquad d_i\ne0,\quad 0<\alpha_i<1,
 \tag{24}
$$
where the four $\alpha_i$ are distinct. The first three centers are noncollinear; put $c_1=c_2=c_3=0$, and take $c_4\ne0$. Their four world points are affinely independent. All coefficients can be made arbitrarily small with these properties, since the cutoffs and their positive support radii have already been fixed. Each graph is $C^2$, is smooth away from its center, and returns identically to the original plane on an open collar. Its entire $C^2$ norm tends to zero with its coefficients.

Let $b=\|\mathrm{II}\|_g$ on an image. Near the $i$-th center the cutoff is one, the tangent is horizontal, and the two leading Hessian eigenvalues of the radial power in (24) are nonzero multiples of $|x-x_i|^{\alpha_i}$. Hence
$$
 b(x_i)=0,\qquad
 c'_i|x-x_i|^{\alpha_i}\le b(x)\le C'_i|x-x_i|^{\alpha_i}
 \tag{25}
$$
on a sufficiently small neighborhood, for positive constants $c'_i,C'_i$. Intrinsic and planar distances there are comparable. The pointwise Hölder exponent of $b$, restricted to exponents at most one, is exactly $\alpha_i$. At every other point the surface is locally $C^{2,1}$, and $b$ is locally Lipschitz. The donor and its flat extensions are smooth; taking the norm of a smooth second-form tensor remains Lipschitz even where the tensor vanishes.

Consequently every ambient Euclidean congruence between two phase images must take the mark of exponent $\alpha_i$ to that same mark. All four points are stationary. An affine isometry fixing four affinely independent points is the identity, without an orientation assumption. This treats all of $E(3)$.

It remains to show that the phase images are actually different as sets. Let $n_\zeta$ be the upward unit normal of the inner planar disk. By (6), it has a nonzero horizontal component and a positive vertical component. Equation (13) gives
$$
 n_{\zeta,\phi}=Q_\phi n_\zeta .
 \tag{26}
$$
For $0<\phi\le\pi$, these normals are neither equal nor opposite to $n_\zeta$, so the two inner disk planes are different.

One must also rule out a replacement of that local patch by another part of the closed surface. For the fixed radial reference graft, choose a small ball about the center of its inner disk whose closure misses the image of the complement of a larger central subdisk. Such a ball exists by injectivity and compact separation; the inner radius is the already fixed positive $r_-$. Choose its radius smaller than a fixed fraction of $r_-$. Reduce $|\zeta|$ once, after all radii and the reference slope have been fixed, so that the uniform $C^0$ bound in (15) preserves this separation and so that each moved inner disk covers a nonempty planar neighborhood in this ball. This last assertion also follows directly from its rigid disk radius, its small center displacement and its small tilt. Only the genuine inner disk enters the ball at any phase.

Thus the intersections of the whole initial and phase images with this ball are open pieces of the two different planes in (26). They cannot be equal. Every proposed congruence was already forced to be the identity, so no congruence exists.

For completeness, positivity of the quotient Hausdorff distance follows as well. If a sequence of Euclidean alignments made that distance tend to zero, their translations would be bounded because both nonempty images are compact. A subsequence of their orthogonal parts and translations would converge. Continuity of the Hausdorff distance would then give an actual congruence, which has just been excluded. This proves $\delta_E(F_0,F_t)>0$ for every $0<t\le1$.

The marks are stationary and affect the common metric only in the initial design. Their induced metrics are at least $C^{1,1}$: near a center the graph gradient vanishes like $|x-x_i|^{1+\alpha_i}$, and the correction $dh_i\otimes dh_i$ has bounded second derivatives. Everywhere else the glued metric is smooth. In particular there is one positive definite tensor on the complete sphere, with no time-dependent reassignment of the marked region.

## 6. Selection of all parameters and the remaining macroscopic question

Choose the recipient and the protected enlarged spindle disk first. Choose the active planar subdisk, the four stationary mark disks, their cutoffs and their centers. Fix a total $C^2$ tolerance smaller than the prescribed $\epsilon$ and the normal-product threshold of §4. Choose the physical donor radius $\lambda$ to fit. Choose its slope $\nu>0$ so that (9) uses only a fixed fraction of that tolerance and (4) remains nonzero. Fix this input. Choose the four mark coefficients nonzero but small enough for their assigned fraction of the same tolerance. Finally use R1025 for this fixed input and choose one sufficiently small nonzero $\zeta$ so that (6), (15), and the central-disk separation in §5 all hold. Take strict inequalities throughout, and freeze the result before setting $\phi=\pi t$.

All these are finite geometric choices followed by a genuine local existence theorem. There is no mesh, numerical replay, finite-angle sample, or small residual being substituted for (11), (12), or the complete normal product. The nonlinear radius is positive for the particular input, but is not asserted to be uniform over a sequence of increasingly narrow grafts.

The connection with [R1236](R1236-a-thick-closed-oscillator-sphere-with-a-prescribed-finite-waist-and-a-true-positive-radius-shape-changing-branch.md) is the use of an actual flat endpoint and a compact normal-product neighborhood to keep a whole small movie thick. The new conclusion here places that exact kind of local flexibility on the same closed object as the finite disk (16), with the much smaller diameter and the complete tube supplied by R1243. The annulus used for the transplant is R1025 because its outer collar is genuinely fixed.

For the present motion the macro disk and its five special labels stay fixed. The comparison construction of R1243 moved those labels through a quarter of the intrinsic polar angle; that different motion yielded its lower bound $>.525$. That displacement cannot be assigned to (10). Indeed the identity registration and the uniform $C^0$ closeness to $X$ give
$$
 \delta_{\rm mat}(F_0,F_1)
 \le \sup_p|F_1(p)-F_0(p)|
 <2\epsilon.
 \tag{27}
$$
The common metric constructed here is radial on the small donor disk, not on the complete shoulder around the macro spindle. If the unaltered spherical longitude circuits of the first R1243 recipient are retained, its stated continuation obstruction to the prescribed oblique clock also remains. The small rear-strip modification of R1243 can be made, in a disjoint region and within the same strict normal-map neighborhood, to remove that particular circuit obstruction; doing so does not construct a global clock.

Similarly, [R1250](R1250-a-real-embedded-rim-pays-the-complete-order-four-euclidean-holonomy.md) applies once an actual complete rim satisfies both required function parities. No such macro rim return is produced by the local replacement (10). A future whole shoulder and material clock can use this graft as a separate source of genuine shape change only after their actual interface permits the graft. The result proved here is the existence of a thick closed surface containing the exact finite macro core and admitting a true, arbitrarily small, noncongruent isometric branch for one fixed metric.

## Source identities

The complete repository texts used above were read as whole small files at main snapshot $\texttt{c97dbdc52301ed7e16c4cac7212f2136cf35951a}$. The references are to their full arguments, not to titles alone.

| Result | Bytes | Git blob |
|---|---:|---|
| R1021 | 29988 | $\texttt{67e399d64a36fc510da32eb0441ddb80e00d6405}$ |
| R1025 | 39115 | $\texttt{05b9ee6e3b65c6f1bd3fa4c07a8de9fc36631ac6}$ |
| R1235 | 31002 | $\texttt{16007abdf44cbc63daf2446c73b81a2e13782c9f}$ |
| R1236 | 26063 | $\texttt{a0997a0af7206a7c4c326eb694832d933169ca38}$ |
| R1243 | 21370 | $\texttt{7716e0c308beab3cb3b97b9f2ef9a519f835ebac}$ |
| R1250 | 8037 | $\texttt{2f007bb354bd1ced3c5ff27c4409ebd3acf593e7}$ |

The primary citation numbers in §1 were checked against the complete original source files $\texttt{02-geometry.tex}$, $\texttt{10-endpoint-and-sphere.tex}$, and the common theorem counter in $\texttt{preamble.tex}$, using the publisher's file inventory first. No large PDF, image, or scientific output was read or executed for this result.
