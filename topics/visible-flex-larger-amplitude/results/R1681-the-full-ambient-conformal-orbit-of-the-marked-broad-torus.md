# Whole-stroke harmonic area tests for the ambient conformal orbit of the broad torus

**Status: the orbit criteria, the three-moment existence result and the tube transformation are proved.** The physical scope is the common marked conformal class of [R1640](R1640-one-marked-conformal-class-for-the-whole-broad-torus-motion.md) with its two-sided tube from [R1644](R1644-the-entire-marked-conformal-broad-torus-has-the-required-normal-tube.md). The [four original full-stroke calculations](../notes/2026-12-10-r1681-ambient-conformal-orbit-trials.md) compare the actual physical first forms and both normal signs. The three-moment existence proof gives positive uniform reach but supplies no tenth-diameter lower bound after an unrestricted inversion.

## Full common metric in the ambient conformal orbit

Register the two harmonic periods at each time by a continuous family of translations of the flat marked torus, as in [R1668](R1668-spherical-patches-and-harmonic-area-moments-on-the-full-marked-torus.md). In these common coordinates $\xi$, let $X_h(\xi)$ be the physical position and let $\gamma_h\,d\xi$ be its actual area measure. Thus the first form is $\gamma_h E^{-1}$ for a single determinant-one matrix $E$. The following statement permits changing the initial physical embedding as well as every later one.

There are ambient Möbius changes and positive similarities giving one complete first form if and only if there is a single positive function $q$ with representations at every time
$$
q(\xi)=\frac{a_h+b_h\cdot X_h(\xi)+c_h|X_h(\xi)|^2}{\sqrt{\gamma_h(\xi)}},
\qquad a_h,c_h\ge0,\quad |b_h|^2=4a_hc_h.
$$
The numerator must be strictly positive on the physical torus. The resulting exact metric is $q^{-2}E^{-1}$. One may seek any continuous choice of the two harmonic translations before this test. Every exact isometry preserving the oriented marking is represented in this way by the uniqueness of its harmonic period forms.

Indeed, after a rigid translation, set
$$
d_b(x)=1-2b\cdot x+|b|^2|x|^2,\qquad
K_b(x)=\frac{x-|x|^2b}{d_b(x)} .
$$
Translations, rotations, uniform scales and a single inversion about a finite pole generate exactly these possible length factors, up to a positive constant. Equivalently, $K_b$ is inversion in the unit sphere followed by translation by $-b$ and then a second inversion. Its length factor is $1/d_b$, including the removable formula at $x=0$. Inversion about a pole $o$ has factor $|x-o|^{-2}$. A similarity has a constant factor. These are all cases because a Möbius map sending infinity to infinity is a similarity. Their inverse area half-densities are the stated null quadratics divided by $\sqrt{\gamma_h}$.

For the converse, choose one fixed material anchor and write $x=X_h-X_h(\xi_*)$. In this origin the new constant coefficient $\tilde a_h=q(\xi_*)\sqrt{\gamma_h(\xi_*)}$ is positive. The null condition gives the complete numerator as $\tilde a_h d_{u_h}(x)$, where $u_h=-\tilde b_h/(2\tilde a_h)$. Applying $K_{u_h}$ and scaling by $1/\tilde a_h$ gives the claimed metric. The five functions $1,X_h^1,X_h^2,X_h^3,|X_h|^2$ are linearly independent. A dependence would put the entire embedded closed torus in a plane or in a sphere. In either case the embedding has open image in that two-manifold by local invertibility. Compactness excludes the plane, and a compact open image in the sphere would equal the sphere. Hence the coefficients are uniquely recovered by a nonsingular five-dimensional Gram system. They inherit the time regularity of $X_h,\gamma_h$. The pole remains disjoint from the surface by positivity and compactness. This gives a strongly spatially $C^2$ movie when the physical maps and harmonic registrations have this regularity.

There is an equivalent flat light-cone formulation. Give $\mathbb R^{4,1}$ its Minkowski product, with the last coordinate timelike, and put
$$
L_h=\gamma_h^{-1/2}\left(X_h,\tfrac12(|X_h|^2-1),\tfrac12(|X_h|^2+1)\right).
$$
Then $\langle L_h,L_h\rangle=\langle L_h,dL_h\rangle=0$ and $\langle dL_h,dL_h\rangle=E^{-1}$. A Euclidean common physical realization within these conformal orbits therefore asks for one shared positive pairing $q$ with a possibly different constant null covector on each of these actual flat lifts.

