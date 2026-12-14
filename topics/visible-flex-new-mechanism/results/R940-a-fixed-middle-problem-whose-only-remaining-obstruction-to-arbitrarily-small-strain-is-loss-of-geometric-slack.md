# A fixed middle metric with a one-sided area condition and a geometric alternative

**Proved.** There exist a polynomial embedding $H:S^2\to\mathbb R^3$ with rational coefficients, a rational observation time $t_*\in(1/2,1)$ and a rational $b>0$ as follows. Fix $g=H^*e$ permanently, where $e$ is the Euclidean metric. Use polynomial positions on $S^2\times[0,1]$, with degrees bounded by $n$ in the ambient material variables and by $n$ in time. Require the reversed-time symmetry exchanging the first two axes in space and material, with no other symmetry required. Let $\lambda\ge\mu$ denote singular values relative to $g$, and $J=\lambda\mu$. The class consists of movies of embeddings with
$$
 \begin{gathered}
 X_{1/2}=H,\qquad J\ge1,\qquad
 E=\max_{p,t}(\lambda^2-1)\le .00032,\\
 D_0\le 2.98672,\qquad
 \min_t\operatorname{reach}(X_t)\ge .29872,\\
 \delta_{\rm mat}(X_0,X_{t_*})\ge .3001D_0,\qquad
 \delta_{\rm E}(X_0,X_{t_*})\ge b .                                  \tag{1}
 \end{gathered}
$$
In this class the **full two-sided relative metric error is exactly $E$**, since $\mu^2\ge 1/(1+E)\ge 1-E$. Also $.29872>.1(2.98672)$. The last four inequalities in (1) are called the geometric inequalities. There is a member with all four strict and $E<.00031$.

For all large $n$ the global minimum $e_n$ exists, is positive and decreases weakly to $e_*$. If **any** sequence approaching $e_*$ has the four geometric inequalities uniformly strict, then $e_*=0$. Equivalently, if $e_*>0$, the smallest of the four geometric margins tends to zero on **every** sequence approaching $e_*$. In particular every admissible individual polynomial with strict geometric inequalities can be strictly improved in some degree.

There is no assumption on a curvature modulus, on a modulus in time or on how close $J$ can be to one. The area condition is a constraint on the search and must be preserved by every competing movie. This distinguishes the conclusion from the [alternative allowing planar double compression](./R940-a-positive-floor-with-geometric-slack-forces-full-planar-lower-similarities-at-every-selected-scale.md). Existence of a sequence approaching the infimum with the required geometric margins remains open. Even the conclusion $e_*=0$ would not by itself give compactness in the topology of continuous $C^2$ movies, nor does this proof supply numerical solutions at one ppm.

## Starting the constrained class with a large thick motion

