# A full closed thick initial U sphere and exact moving exterior collars on all four sides of each unchanged translation disk

**Proved.** Keep the two entire superelliptic disks of the [clipped mixed-curvature motion](R940-a-finitely-bending-thick-translation-disk-has-a-complete-flat-outer-annulus-and-four-moving-planar-open-seats.md), their mirror and the cylindrical receiver. There is a new closed $C^2$ initial sphere with
$$
 D_0<9.741,\qquad {\rm reach}\ge .975>.1D_0,
$$
containing those prescribed pieces and a positive **exterior** material collar around each complete disk. Use the induced metric of this one sphere as $g$. On both disks, both exterior collars and the receiver there is an exact $g$-isometric family for the full $.02\le\lambda\le1$. The new collars have flat outer neighborhoods but nonparallel ruling data on every curved side. Both orders of the signed tangent-ball comparison at radius $.975$ hold between all these moving pieces. This changes the metric in the collars. It is not obtained by attaching the retired length-$5.89$ helical legs.

Only the initial phase is a closed sphere in this result. For any completed continuation of the specified placements with the required reach, the retained marks force $\delta_{\rm mat}>2.9821382$ and the terminal ball witnesses give $\delta_{\rm E}>.0913$.

## Where the new strips fit

Use the [closed U sphere with the complete true disks](R940-one-complete-smooth-u-shaped-initial-sphere-contains-the-exact-curved-translation-disks-and-cylinder-and-has-a-normal-radius-greater-than-a-tenth-of-its-diameter.md). Its relative smoothing leaves unchanged the given generator laws on a neighborhood of both closed material disks. Thus a sufficiently small homothetic enlargement of each real disk still lies on this known initial sphere, with its prescribed exterior positions. The old sphere has $D_0<9.74002$ and reach at least $.976$. No numerical size for the exterior neighborhood is needed for this existence argument.

Each of the four open side sectors is already cylindrical. For the right side take $|y|\le .87$ and $x$ near the positive boundary. Here $p=P_*=\tanh(.99\cdot 3.2)$ is constant. In fact $(3.22/3.30)^{128}+.87^{128}<1$. For the upper side take $|x|\le3.22$ and $q=Q_*=(.004/.3)\tanh(.3\cdot.85)$ constant. The same strict inequality separates the active side rectangles. The intervening arcs only use two constant generators. Work in a sufficiently small neighborhood of the perimeter so that all active sectors are disjoint. The opposite sectors use reflection of the corresponding material and spatial coordinates.

On the right use $s=x+P_*\int_0^y q$ and $dw/dy=\sqrt{1-P_*^2q^2}$. On the upper side interchange the generators and use
$$
 s=y+Q_*\int_0^x p,\qquad \frac{dw}{dx}=\sqrt{1-Q_*^2p^2}.
$$
Both coordinates are phase independent and the metric is $ds^2+dw^2$. The transverse tangent has the form $m h n_0+\sqrt{1-m^2h^2}\,V_0$ of the [weighted transfer](R940-an-exact-weighted-transfer-carries-the-whole-clipped-rim-to-a-flat-material-exit-with-nonparallel-rulings.md), with
$$
 \begin{array}{c|cc}
 &h&m\\ \hline
 \text{right}& q/\sqrt{1-P_*^2q^2}&\sqrt{\lambda^{-2}-P_*^2}\\
 \text{upper}& p/\sqrt{1-Q_*^2p^2}&\sqrt{\lambda^2-Q_*^2}.
 \end{array}
$$
Indeed subtracting the longitudinal projection from the variable generator eliminates precisely the constant shear. The remaining variable vertical component in the normal cross-plane is its old vertical coefficient times the length of the projection of the vertical axis. The square roots are positive uniformly, also on the upper side where $\lambda\ge .02>Q_*$ and $|p|<1$. A choice of frame orientation or label reversal gives the signed curvature convention of that transfer.

In these coordinates write the original perimeter as $s=b_0(w)$. Take three successively larger homothetic disks, all strictly inside the available enlargement, with perimeter functions $b_1,b_2,b_3$. At the same transverse label these continuous functions have strictly positive successive gaps on the closed active intervals. Choose a finite partition into sufficiently small analytic pieces so that on each piece $I$ there are constants
$$
 \max_I b_0<s_I<\min_I b_1,\qquad
 \max_I b_2<t_I<v_I<\min_I b_3 .
$$
Include the old analytic breaks and subdivide each nonconstant piece so that each new piece has an endpoint with $h_w\ne0$. This is possible since on each analytic piece there are only finitely many zeros of $h_w$ unless the whole piece is constant. This partition is what allows the transfer to start **outside** the full superellipse even with an arbitrarily thin available neighborhood.

## One metric and a genuine outgoing field

On each such interval use $a=h_w$, the quadratic endpoint mask $d$ from the transfer, and the same construction with $s$ replaced by $s-s_I$. Replace the pulse $f$ there by $\eta f$ for a fixed sufficiently small positive number $\eta$. Take the transfer width $\delta$ sufficiently small to end before $b_1$ everywhere, and use the [explicit straight-ruling extension](R940-the-exact-nonparallel-outlet-fits-the-whole-helical-return-with-both-ordered-ball-tests-and-both-displacements.md) to $v_I$. The analytic existence and uniform inverse-label proof only require bounded fixed data and positivity of the two transverse square roots. Thus they also apply to the interchanged generators. On constant pieces keep the exact old cylinder. There are only finitely many intervals and both parameters are fixed before the family is used.