## An all-translation diagnostic and its quantitative meaning

Write $V_h$ for the span of those five functions divided by $\sqrt{\gamma_h}$. For two times, whiten the two five-column systems using their individual $L^2(d\xi)$ Gram matrices. Let $\nu$ be the supremum over all allowed torus translations of the largest singular value of the resulting matrix of cross inner products. There are only 25 periodic cross correlations. The formula applies as well to a fixed translation with any positive finite observation measure, provided the two observation Grams are nonsingular. Ten independent rows of the concatenated columns rule out equality at that translation. A bound $\nu<1$ for the full continuous translation torus excludes exact equality even before imposing the null condition. A maximum over finitely many observed translations does not certify a bound on the supremum.

Suppose that at one allowed registration two conformally changed representatives have actual pointwise area ratio between $1-e$ and $1+e$ for $0\le e<1$. For their positive inverse area half-densities $q_0,q_1$, the ratio $t=q_1/q_0$ lies between positive $m,M$ with $M/m\le\sqrt{(1+e)/(1-e)}$. With probability measure proportional to $q_0^2 d\xi$, their uncentered correlation is $\mathbb E t/\sqrt{\mathbb E t^2}$. Integrating $(M-t)(t-m)\ge0$ and minimizing over $\mathbb E t\in[m,M]$ gives correlation at least $2\sqrt{mM}/(m+M)$. Thus
$$
 e\ \ge\ \frac{2\sqrt{1-\nu^2}}{2-\nu^2}.
$$
The same derivation at a fixed finite observation measure gives a lower bound for physical error at that registration. The next estimate supplies the harmonic comparison for a general small-distortion diffeomorphism.

## Any alternative material registration at a prescribed tolerance

The finite column spaces also control other diffeomorphisms, including those that preserve an approximate metric without preserving its harmonic coordinates exactly. Write $G=E^{-1}$ and normalize its area on the unit marked torus to one. Measure flat operator, Lipschitz and Hilbert–Schmidt norms using $G$. Suppose an arbitrary torus diffeomorphism $\psi$ has Gram operator error at most $e<1$ between $q_0^{-2}G$ and $\psi^*(q_1^{-2}G)$. Let
$
 K=\sqrt{(1+e)/(1-e)},\qquad
 \beta=\sqrt{K+K^{-1}-2}.
$
In a lifted flat coordinate write $\psi(\xi)=A\xi+a+v(\xi)$ with $A\in GL(2,\mathbb Z)$, $v$ periodic and of mean zero. Its two flat singular values have ratio at most $K$. The degree formula gives $\int|\det D\psi|=1$, hence
$
 \int |D\psi|_{\rm HS}^2\le K+K^{-1},\qquad
 |A|_{\rm HS}^2\le K+K^{-1}.
$
Only finitely many lattice matrices qualify, including negative determinant if allowed. Since $|\det A|=1$, $|A|_{\rm HS}^2\ge2$. Subtracting the constant part of the derivative now gives $\|Dv\|_2\le\beta$. If $U$ is the orthogonal part of the flat polar decomposition of $A$, its inner product with $A$ equals the sum of the two singular values, at least two. Integration therefore gives $\|D\psi-U\|_2\le\beta$ as well. A flat Poincaré constant $C_P$ gives $\|v\|_2\le C_P\beta$. For the specified period lattice one may take $C_P=\sqrt{\lambda_{\max}(G)}/(2\pi)$ in the given integer coordinate basis.

Let
$
 B_0=\sup_{f\in V_0,\ \|f\|_2=1}\|f\|_\infty,\qquad
 L_1=\sup_{f\in V_1,\ \|f\|_2=1}{\rm Lip}_G(f).
$
Both constants are finite. If the five columns have been whitened, $B_0$ is the supremum of the Euclidean norm of their row vector and $L_1$ is the supremum of the corresponding flat derivative operator norm. These constants use the **original** physical representatives and are uniform over the allowed inversion poles and scales.

