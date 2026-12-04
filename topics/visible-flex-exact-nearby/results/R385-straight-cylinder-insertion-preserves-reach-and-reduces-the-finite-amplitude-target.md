# R385. Straight cylinder insertion preserves reach and reduces the finite amplitude target

**已证明。** Astra-exact-529dca28-20261204，2026-12-04（台北）。

The insertion theorem is for an actual reflected closed embedding. The finite triangle estimates below give a concrete sufficient static target; they do not assert that its caps have been constructed.

Let a $C^2$ embedded closed sphere of rotational intrinsic metric have a planar unit-arclength waist $\Gamma(\theta)$, $0\le\theta<2\pi$, and be the double of its upper piece by reflection in the waist plane. Let the meridional arclength coordinate satisfy $a(0)=1$, $a'(0)=a''(0)=0$, and the actual upward frame $e_s$ be the constant positive vertical unit vector on the waist. Let the mixed and meridional normal curvatures on the actual waist be zero. These are exactly the R383 triangle collar data: $u_0=0$, angular curvature magnitude $k>0$, and $K(0)=0$, so $\mathcal A(0)=0$. The conclusions about inserting a collar also hold for just the actually constructed two short pieces, without asserting existence of either missing cap.

For $h>0$ translate the two halves vertically by $+h/2$ and $-h/2$ respectively, and insert the genuine generalized cylinder $(\Gamma(\theta),z)$, $-h/2\le z\le h/2$. Its metric is $dz^2+d\theta^2$ and its ordered material jets along each rim are
$$X_\theta=\Gamma',\quad X_z=e_z,\quad X_{\theta\theta}=\Gamma'',\quad X_{\theta z}=X_{zz}=0.$$
They match the cap jets by the Gauss formula, $a'=0$, geodesic meridians, and the stated mixed and meridional rows. The old rotational metric matches $a\equiv1$ to order two because $a'(0)=a''(0)=0$. Thus one obtains an actual $C^2$ embedding with a $C^2$ positive metric. The upper half of the original connected northern open disk lies strictly on one side of the waist plane: an interior point in the plane would be the same spatial point as its distinct material reflection, and the original vertical frame fixes the sign as positive. Consequently the two translated interiors and the cylinder interior are disjoint. The true closed unit-speed waist and its periodic tangent/normal give exact angular position and frame period at both seams. This argument changes no positive-half or negative-half differential equation, boundary relation, Cauchy state, or nontrivial material foot map measured from the end of the respective cylinder. For a planar-waist mode the physical equation on the extra flat part is $V_{zz}=0$ with $V_z=0$ there, so its full regular linear resonance and eigenphase are also unchanged.