Along partition lines the actual position and its two-jet are those of the **original** cylinder throughout. This follows from $d=0$, $u=u'=0$, and the original transverse curvature at that line. Different constant start stations on adjacent intervals introduce no seam error. At the exit the cubic coefficient in the formula for $M$ is multiplied by $\eta^2$, since the leading integrated term contains $\int(f')^2$. At an endpoint with $h_w\ne0$ its previously computed fifth-order coefficient in the signed distance from the endpoint is nonzero at every phase. Thus none of the changing sectors has been replaced by a rigid flat appendage. The flat extension has actual ruling slope $u=-M/N$ at the curved feet and the regular weighted formula at the zeros. The new field on the entire second enlarged disk, not just four independent strips, is now specified. In particular a full annular neighborhood between the first and second enlarged perimeters is intrinsically flat.

## Closing the initial sphere without imposing a false later continuation

At $\lambda=1$ keep the new field through the second enlargement. On $[t_I,v_I]$ multiply its actual position difference from the old cylinder by a fixed smooth scalar cutoff equal to one near $t_I$ and zero near $v_I$. Elsewhere beyond this repair use the old sphere unchanged. This cutoff is made **only on the initial sphere**, outside all moving pieces claimed above. Its induced metric there becomes part of the same fixed $g$; it is not asserted that cutting off a moving displacement would give an isometry.

Here are the geometric smallness estimates justifying this relative change. For fixed $\eta$ the scaled equations on each interval yield, uniformly up to one-sided endpoints and over the compact phase range,
$$
 N=n+O_\eta(\delta^2),\quad M=O_\eta(\delta),\quad
 L=\eta\,a^3 d^4 f''/\nu_0+O_\eta(\delta^2).
$$
The leading coefficient is bounded independently of $\eta$. In the pulse $r-1=O_\eta(\delta^2)$, $r_s=O_\eta(\delta)$, $r_w=O_\eta(\delta^2)$. Integration of the frame system over the short longitudinal interval gives convergence of positions and first derivatives to the old ones. The frame equations then bound the limsup of the full position $C^2$ difference there by $C\eta$ with finite $C$ independent of $\eta$. Beyond the pulse, the explicit ruling formula, $u,u'=O_\eta(\delta^3)$ and the uniform label change show convergence in $C^2$ to the old cylinder for fixed $\eta$. This last assertion concerns the portion after the pulse, where the longitudinal curvature also tends to zero. The finitely many initial cutoff derivatives are bounded, so the product rule preserves convergence there. First taking $\eta$ sufficiently small, then taking $\delta$ sufficiently small, gives arbitrarily small $C^2$ changes in fixed charts. This is a choice of one solution, not metric refinement by shrinking a physical parameter.

For clarity, the strict losses in the reach and ball inequalities are legitimate. For an old compact $C^2$ embedded sphere with reach at least $R$, both inequalities $2R|\mathcal N(P)\cdot(Q-P)|\le |Q-P|^2$ hold, and the normal curvatures are at most $1/R$ in absolute value. At a smaller radius every off-diagonal inequality is strict. Any failure for arbitrarily small $C^2$ perturbations at the smaller radius must approach the diagonal by compactness and embeddedness. Uniform second-order Taylor expansion in fixed charts, after division by squared material separation, would then give a normal curvature at least the reciprocal of the smaller radius, impossible. Immersion and injectivity persist by the corresponding first-order argument. On the closed surface the two inequalities give the reach lower bound: a point at distance less than the radius and with nearest foot $P$ lies on its normal and is strictly farther from every other foot by the squared-distance identity. This proves the initial bounds, including the diameter by uniform position closeness.

For the moving material pieces use the original all-phase unit-ball inequalities on the two disks and receiver. The same compactness argument first permits a sufficiently small enlargement with both ordered inequalities at $.99$, then the above changes with both at $.975$. In the first step a limiting diagonal pair at the old perimeter uses the original continued generator charts and the old curvature bound by continuity, even for directions approaching from outside. The receiver and the two disks are separated from one another. All arguments are uniform by compactness of the full phase interval. These open-piece comparisons do not assert a reach estimate for their free boundary normal cones.

## Size and remaining material

The exact hard marks at $(\pm3.2,0)$ on both disks are unaltered. The two marks at $(3.297,.98289)$ and its opposite reflection in the [terminal interior-ball test](R940-two-terminal-hard-ball-centers-certify-unmarked-diameter-growth-for-the-complete-unfolding-translation-disk-family.md) are also inside the original disks. For a qualifying continuation the outside signs are fixed by continuity from the same oriented initial sphere. In the notation of that test the lower bound $|W(D/10)|-2D/5$ is decreasing and is $1/2$-Lipschitz in $D$. Its value above $.091875487931$ at $9.74$ therefore gives a lower bound above $.0913$ for $D<9.741$. Both hard witnesses use the same terminal phase.

What remains is an isometry on the complementary material of this **one** initial sphere at the other phases. Its boundary values now include complete neighborhoods of the new perimeter curves. No later-phase position on that complement, let alone an all-time closed tube, follows from the initial cutoff.