Set $t=|D\psi|_{\rm HS}/\sqrt2$. The Gram inequalities imply $\sqrt{1-e}\,q_1(\psi)/q_0\le t\le\sqrt{1+e}\,q_1(\psi)/q_0$. The bound $|t-1|\le |D\psi-U|_{\rm HS}/\sqrt2$ and the $L^\infty$ estimate on $q_0$ imply
$
 \|q_1(\psi)-q_0\|_2\le b\|q_0\|_2,\qquad
 b=\frac{1+B_0\beta/\sqrt2}{\sqrt{1-e}}-1 .
$
Replacing $\psi$ by $A\xi+a$ in $q_1$ adds at most $\ell\|q_1\|_2$, where $\ell=C_P L_1\beta$. Let $\nu$ now include supremum over the finite admissible $A$ as well as $a$. If $b,\ell<1$, the necessary inequality becomes
$
 \nu\ \ge\ \sqrt{(1-b^2)(1-\ell^2)}-b\ell .
$
Indeed the squared distance between $q_0$ and $q_1(A\xi+a)$ is at least $M_0^2+M_1^2-2\nu M_0M_1$, where $M_i=\|q_i\|_2$. The established bound on the same distance is $bM_0+\ell M_1$. Minimizing over the positive ratio $M_1/M_0$ gives the displayed inequality. Three component errors of magnitude at most one ppm in a material orthonormal basis imply $e\le2\times10^{-6}$. A fully directed exclusion using this criterion requires upper bounds on all the continuum correlation maxima and on the level constants for the true five functions.

There is a quadratic grid extension using only first derivatives of the five true columns. Write $f,g$ for the whitened columns after a chosen lattice change, and $C(a)=\int f(\xi)g(\xi+a)^T\,d\xi$. Integration by parts transfers a derivative and yields $\partial_j^2 C(a)=-\int \partial_j f(\xi)\partial_j g(\xi+a)^T d\xi$. Its operator norm is bounded by $M_j=\sqrt{\lambda_{\max}(\int \partial_j f\,\partial_j f^T)\lambda_{\max}(\int \partial_j g\,\partial_j g^T)}$. Periodic $H^1$ columns suffice by approximation. Bilinear interpolation on a rectangular phase grid of spacings $s_1,s_2$ therefore gives
$
 \sup_a\|C(a)\|_{\rm op}\le
 \max_{\text{grid}}\|C(a)\|_{\rm op}+(M_1s_1^2+M_2s_2^2)/8 .
$
Indeed, interpolate along each coordinate in succession using the scalar second-derivative bound on unit left and right test vectors. At every point the interpolant is a convex combination of four grid matrices. Actual verified column and quadrature enclosures remain necessary before using this bound as a directed statement.

## A fixed physical mother and a material circle

Absorb the initial conformal change into the source $X$. Suppose this one fixed physical torus is allowed all ambient Möbius changes, while its registered material coordinate moves along a fixed one-parameter **circle** of harmonic translations. Suppose this produces exact equal first forms during a nonconstant interval of circle parameters. All resulting images are Euclidean congruent. If the original inverse half-density is nonconstant along that circle, the material placements themselves differ only by Euclidean rigid motions.

Choose primitive flat coordinates $(s,v)$ so that the translations are $s\mapsto s+t$ with period $2\pi$ in $s$. The flat metric in these coordinates is a fixed positive matrix. Use the canonical lift $L$ from above and choose the original infinity covector so that its positive pairing with $L$ is the original inverse area half-density $q$. The full-metric criterion puts $q(s-t,v)$ in the five-dimensional space of constant pairings with $L(s,v)$ for an interval of $t$. Coefficients are unique by the independence already proved. The translates on the open interval span a space $W$ of dimension at most five. Select a basis at interior parameters. All sufficiently short further shifts carry each basis function into $W$; the opposite shifts give invariance in both directions. Thus $W$ is invariant under the entire circle. On its real cyclic representation only a constant term and one cosine-sine plane per distinct frequency can occur, by Fourier integration on the circle. Its constant term is nonzero by positivity. The only possible ranks are one, three and five. The associated covector $n(t)$ obtained by the fixed injective coefficient map is a finite trigonometric polynomial. Its Minkowski square vanishes on the original interval and hence on the entire circle. It never vanishes because its pairing is positive. Normalize signs so it lies in a single future null cone. Rank one makes the denominator independent of $t$, giving the same physical image up to a similarity, whose scale is fixed by the first form.

