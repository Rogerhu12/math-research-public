# R1595. A quantitative normal tube on both free annuli of the marked S4 saddle movie

**Status: proved within the stated scope.**

Take the three prescribed material pieces and their exact placements in R1591. These are the R1532 oblique S4 belt and the two R1583 translating saddles with short half-width $.14$, fixed yaw $\pi/3$, vertical height $.75-.17t$ and release parameter $1+3t$, where $h_0=3/16$, $h_1=7/8$ and $t=(h-h_0)/(h_1-h_0)$. There is a new completion by strongly spatial-$C^2$ continuous embedded closed spheres with the following simultaneous properties.

- The whole surface at every time has reach greater than $.0305$. The initial whole surface has reach greater than $.0487$. The bounds include sources anywhere on either free connecting annulus.
- Both open radius-$.195$ normal balls based at every point of every prescribed piece clear the entire surface at every time.
- The actual initial diameter satisfies $D_0<1.835$. The terminal full-$E(3)$ material registration error is greater than $.2148D_0$. All but countably many times have image incongruent to the initial image.
- The metric on each prescribed piece is its given exact fixed metric. For the full closed sphere the required reach is $.1D_0$, and the two connecting annuli still require one common metric.

The construction controls the missing portion of the tube by an explicit scalar field in physical three-space. It also gives a sharper criterion in terms of the variance of its active inward centers. The classical tools include optimal $C^{1,1}$ jet extension and the sphere-envelope construction of Herbert Edelsbrunner, *Deformable Smooth Surface Design*, Discrete & Computational Geometry **21** (1999), 87–115, §§4–6, [doi:10.1007/PL00009412](https://doi.org/10.1007/PL00009412). The argument below proves the estimates required for the continuous family of physical center segments.

## Opposing centers and a differentiable defining function

Work at the slightly larger source radius $r=.19505$ used in R1591. About its fixed aligned origin, let $P_h$ be the true widened prescribed pieces of that proof. Extend across the original edges, then take closed subextensions retaining an open neighborhood of every original patch. The hard extension uses the genuine R1537 outer sleeve. Write $n$ for the exterior normal, and set
$$
 A_h=\bigcup_{x\in P_h}[0,x-rn(x)],\qquad
 B_h=\{x+rn(x):x\in P_h\}.
$$
R1591 proves $|a-b|\ge2r$ for every $a\in A_h$ and $b\in B_h$, including all three sorts of same-piece pairs, both ordered hard–saddle pairs and the opposite saddle. At the widened points their two tangent centers realize equality. The sets are compact, vary continuously in Hausdorff distance, and $tA_h\subset A_h$ for $0\le t\le1$. The widths of the extensions may be decreased uniformly in $h$ within the strict estimates of R1591.

Fix one time. For probability measures $\mu$ on $A=A_h$, write $c_\mu=\int a\,d\mu$ and $v_\mu=\int|a-c_\mu|^2\,d\mu$. In ambient coordinates define
$$
 2rF(x)=\min_\mu\bigl(|x-c_\mu|^2+v_\mu/2-r^2\bigr).
$$
Compactness gives a minimizer. Its mean $c_x$ is unique. Indeed the expression depending on $\mu$ is $|c_\mu|^2/2-2x\cdot c_\mu+\int |a|^2d\mu/2$, up to constants. Mixing two minimizers with unequal means strictly lowers it. The first-order minimum inequalities for the measures at $x$ and $y$, tested against each other and added, give
$$
 |c_x-c_y|^2\le2(x-y)\cdot(c_x-c_y).
$$
Consequently $x\mapsto x-c_x$ is $1$-Lipschitz, by expanding the squared difference. The two inequalities obtained by testing either minimum against the other optimal measure give $\nabla F(x)=(x-c_x)/r$. In particular $F$ is globally $C^{1,1}$, with gradient Lipschitz constant at most $1/r$.

For a prescribed point $x$ put $a=x-rn$ and $b=x+rn$. Testing the point mass at $a$ gives an upper paraboloid at $x$. The matching lower paraboloid at $z$ is $(r^2-|z-b|^2)/(2r)$. For every admissible measure the difference of the two numerators is
$$
 2\left|z-\frac{c_\mu+b}{2}\right|^2+
 \frac12\left(\int|a'-b|^2\,d\mu(a')-4r^2\right)\ge0 .