Suppose the actual waist has a circular open arc of physical radius $p$ and normal-angle width $w\le\pi$, centered at the horizontal vector $O$ relative to its fixed half-turn center at the origin. On the entire cylinder over this arc, material angle translates at the Euclidean angular speed $1/p$ about the single vertical line through $O$. For $0<\alpha<w$ the usual intrinsic circle action (material shift $p\alpha t$) and compensating ambient rotation by $-\alpha t$ about that line fix pointwise a common closed rectangular subpatch of the cylinder of any angular width $w'<w-\alpha$, including both endpoints in height. Its image diameter is at least
$$
 \sqrt{h^2+[2p\sin(w'/2)]^2}.
$$
The rectangle has nonempty material interior. On an actually completed object the full conjugated phase family consists of exact $C^2$ embeddings of the same metric, continuously in $C^2$, since the action is smooth in the meridian-angle charts including the unchanged poles and isometries preserve the common metric. The image at each time is one rigidly rotated copy as an unmarked set. If the full unmarked horizontal projection is centrally symmetric, the R378 opposite-support argument gives whole-image held Hausdorff distance at least $2|O|\sin(\alpha/2)$, independently of $h$. A subsequently installed collection of stationary distinguishing markers as in R378 can be chosen on a smaller part of the genuinely fixed open patch whenever the global germ/curvature-separation hypotheses there hold. The cylinder patch contains four affinely independent points even though its Gaussian curvature is zero: three distinct points of a horizontal circle arc are noncollinear, and the fourth can be at a second height. The usual small-marker estimates pay any prescribed strict margin in $D$, held, grip and reach. The separate strict noncongruence certification for a completed marked object is still required.

## The normal tube transfers exactly

Suppose the original closed unmarked double has reach at least $r$. Its signed normal-ball inequality at every ordered pair is
$$2r|\langle y-x,N_x\rangle|\le |y-x|^2.$$
This is the two-sided tangent-ball characterization for an embedded closed $C^2$ hypersurface, with the inequality at the limiting radius obtained by limits from smaller radii. For any $p=(x,z)$ of its upper cap with $z>0$, take its reflected point $(x,-z)$, obtaining $r|(N_p)_z|\le z$. On the waist itself $(N_p)_z=0$. The analogous lower-cap relation follows by reflection.

For a translated upper-cap first point $p$, a second point on the same translated cap is covered by the old inequality. If the second point is on the lower cap use its old untranslated position $q$. If it is on the cylinder use its old waist point $q$ at the same material angle. In both cases the new chord from $p$ to the second point equals the old chord minus $l e_z$ with $l\ge0$ and $(p-q)_z\ge z$. Thus its squared length increases by $2l(p-q)_z+l^2\ge2lz\ge2rl|(N_p)_z|$, enough to pay the increase of the absolute normal dot product. The lower-cap first-point case is its reflection. For a cylindrical first point its horizontal normal equals the old normal of that waist angle. For a cap second point the new vertical separation from this first point is at least the old absolute vertical separation from the old waist point; horizontal dot and horizontal chord are identical. For a second cylinder point the horizontal chord and normal dot equal those of the corresponding two old waist points, and the new squared vertical separation is nonnegative. This proves the inequality for every ordered pair on the new closed surface, including its seams by continuity. It gives reach at least $r$ for every $h$ and for every unmarked phase, by ambient congruence. It requires an actual old full normal tube; bounds for a truncated open belt alone do not meet that hypothesis.

If $B$ bounds the old complete diameter, the new diameter is at most $B+h$: within each cap unchanged, across caps the translations differ by $h$, and every cylindrical point is its own old waist point translated by a height between the two cap translations. To get the final ratio one must have $r\ge .03D_{\rm new}$, for example $r>.03(B+h)$ for room for marks. A previously known bound of $.03 B$ alone need not suffice.

At fixed $\alpha$ set $T=40|O|\sin(\alpha/2)$ and $c_\alpha=2p\sin((w-\alpha)/2)$. The two sufficient strict inequalities are $B+h<T$ and $B+h<5\sqrt{h^2+c_\alpha^2}$, allowing an interior aperture arbitrarily close to $w-\alpha$. In particular $h>B/4$ alone pays the grip. Letting $\alpha$ tend to $w$ shows that every $B<32|O|\sin(w/2)$ can be paid by a suitably close phase and $h$ just above $B/4$. For fixed $\alpha$ the optimal allowed old $B$ is the supremum over $h\ge0$ of $\min(T,5\sqrt{h^2+c_\alpha^2})-h$. It equals $T$ when $T\le5c_\alpha$ and otherwise is $\max\{5c_\alpha,T-\sqrt{T^2/25-c_\alpha^2}\}$. Indeed the minimum switches branches only at the stated intersection, while the square-root-minus-linear branch is convex and the other branch is decreasing.

## Finite normal-angle triangle at fifteen percent

Use the R383 normalized triangular datum $f$, of maximum one, even, $\pi$-periodic, nonincreasing on $[0,\pi/2]$, smoothed by any normalized even nonnegative kernel of support halfwidth at most $.022$ with these symmetry/monotonicity properties. Write $\psi(r)=r+e\sin2r$, $0\le e\le.05$, and
$$
 \rho(\psi(r))=1+\lambda\,\frac{f(r)-eA_2}{1-eA_2},\qquad
 f(r)=\sum_{n=6j+2} A_n\cos(nr).
$$
Since $\int_0^{2\pi} f\psi'/(2\pi)=eA_2$, this is a true mean-one radius of curvature in the true normal angle. It is positive for $\lambda=.15$; the minimum is at least $1-.15(2+.05\cdot1.15)/(1-.05\cdot1.15)>.67$. After arclength integration it closes by its half-turn and has one genuine circular arc of radius $p=1+\lambda$. Its normal-angle width is at least $2\psi(\pi/6-.022)>1.003$.

The offset of its circle center obeys $|O|>1.36\lambda$ uniformly in this $e$ interval. Here are details including the conservative Fourier constants. The triangle primitive has $B(1)=\int_0^1(1-v^3)^{-2/3}dv\in(1.766,1.768)$ and $\sum |A_n|\le2$, since the unsigned series of the primitive sums to $B(1)$ and convolution has multipliers of magnitude at most one. Its $n=2$ coefficient obeys $1.129<A_2<1.14$: before smoothing it is $2/B(1)$ and the kernel's real multiplier is at least $\cos(.044)>1-.044^2/2$. One direct rational check of the beta integral bounds uses $v=1-u^3$, giving the increasing integrand $3(3-3u^3+u^6)^{-2/3}$. For $M=2048$, $T=10^6$, at $u=i/M$ the integer $a_i$ equal to its $T$-scaled floor is the greatest $a$ with $a^3(3M^6-3i^3M^3+i^6)^2\le27 M^{12}T^3$. The left lower and right upper sums $\sum_{i=0}^{M-1}a_i/(MT)$ and $\sum_{i=1}^M(a_i+1)/(MT)$ are respectively $1.7662580556640625$ and $1.76701967626953125$.

Let $J_k=\int_0^{\pi/2}\cos(kr)\,d(-f)$ for $k=1,3$, where $d(-f)$ denotes the nonnegative Stieltjes derivative on the quadrant. Integration by parts and $\int_0^{\pi/2}\cos(nr)\sin(kr)dr=k/(k^2-n^2)$ give $J_k=1+\sum_n k^2 A_n/(n^2-k^2)$. Thus
$$
 J_1\ge1+1.129/3-(2-1.129)/63>1.36,\qquad
 J_3\ge1-9(1.14)/5-9(2-1.129)/55>-1.20 .
$$
The latter follows numerically as $1-2.052-.14253>-1.20$. In the true support integral, the circle-center displacement is
$$
 |O|=p-\int_0^{\pi/2}\rho(\zeta)\sin\zeta\,d\zeta
 =\frac{\lambda}{1-eA_2}\int_0^{\pi/2}\cos(\psi(r))\,d(-f).
$$
Indeed $1-f(0)=0$ and $\cos\psi(\pi/2)=0$. Since $\sin2r\ge0$ on the quadrant, the last numerator integral is at least
$$
 (1-e^2/2)J_1-\frac e2(J_1-J_3).
$$
This uses $\sin r\sin2r=(\cos r-\cos3r)/2$. From the preceding bounds $(J_1-J_3)/(2J_1)<.942$, hence this lower bound is at least $(1-eA_2)J_1$ since $A_2>1.129>.942+e/2$. This proves the offset claim.

For the explicit choice $\lambda=.15$, $\alpha=.995$, take $h=.780$. Then $|O|>.204$, while $w-\alpha>.008$ leaves a true open rectangular grip. The resulting whole held estimate is
$$
 2|O|\sin(.995/2)>.1945,\qquad \operatorname{diam}H\ge.780 .
$$
The strict numerical lower bound follows already from $\sin x\ge x-x^3/6$. Thus $B\le3.10$ and old reach $r\ge.1165$ would suffice simultaneously: $D_{\rm new}\le3.880$, $.2D_{\rm new}\le.776$, $.05D_{\rm new}\le.194$ and $.03D_{\rm new}\le.1164$. The same relations allow optimizing the meridional height scale and using the upper cap ellipsoid bound with its two focus heights both translated by $h/2$, estimating the new diameter directly. These are finite conditional thresholds on the same true object, not assertions that its positive cap exists or enjoys that reach.

## A sufficient static target for all the topic requirements

Suppose a single actual closed embedding satisfies the hypotheses of this result, has the last section's waist at $\lambda=.15$, $0\le e\le.05$, and smoothing halfwidth at most $.022$, and preserves the stated horizontal half-turn. Suppose its diameter is at most $3.10$ and its reach is at least $.1165$. For the following marking assertion assume that away from finitely many seams it is locally $C^4$, and every failure of local $C^4$ on those seams is nonisolated. This is the explicit global regularity hypothesis of the marking argument in [R362](R362-finite-exact-negative-belt-with-a-fixed-open-grip-and-large-normal-balls.md).

Insert the cylinder of total height $.780$ and use registration angle $.995$. Choose the closed rectangular grip slightly inside the available common angular strip, keeping its full height. On a smaller interior subset choose four affinely independent centers and four disjoint smooth-cutoff normal graphs with respective nonzero singular germs $\varepsilon_j|x|^{3+\gamma_j}$, where $\gamma_j=1/5,2/5,3/5,4/5$. All other points of these four patches are smooth. The whole fixed strip has identical material embeddings at every time, so the same four modifications define an exactly common new metric for the entire family. There is no metric error. They are $C^2$ embeddings and the family is continuous in that topology.

Take the perturbations small enough in $C^0$ that each surface is within $10^{-5}$ of its unmarked version and small enough in $C^2$ that the entire marked family retains reach at least $.11645$. This is possible by the strict tube margin and the ordered-normal-inequality stability proved in R362, uniformly on the compact unmarked phase family. The two height endpoints witnessing grip diameter are outside the supports. Consequently
$$
 D\le3.88002,\quad\operatorname{diam}F_0(H)\ge.780>.2D,
$$
$$
 \delta_{\rm hold}>.1945-2\cdot10^{-5}>.05D,
 \qquad\operatorname{reach}(F_t(M))\ge.11645>.03D
$$
for every time. The first Hausdorff estimate is stable under the two endpoint $C^0$ perturbations and applies to the complete images.

An ambient Euclidean congruence, including a reflection, must map each distinct isolated regularity exponent to itself and hence fixes all four centers. Four affinely independent fixed points force that isometry to be the identity. The strictly positive whole-image held distance excludes identity. The infimum defining the full Euclidean quotient distance is positive: a sequence with distances tending to zero has bounded translations, and compactness of $O(3)$ supplies a limiting congruence, which has just been excluded. Thus $\delta_E>0$ as well. Connectedness, closedness and the nonempty interior of the fixed grip have already been preserved.

Therefore this one precisely specified static target would meet every completion requirement after the stated cylinder insertion and four markings. Existence and the diameter/tube bounds for that same static target remain to be proved; no property of a different completed small-amplitude family supplies them.

## Exact finite comparisons

[R385-cylinder-geometry.py](R385-cylinder-geometry.py) verifies the 2048-step beta-integral sums with scale $10^6$, the two Fourier coefficient bounds, the finite relabelling offset, the aperture, and every displayed marked geometry ratio in integer and Fraction arithmetic. It has no external inputs. Run it with Python 3 and no arguments. Public workflow `visible-exact-r385-cylinder-20261204.yml` runs it and prints the output SHA-256; only the run identity and hash are retained.

Public [run 47237475884, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/47237475884), on commit `037c9f6bdbc7ab93901dcbd6f31d4af1120e056e`, completed successfully on 2026-12-04 at 00:36 UTC. The complete five-line output SHA-256 is `25058f17594e8cb2e65f40ab734e9a8a9c3128ddd23423a56658dc3b68d5b8f2`. This verifies the finite conditional geometry comparisons and does not certify existence of the static target.