In rank three write $n(t)=u+p\cos mt+z\sin mt$. The null identity gives $u\perp p,z$, $p\perp z$ and $|p|^2=|z|^2=-\langle u,u\rangle>0$ in the Minkowski product. The three vectors are independent and Lorentz index is one. Thus their subspace is of signature $(2,1)$ and circle translation acts on it by a Lorentz rotation. Pairing the three covectors against $L(s+t,v)$ shows that the projection of $L$ onto this subspace rotates by the associated Lorentz action. The orthogonal remainder lies in a Euclidean plane. Its length is constant along each material circle by nullness. If this length vanished, $L$ would be null in that three-dimensional subspace. Some $n(t)$ would be parallel to it, contradicting its strictly positive pairing. Consequently the remainder is $R(v)(\cos\theta,\sin\theta)$. Its squared $s$-speed is constant along the circle, since $\langle L_s,L_s\rangle$ is constant and the first projection rotates isometrically. Hence on each circle $\theta_s$ is constant, including the zero-speed case. Periodicity gives integer winding and continuity in $v$ gives the same integer everywhere. The full $L$ therefore moves under a single Lorentz circle.

In rank five the pairing coefficients span the whole dual ambient space. Translation acts linearly on all five coordinates of $L$, determined by duality with the translating covectors. The distinct complex frequencies are $0,\pm m,\pm n$ with $0<m<n$. Write the vector Fourier coefficients of $L$ on a fixed circle as $U_j(v)$. From nullness, for every nonzero sum $b$ the weighted sum of $\langle U_i,U_j\rangle$ over $i+j=b$ is zero, with the ordinary multiplicity of the ordered pairs. Since $\langle L_s,L_s\rangle$ is constant, the sum with the additional factors $-ij$ vanishes too. For any nonzero $b$ there are at most two unordered pairs from these five indices with sum $b$. For positive sums the candidates are $m,n,2m,2n,m+n,n-m$; coincidences can occur for $n=2m$ or $3m$ and have multiplicity at most two. Two distinct pairs with the same sum have different products. Each individual pairing for $i+j\ne0$ therefore vanishes. There is a circle on which both positive frequencies have nonzero coefficient. Indeed each is active on a nonempty open subset of the transverse circle, since the five global components of $L$ are independent. These two subsets cover the transverse circle because $L_s$ never vanishes. Connectedness forces overlap. On such a circle the coefficients form a complex basis: the five simple character spaces of the proven circle action are one-dimensional, and $U_0$ is nonzero since it averages future null vectors. Their Minkowski pairings vanish except between opposite frequencies and on the constant component. The circle representation on the entire ambient space therefore preserves the Minkowski form.

In ranks three and five the full canonical lift now satisfies $L(s+t,v)=A_tL(s,v)$ for a Lorentz action $A_t$. The physical Möbius correction that restores the initial half-density has its new infinity covector pulled back by $A_t$ to the initial one, by independence of the five functions. Their composition fixes the infinity covector with its actual scale, hence is a Euclidean rigid motion. The rank-one alternative can still have material displacement by a genuine intrinsic isometry of the same image. This result concerns a single source image and this one-parameter group of material registrations. Changing the physical mother along the stroke, as in R1640, is allowed by the earlier whole-orbit criteria.

## Three complete physical moments with no smallness hypothesis

Let $\Phi:T^2\to\mathbb R^3$ be a smooth triple of observables. Suppose the radial map $(\Phi-y)/|\Phi-y|:T^2\to S^2$ has nonzero degree for $y$ in an open chamber $U$ in the complement of the image. For example, take the standard embedded torus
$$
\Phi(s,t)=((A+B\cos 2\pi s)\cos 2\pi t,\,
           (A+B\cos 2\pi s)\sin 2\pi t,\,
              B\sin 2\pi s),\qquad A>B>0.
$$
Every point of its bounded solid torus has degree of magnitude one. Composing with an integer torus covering multiplies this degree by the determinant.

For a pole $o$ off the physical image define
$$
 {\cal M}(h,o)=
 \frac{\int_{T^2}\Phi(\xi)\,|X_h(\xi)-o|^{-4}\gamma_h(\xi)\,d\xi}
      {\int_{T^2}|X_h(\xi)-o|^{-4}\gamma_h(\xi)\,d\xi}.