$$
Thus $F(x)=0$ and $\nabla F(x)=n$. This holds on the full widened open pieces.

## The entire level and its normal balls

The sublevel $\{F\le0\}$ is the union, over measures with $v_\mu\le2r^2$, of the closed balls with center $c_\mu$ and radius $\sqrt{r^2-v_\mu/2}$. If every center in a measure is scaled by $t\in[0,1]$, the mean becomes $tc_\mu$ and the variance becomes $t^2v_\mu$. The resulting radius is at least $(1-t)r+t\sqrt{r^2-v_\mu/2}$ by concavity. The sublevel therefore contains a segment from every point of $\overline B(0,r)$ to every point of the sublevel. It is compact and its radial boundary is defined by $F=0$. More explicitly, on the zero level, testing the scaled measure at $tx$ gives $F(tx)\le(t^2-1)r/2$. Its derivative from the left at $t=1$ yields
$$
 x\cdot(x-c_x)\ge r^2 .
$$
Every zero is regular and has a positive outward radial derivative. Along each ray there is exactly one zero, since $F$ starts negative and is positive outside a common bounded set. The result is a $C^{1,1}$ embedded radial sphere. Its exterior unit normal has support at least $r$, as follows by differentiating the segment inclusion at every boundary point.

For any two zeros $x,y$ the Taylor remainder bound gives
$$
 |n(x)\cdot(y-x)|\le\frac{|y-x|^2}{2|x-c_x|}.
$$
The two open normal balls of radius $|x-c_x|$ at $x$ therefore miss the entire level. At an original prescribed source this radius equals $r$. Uniformly over every source the minimum of these radii is a lower bound for reach. A nearest point to a point off the compact regular hypersurface is normal, and two distinct nearest points at a strictly smaller distance contradict the displayed inequality.

At a zero the active variance is uniquely determined by $v=2(r^2-\delta^2)$, where $\delta=|x-c_x|$. In particular the double-sided radius target $r_*$ for this specific construction follows if $v\le 2(r^2-r_*^2)$ at every zero. To get an unconditional estimate, take $M\ge\sup_{a\in A}|a|$. Since $|c_x|^2+v\le M^2$, the radial derivative inequality implies
$$
 r^2\le\delta^2+\delta\sqrt{M^2-2r^2+2\delta^2},\qquad
 \delta^4+M^2\delta^2\ge r^4 .
$$
The second assertion follows by squaring after moving $\delta^2$ to the other side, since $\delta\le r$. This is a bound on every free point, including the interfaces between different minimizing measures.

## Uniform physical radii and diameter

R1591's initial directed hard-center bound at radius $.195$ is $.778129014918$, and raising the source radius by $.00005$ costs at most $.00005$ in center position. Both saddle-center norms are less than $.66616$ at $r$. Thus all the original segments fit inside $B(0,.7782)$ initially. The open widenings may be chosen to preserve this strict inequality.

For the other times let $P(q)=\Gamma_h(q)-O_h$. Its true quarter image is $JP(q)$, a horizontal quarter rotation and a vertical sign reversal. The centerline has arclength $\pi/2$ on the quarter. Hence
$$
 2|P_{xy}|^2+4P_z^2=|JP-P|^2\le\pi^2/4,\qquad
 |P|\le\pi/(2\sqrt2).
$$
For the actual cut write $d=q-39\pi/128$. Its displacement $\ell$ is $\alpha\sin2d$ plus $.005625[\sin6q-\sin(6q_*)\cos2d]$, where
$$
 \alpha=.075[-.8\cos(39\pi/64)-.275\sin(39\pi/64)]-.04 .