Take the [closed 75.5 ppm movie](./R940-lower-material-errors-on-every-pair-of-the-142-link-motion-by-opening-the-exterior-regions.md) including the exterior modifications. Its positions are $C^2$ in space, continuous in that topology in time and have the stated exchange. Use the [standard sphere description and polynomial approximation](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md#fixing-one-polynomial-seed). Against its own middle position the full relative error is at most
$$
 \frac{2\epsilon}{1-\epsilon}<.000152,\qquad \epsilon=.0000755,
$$
by comparing both true positions with the single comparison tensor. By the simultaneous strict marked and image tests and continuity, fix a rational $t_*>1/2$ with both tests strict at that time. Choose an exchange-symmetric rational polynomial approximation $P$ so close that its relative error against $H=P_{1/2}$ is below $.000153$, its initial diameter below $2.986465$, its reach above $.29874$ at every time, and the simultaneous tests still give $.30017D_0$ strictly and positive image distance. We use here the original bounds $2.9864602$, $.298749$ and $.30018D_0$. Strict reach is stable under a sufficiently small uniform spatial $C^2$ change on a compact family. For separated pairs this follows from the two-sided normal chord inequality with the larger radius. For coalescing pairs Taylor expansion and the uniform strict focal bound give the inequality with the smaller radius. Compactness gives uniform local and global injectivity as well.

Write $m(t)$ for the minimum area Jacobian of $P_t$ relative to $g$. It is continuous, invariant under $t\mapsto 1-t$, and at least $1-.000153$. Multiply the spatial positions by
$$
 s(t)=\min\{1.000078,\max\{1+K|t-1/2|,m(t)^{-1/2}\}\}
$$
for $K$ large enough that $s(0)=s(t_*)=1.000078$. This fixes $H$ and gives $J\ge1$, since $1.000078^2(1-.000153)>1$. Reach does not decrease and the two observed positions have exactly the same scale factor. Fix $b$ strictly below the resulting image distance. We have
$$
 2.986465(1.000078)<2.98670,\qquad
 (1+.000153)1.000078^2-1<.00031 .
$$

## Preserving the area constraint on approximation

We record the step from continuous $C^2$ movies to polynomial ones with fixed $H$ and $J\ge1$, preserving any strict geometric and strict upper-speed bounds. First precompose time with a continuous nondecreasing surjection fixing $0,t_*,1$, commuting with reflection at $1/2$ and sending a small neighborhood of $1/2$ to $1/2$. This leaves the range of poses and both observations unchanged. Multiply by $1+\alpha(t-1/2)^2$ for sufficiently small $\alpha>0$. The resulting $Z$ has
$$
 J_Z\ge 1+2\alpha(t-1/2)^2.
$$
The quotient $(Z-H)/(t-1/2)^2$ extends continuously in spatial $C^2$ across the middle, being $\alpha H$ nearby. Approximate it uniformly in this topology by polynomials, averaging over the exchange. Reattach the factor and $H$. On a compact bounded set of spatial first derivatives the area Jacobian is Lipschitz as the length of a cross product in orthonormal material frames. Hence error sufficiently small compared with $\alpha$ preserves $J\ge1$ even at the middle. This completes the initial construction and will be used for the final competitor as well.

To see existence of the minima, choose a material point fixed by axis exchange. Center every polynomial at that point by a time-dependent translation so its value is the fixed value of $H$ there. This preserves all constraints and bounds all spatial positions by the intrinsic diameter and the upper speed bound, up to the fixed center value. At fixed degree use finite dimensional compactness and [closedness of embedded normal layers](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md#existence-and-positive-minimum-at-each-degree). An exact polynomial motion would have $dX$ constant in time by the highest coefficient of each squared speed, contradicting the marked displacement. This proves positivity and the nesting gives the asserted limit.

## Spatial change for area and upper directions

We give the needed variant of the [two-line construction](./R940-a-positive-floor-with-geometric-slack-forces-full-planar-lower-similarities-at-every-selected-scale.md#a-spatial-change-for-two-tested-lines-on-rough-shapes). Its input is a sequence of smooth spatial movies, continuous in $C^2$, in a fixed ball with uniform positive reach, on a compact time interval. For each movie let the small scale be $h\downarrow0$, and specify closed sets in space and time of **area points** on the sheets and of **upper tests** consisting of points and unit tangents there. For each fixed $B_0$ suppose that on every ball of radius $B_0 h$ containing an area point, all upper tests there at the same time approach one common unoriented tangent line at that area point, with angular error tending to zero uniformly. No particular direction is assigned to area points.

For any prescribed $\delta>0$ we obtain a constant $q>0$ and smooth spatial changes $I+D$ continuous in time in $C^2$, with
$$
 \|D\|_\infty=O(h^2),\quad \|D'\|_\infty=O(h),\quad
 \|D''\|_\infty\le\delta .
$$
On the original surface tangent plane set
$$
 M=h^{-2}\big((I+D')^\top(I+D')-I\big)\big|_{TS}.
$$
Then $M$ is uniformly bounded and
$$
 \operatorname{tr} M\ge .94q \quad\text{at area points},\qquad
 M(w,w)\le .06q\quad\text{on upper tests}.                            \tag{2}
$$
The choice of $q$ uses only the spatial bounds and $\delta$, before requiring sufficiently small angular error.

Here are the changes to the cited proof, including the trace calculation. Keep its cubic grid, square partition in time, smooth normal waves of slope vector $(1,\theta)$ with $\theta=.1$, sign dictionaries and tangential primitives. Activate a cell on a reference time if it has an area point within $3h$ of the grid center. Freeze at that point an orthonormal tangent frame with second vector along the line for upper tests in the closed $100h$ ball, arbitrary if those tests are absent. For inactive cells the absence of area points persists locally in time, and for active cells the upper direction condition persists with slightly enlarged angular tolerance. The graph and sign choices for each of the finitely many possible colors are made at the reference time and remain valid on a possibly smaller neighborhood. Subdivide time only after choosing such neighborhoods. This is precisely where continuity, without a uniform time modulus, suffices.

For clarity, split $M$ into the summand forms of that proof, assigning each cross term to the later color. On a given sheet each of these forms is bounded after division by $h^2$. In the two tangent directions of the summand's frozen frame, lifted to the current graph, the diagonal entries are
$$
 q\chi_\nu^2+O(\eta q)+O_k(h),\qquad
 q\theta^2\chi_\nu^2+O(\eta q)+O_k(h).
$$
Indeed before the tangential primitive each is its displayed leading term plus the residual $B_{\nu i}$ in the cited construction, with the chosen spatial convolution costing at most $\eta q$. Adding $2\partial_i v_{\nu i}$ leaves only the fixed bump times the full-line integral, bounded by $C\eta q$, and the graph evaluation errors $O_k(h)$. Both diagonal estimates therefore hold in that frame irrespective of the direction of any other summand. The lifted frame has Gram matrix $I+O(h^2)$ so the sum of the two entries computes the trace up to $O_k(h^2)$. Trace can now be summed in different frames. On an upper test its unit vector approaches the second lifted line of every contributing summand, including at points of support of just the primitives, by the $100h$ enlargement. The directional evaluation thus adds an arbitrarily small error after fixing $k$. The number of terms at each point is uniformly bounded. The squared weights sum to $1+O(h)$ on area points and at most $1+O(h)$ elsewhere. Taking the wave amplitude constant first for the Hessian allowance, then $\eta$ sufficiently small, then $k$ sufficiently large as in the sign construction, then the angles and $h$ small, proves (2). No factor that bounds derivatives of the shape matrices enters $q$.

## Contradiction from an interior minimizing sequence

Suppose $e_*>0$ and take the centered sequence with uniform strict geometric margins. Let $u^2=1+e_*$. Choose $h=h_j\downarrow0$ with $E_j-e_*=o(h^2)$. Use just the first half in time. For a spatial change of gradient size $s<1$ and Hessian size $\delta$, a reach bound $R$ passes to
$$
 \frac{(1-s)^2}{(1+s)/R+\delta}
$$
by projecting the changed chord onto the new normal and using Taylor's inequality. More explicitly the new normal annihilates the image of the old tangent under the differential. Thus the normal projection of the new chord is bounded by $(1+s)$ times that of the old chord plus $\delta/2$ times the squared length of the old chord. Its length is at least $(1-s)$ times the old length. Fix $\delta$ sufficiently small that even $2\delta$ with $s=o(1)$ leaves strict reach. Choose $q$ from (2).

Write $e(t)$ for the original maximum of $\lambda^2-1$ on the pose. Apply the [area and upper-speed material flow](./R940-a-single-tensor-heat-flow-preserves-the-area-floor-and-upper-speed-up-to-linear-time.md) to each pose for time $\gamma h^2\tau(t)$ where $0\le\tau\le1$ is continuous, one for $e(t)\ge 3e_*/4$ and zero for $e(t)\le e_*/2$. Fix $\gamma>0$ so small that each barrier costs at most $.01 qh^2$. The heated poses have exactly the same images. They depend continuously on time, move each label by $O(h)$, and satisfy
$$
 J\ge1-.01qh^2,\qquad \lambda^2\le u^2+.01qh^2+o(h^2).
$$
Use as area points all points of these poses with $J\le1+h$. Use as upper tests the unit spatial images of $g$-unit directions of squared speed at least $u^2-h$. Both test sets are closed. At a time with an upper test the full heat time is used for large $j$.

The angular condition for (2) holds. Otherwise take a violating subsequence of balls with an area point and upper tests, with fixed $B_0$. Center the material rescaling at the foot of the area point. All feet in such a ball are at bounded rescaled distance. Indeed a segment of length at most $2B_0h$ between the images can be projected into the sheet in the uniform tube, with length increase at most a factor two. The heated maps have a uniform lower speed. Apply the [planar limit and equality case](./R940-a-single-tensor-heat-flow-preserves-the-area-floor-and-upper-speed-up-to-linear-time.md#the-planar-equality-case) at scale $h$ and positive terminal rescaled time $\gamma$. The limit has $J\ge1$ and $\lambda\le u$ throughout. The area point attains $J=1$, and a limit upper test attains $\lambda=u$ on that terminal slice, since spatial gradients converge locally uniformly there. The entire solution is affine, with singular values $u,1/u$. Its unique upper image line is approached uniformly by every upper test in the ball, by compactness of their rescaled feet and directions. Projecting the limiting line to the tangent at the area point also costs vanishing angle. This is the required contradiction.

Apply (2) to the heated poses, then shrink by $1-.1qh^2$. Call the combined spatial map $I+L$ and its relative tensor on the original heated tangent plane $S=(I+L')^\top(I+L')|_{TS}$. At every area point the area multiplier is
$$
 (1-.1qh^2)^2\sqrt{\det(I+h^2 M)}
       \ge 1+.24qh^2
$$
for large $j$, by the trace bound and the uniform bound on $M$. On every upper test the squared-speed multiplier is at most
$$
 (1-.1qh^2)^2(1+.06qh^2)\le 1-.12qh^2 .
$$
At untested points or directions the respective inequalities have slack $h$, with changes $O(h^2)$ since $M$ is bounded. The full change thus yields $J\ge1$ and $\lambda^2\le u^2-.05qh^2$ everywhere for large $j$.

## Returning to the exact middle

The full spatial change need not fix the middle. Take a continuous $\beta(t)\in[0,1]$, one if $e(t)\ge e_*/2$, zero if $e(t)\le e_*/4$. In place of $I+L$ use
$$
       (1+C\beta(1-\beta)h^2)(I+\beta L).
$$
When $\beta<1$ heat was off, so the starting area satisfies the original inequality, and the upper speed has fixed slack. On the unchanged tangent plane the tensor before the last scalar factor is
$$
 (1-\beta)I+\beta S-\beta(1-\beta)(L')^\top L'\big|_{TS}.
$$
It is at least $I/2$ for large $j$, and $\|L'\|\le C_0 h$. Taking $C>C_0^2$ makes the scaled tensor dominate $(1-\beta)I+\beta S$. The two endpoints both have sufficient area relative to $g$, so the intermediate tensor does too by monotonicity and concavity of $\log\det$. The upper change remains $O(h^2)$ in the taper, hence the uniform strict upper estimate relative to $u^2$ is retained. At the middle and on a neighborhood of it nothing has changed.

All these spatial maps have gradient difference $O(h)$ from the identity and Hessian size at most $2\delta$. Their displacements on the bounded images are $O(h^2)$. The strict reach bound follows from the chord estimate, and embeddings are preserved. Restore the other half by exchange. The total $O(h)$ label change leaves the three remaining geometric margins strict, since both distances modulo rigid motion and the diameter are continuous in the uniform norm. For a fixed sufficiently large $j$, polynomial approximation as above preserves $J\ge1$, the strict geometric inequalities and the strict upper bound below $u^2$, contradicting the infimum. This completes the proof.