$$
This is the normalized area moment of the *inverted* physical torus in its same marked harmonic chart. It extends continuously from either complementary component to its material boundary by the value $\Phi(\xi)$; at infinity the extension is the original normalized moment. Here is the concentration estimate. Let $o_j\to X_h(p)$ and choose a closest surface point $p_j$. Its distance $\epsilon_j$ to the pole tends to zero and $p_j\to p$ since the surface is compactly embedded. A uniform local graph contains a material disk of area at least $c\epsilon_j^2$ whose world distance from $o_j$ is at most $C\epsilon_j$. The normalization denominator is at least $c'\epsilon_j^{-2}$. Outside each fixed neighborhood of $p$ the numerator weight is uniformly bounded in integral. Shrinking this neighborhood after taking the limit proves concentration, jointly in a compact strongly $C^2$ family. At infinity one may divide the weight by $|o|^{-4}$ before taking the limit.

On the closure of the bounded complementary component, the boundary degree of this extended map about $y$ has the magnitude of the degree of $\Phi$ above. Hence every state has a finite pole producing exactly $y$. There is a continuous movie covering both original endpoints with the same three moments for a dense full-measure subset of such $y$ if the joint moment map on the interior is $C^2$ including its time dependence. This regularity holds, for example, for a smooth family of physical positions in the marked harmonic coordinates. It is enough that the material positions and area and the harmonic tests in the material integral have two continuous time derivatives, since the interior pole dependence is smooth.

Indeed, the bounded complementary domains together make an oriented four-manifold with two time faces, using an ambient isotopy of the given smooth embedded torus family. Pick a common regular value for its interior and its two end faces by Sard's theorem. The preimage is a compact oriented one-manifold whose boundary lies only in the time faces. Compactness away from the physical side follows from the just proved boundary limits and $y\notin\Phi(T^2)$. The algebraic count of boundary points on the initial face has nonzero magnitude. An interval with both ends on that face contributes zero there, and circles have no boundary. At least one interval therefore joins the two different time faces. Traverse it from the initial to terminal face. The original time parameter can have turning points along this new path. Inverting at its continuously varying pole and rescaling to the new initial area gives a single movie with constant conformal class, area and the three selected harmonic moments. Its physical maps remain embedded, and have positive uniform reach by compactness and spatial $C^2$ continuity. Verifying a specified fractional reach and a marked macroscopic endpoint displacement for the selected poles requires additional estimates.

For a smooth physical application arbitrarily close to the certified broad motion, use the affine center-speed family before choosing the speed. Work in frames putting the finite quarter action into one constant orthogonal normal form; its fixed subspaces admit continuous orthonormal frames on the parameter interval. Extend in time and smooth the spatially $C^2$ positions in the material variables and time, approximating uniformly with those two spatial derivatives. Smooth the speed coefficient separately, so its first spatial jets converge as well. Averaging over the same finite action keeps its material symmetry and the approximation. The derivative of the harmonic energy with respect to speed stays strictly negative near its original compact root graph, by the differentiated coercive equation in R1668. A smooth nearby speed therefore restores one marked modulus at every time. Area normalization preserves this class. Embedding, the original strict tenth-diameter margin and the macroscopic endpoint witnesses persist by the near/far normal-chord and chart stability estimates in R1668. This gives a smooth broad source to which the complete three-moment path argument applies. On the literal continuous family, the statewise existence and full-metric and chord identities already apply without a time differentiability assumption.

For the differentiable finite-parameter calculation, when $d_b>0$ write $\mu_b$ for the probability measure proportional to $\gamma_h d_b^{-2} d\xi$. Since $\nabla_b\log d_b=-2K_b(X_h)$,
$$
 D_b\mathbb E_{\mu_b}\Phi=4\,\operatorname{Cov}_{\mu_b}(\Phi,K_b(X_h)).
$$
This covariance is taken in the current inverted physical positions. A singular covariance at a symmetric pole does not exclude global realization by another pole.

## Exact quantitative transformation laws

Let an actual embedded initial representative have reach at least $r$, let $n$ denote either unit normal, and let all poles avoid the physical surface. For $x,y$ on the surface one has
$$
 |K_b(x)-K_b(y)|^2=\frac{|x-y|^2}{d_b(x)d_b(y)}.
$$
For the transformed whole surface,
$$
 \operatorname{reach}(K_b(X))\ \ge\
 \frac{r}{\displaystyle\sup_x\{d_b(x)+2r|(|b|^2x-b)\cdot n(x)|\}} .