$$
The elementary enclosures $-.34<\cos(39\pi/64)<-.33$ and $.94<\sin(39\pi/64)<.95$ give $|\alpha|<.04$. For instance one may use $39\pi/64=\pi/2+7\pi/64$ and alternating sine and cosine bounds through degree five and six. Consequently $|\ell|<.05125$ and $|s|<.13125$ on the true hard belt. Its points have radius less than $1.243$ with strict slack. Their support is at least $.196$ by R1537, so taking the inward centers decreases their norms. On the saddles the horizontal components before yaw have magnitudes bounded by $.14$ and $.4(11/8)=.55$, and the vertical magnitude is below $.764$. R1591 gives support greater than $.26$ there. The same $M=1.243$ therefore holds throughout the movie, after sufficiently small true extensions. With $r>.195$, direct rational evaluation gives
$$
 .0305^4+1.243^2(.0305)^2<.195^4,\qquad
 .0487^4+.7782^2(.0487)^2<.195^4.
$$
Each gives a strict uniform gap in the corresponding normal radius.

Every active ball of the sublevel lies in $\operatorname{conv}(A_h)+\overline B(0,r)$, the convex hull of the capsules used in R1591. Taking a convex hull preserves diameter. The initial same-hard, same-disk and mixed bounds there were $1.818$, $1.72243$ and $1.83444$ before enlarging the patches and smoothing. The resulting complete initial boundary still has $D_0<1.835$ after the small choices below.

## Smooth relative realization and the fixed labels

The means and second moments of measures on $A_h$ form the compact convex hull of $\{(a,|a|^2):a\in A_h\}$. These hulls are Hausdorff continuous, which gives uniform convergence of the defining functions on each bounded ball as $h$ varies. The common gradient Lipschitz bound then gives local uniform convergence of the gradients, by difference quotients. Compactness and the uniform radial derivative give a time-continuous family of radial graphs with uniformly Lipschitz first derivatives. On a neighborhood of each prescribed angular image its radial function is precisely the true smooth one.

For detail on the preservation of the curvature bounds, put $u=1/|X|$ in the spherical radial graph $X=\omega/u$. In unit sphere tangent coordinates set $b=du/u$. The upper and lower bounds $|S|\le C$ on the principal curvatures have the equivalent almost-everywhere form
$$
 -C\sqrt{1+|b|^2}(I+b\otimes b)
 \preceq \nabla^2 u+uI
 \preceq C\sqrt{1+|b|^2}(I+b\otimes b).
$$
The Taylor bound on the zero level gives this curvature inequality at points of second differentiability, with a strict margin inside $C=1/.0305$ for all times and $C=1/.0487$ initially. Convolve the radial reciprocal function with one nonnegative smooth rotational approximate identity. Rotation transports the tensor comparison isometrically, and the middle expression is linear. The equicontinuous first jets make the averaged right and left tensors differ by $o(1)$ from the tensors of the smoothed function, uniformly. On the transition strip inside each true extension the original radial graph is the true $C^2$ graph, with uniform $C^2$ approximation there. A smooth relative cutoff recovers it exactly on the original prescribed set, paying $o(1)$ in its first two derivatives. The cutoff may be transported on fixed material neighborhoods of the prescribed pieces as in R1591. The resulting family is strongly spatial-$C^2$ continuous. Its support stays above $.19$ by uniform first-jet approximation. The common-star-center tube lemma of R1537 now gives reach greater than $.0305$ everywhere and $.0487$ initially. For a source on an original piece the full radius $.195$ persists separately. Nearby points retain the true widened patch, and away from that neighborhood the original $r$-ball inequalities have a uniform strict margin when the radius is lowered to $.195$.

R1591's relative material extension keeps the same labels on the three prescribed world sheets throughout. The R1575 four-point endpoint error exceeds $.3943089192703077$. Each new saddle retains its isolated intrinsic curvature minimum with absolute mean curvature taking each value at most twice. The R1583 countability argument applies to this new initial surface and gives the image statement. The terminal strict material margin also holds on a terminal subinterval, which contains times with changed image.

Quantitative attempts toward $r_*=.1D_0$ and toward the common-metric equations on independent physical initial surfaces appear in the accompanying note.