$$
To see this, first use empty open tangent balls of radius $s<r$ at $x\pm s n$. Under inversion, the sphere bounding a ball of center $z$ and radius $s$ has image radius $s/\bigl|d_b(z)-s^2|b|^2\bigr|$ when its image is finite. Translation and the expression for $K_b$ give this directly by completing the square. At $z=x\pm sn$, its denominator is $|d_b(x)\pm2s(|b|^2x-b)\cdot n|$. If the pole was in the ball its image is the exterior of a sphere, containing empty tangent balls of arbitrarily large finite radii at the same contact. The separating plane when the pole was on the bounding sphere has the same property. Thus both sides of every image point admit empty tangent balls with the stated common lower radius using $s$. The two inequalities for empty tangent balls are exactly $2s'|(y'-x')\cdot n'|\le |y'-x'|^2$. Two nearest points at distance smaller than $s'$ contradict that inequality by expanding the squared distance from one to the other's normal center. Taking $s\uparrow r$ proves the bound. A final uniform scale multiplies all radii and all chord lengths by that scale.

The exact signed chord law is sharper for actual design. For distinct physical points let
$
 k(x,y)=2(y-x)\cdot n_x/|y-x|^2.
$
Use the normal transported by the orthogonal part of the conformal differential, adjusting the orientation convention for any final reflection. For ambient factor $1/Q$ with a positive null quadratic as above,
$
 k'(x',y')=Q(x)k(x,y)+\nabla Q(x)\cdot n_x,\qquad
 |x'-y'|^2=|x-y|^2/[Q(x)Q(y)] .
$
For a unit inversion about $o$, put $z=x-o,w=y-o$. Its orthogonal differential part is the reflection $I-2zz^T/|z|^2$. Apply it to the vector $w/|w|^2-z/|z|^2$ and divide by $|w-z|^2/(|w|^2|z|^2)$. The result equals $|z|^2(w-z)/|w-z|^2+z$. Dotting twice with $n_x$ gives the identity. Similarities give constant $Q$, and translation of the pole and final scaling give the general null quadratic. The reciprocal reach is $\sup_{x\ne y}|k(x,y)|$. In one direction the two empty tangent balls for every radius below reach give this inequality. Conversely the pair inequality excludes multiple nearest points inside that radius as above. Limiting pairs include each normal curvature. Thus at each first point it suffices to know the upper and lower signed chord curvatures of the source. Applying the affine formula to those two extrema gives the exact reciprocal transformed reach, including the global pairs. Replacing both extrema by $\pm1/r$ recovers the earlier bound.

In units with initial diameter at most one, every chord diameter test is the rotated second-order-cone inequality $Q_0(x)Q_0(y)\ge |x-y|^2$ with positive factors. Every tenth-unit reach test at time $h$ is the linear inequality $|Q_h(x)k(x,y)+\nabla Q_h(x)\cdot n_x|\le10$. The shared half-density constraints are linear in the coefficients at all times simultaneously. Relaxing $4a_hc_h=|b_h|^2$ to $4a_hc_h\ge |b_h|^2$ gives a convex necessary problem. The null condition must be restored for an actual Euclidean conformal correction. The associated ambient metric $Q^{-2}dx^2$ in the ambient coordinate patch has constant sectional curvature $4ac-|b|^2$. Indeed the conformal sectional curvature formula for a Euclidean-orthonormal pair $e,f$ gives $Q(D^2Q[e,e]+D^2Q[f,f])-|\nabla Q|^2=4cQ-|\nabla Q|^2$. The Euclidean chord formula applies on the zero-curvature boundary.

The conformal orbit and its classical conformal-area context appear in P. Li and S.-T. Yau, *A new conformal invariant and its applications to the Willmore conjecture and the first eigenvalue of compact surfaces*, Invent. Math. 69 (1982), 269–291, and F. Marques and A. Neves, *Min-max theory and the Willmore conjecture*, Annals of Mathematics 179 (2014), especially §2.3. The material half-density cone, degree argument for arbitrary registered triples, and full physical tube estimate above are the statements used here. [Li–Yau](https://math.jhu.edu/~js/Math748/li-yau.conformal.pdf) · [Marques–Neves](https://doi.org/10.4007/annals.2014.179.2.6)
