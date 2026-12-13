# The required thickness excludes simultaneous positive radial disks at the two chiral parabolic exits

**Proved.** Take any member of the [open chiral shoulder class](R940-a-new-entire-negative-shoulder-exhausts-the-protected-circular-characteristic-interval-and-retains-strict-normal-geometry.md) subject to the [transverse parabolic exit hypotheses](R940-the-open-chiral-shoulder-reaches-a-transverse-parabolic-port-with-a-single-scalar-matching-condition-for-the-positive-disk.md). This includes the free $C^3$ angle changes, common negative shoulder profile variations and the short parabolic taper there. Use its two ends with their respective upward frames. At the required initial reach ratio there is **no way to complete both ends with radial metrics of strictly positive interior curvature**. The radial metrics on the two disks need not agree. Each material pole is regular, and curvature there is even allowed to be zero. The obstruction applies already to one pose.

In the $2.84$ diameter budget there is also a strict winding test for a bending on a disk with **arbitrary** metric, when the upward normal point is on or sufficiently close to the axis and the boundary bending is the angular one. This second assertion concerns genuine infinitesimal bending data. No time differentiability is needed for the first assertion.

The calculation is on the true Cauchy solutions. It does not require an interpolation of the normal graph from samples, or equality between a frozen shoulder spline and the actual negative-curvature solution.

## Notation and constraints on the true boundary

Write $u$ for the initial angular arclength of period $2\pi$, $\ell$ for meridional distance above the cylinder ending at height $.025$, $L=.282$, and $w=1/625000$. Write $E,D,N=E\times D$ for the angular, meridional and outward normal fields, $k,m,n$ for the entries of $dN$ in that frame. On the negative shoulder $p=1/k$, $m=d(r-s)/(r+s)$ and $n=-d^2(2rs/(r+s))$, where $r,s$ are the positive characteristic variables. In this note primes on $J$ mean $\ell$ derivatives. On the terminal rim at $L+w$ put
$$
 \rho=J,\qquad v=J',\qquad
 1.017<\rho<1.019,\qquad .1319<v<.135 .
$$
These follow from the shoulder and taper bounds. For the lower value of $J$ use $J''\ge(.996\cdot .7)^2(1-2e^{-125\ell})$ on $[0,L]$ and integrate twice. In particular the boundary speed and inward speed derivative are fixed before any radial filling.

Use $P=(0,0,H)$ with $0<H\le1.62$, $e=e_3$, $V=X-P$, $z=H-X_3$, $h=V\cdot N$. Whenever $z,h>0$ on the rim consider
$$
              f=\rho\,V\cdot E/z,\qquad
              \psi=(\rho D_3+vz)/h .                                          \tag{1}
$$
We shall prove the following two statements about this one curve, oriented by increasing $u$.

* Every zero of $f$ is either ascending at the weak side or has $\psi<1$ at the strong side.
* If $H\le1.43$, the winding about $(0,.87)$ is $-2$.

The test is the [conjugate pair of the angular field](R940-a-conjugate-pair-with-a-negative-double-winding-rules-out-even-nonradial-positive-fillings-near-the-two-pole-motion.md). In particular only large-scale position and frame information is needed on much of the outlet.

## Directed shoulder estimates

Use the previous existence and scalar comparisons for the full class. On $[0,L]$ put
$$
 M(t)=\int_0^t|m|,\quad W(t)=\int_0^t |n|,\quad
 F(t)=\int_0^t |m|W .
$$
An initial curvature lower bound $a$ on the backward cone and the global upper bound $3.143$ give, with $d_+=.70281(1-e^{-125\ell})$,
$$
 J'\le P_+=1.01810\int_0^\ell d_+^2,\qquad
 r,s\in [p_-,p_+],\quad p_-=1/3.143,\quad p_+=1.01810/\sqrt{a^2-P_+^2} .
$$
In particular use $d_+(p_+-p_-)/(p_++p_-)$ for $|m|$, $d_+^2p_+$ for $|n|$ and $d_+/\sqrt{a^2-P_+^2}$ for either absolute characteristic speed in $u$.

The [short verifier](../scripts/r940_bound_the_meridional_drift_of_the_angular_pair_at_the_true_chiral_parabolic_exit.js) gives the following upper bounds at $L$.

| Input $a$ | Total characteristic displacement | $M$ | $W$ | $F$ |
| --- | --- | --- | --- | --- |
| $.241$ | $.849$ | $.168$ | $.601$ | $.049$ |
| $2.45$ | $.079$ | $.026$ | $.056$ | $.00071$ |

The computation uses 8192 equal steps, bounding all nondecreasing integrands by their right values. A lower bound on the exponential at node $i$ is $(1-125L/8192)^i$. Each recurrence for this quantity subtracts $10^{-12}$ and the upper sums add $10^{-12}$ per step. In evaluating the reciprocal-radius bound the square root is lowered by $10^{-10}$, and the radius and subsequent coefficient bounds raised by $10^{-10}$. These cover binary64 rounding since the accumulated $P_+$ stays below $.136$, the root above $.19$, all intermediate magnitudes below 10 and there are fewer than 20 operations per update. The bounds use the same scalar assumptions as the earlier whole-domain proof.

The signed frame equations imply $D_3\ge\cos W$, $|N_3|\le\sin W$, $|E_3|\le F$ before the taper. The argument for the sign of $N_3$ in the shoulder proof gives more explicitly
$$
 (N_3)_\ell\le d^2\left(5.09(.70281)^2L^2/2-\cos(.601)/3.143\right)
                <-.16d^2 .
$$
Indeed $|m|\le d$, $|n|\le5.09d^2$ by the original $J'<.13424$, and $d$ is nondecreasing. Use $E_\ell=-mN$ and $N_\ell=mE+nD$. Since $\int_0^L d^2>.13195/1.019$, this proves $N_3<-.020$ even after the taper. The taper changes $X$ by at most $w$ and each frame vector by less than $.000006$ by its proved shape bound. Also $|m/k|<1.8$ throughout, using $d|r-s|/2$ and the proved taper increment $<.020299$. Hence
$$
                 kD_3-mE_3>0 .
$$
The normal azimuth is strictly increasing at the rim and has degree one, the latter by homotopy from the cylinder. These normal statements refer to the exact port.

Let $x=\operatorname{dist}(u,\pi\mathbb Z)$, so $0\le x\le\pi/2$. On $x\le.16$ the second row of the table applies. In fact the higher initial curvature remains above $2.45$ for $x<.44$. The chiral perturbation of curvature there has modulus below $.32$, the fixed bump and the free change together cost less than $.009$. The chiral bound follows by maximizing $(1024/12)t^3(1-t)^3|1-2t|$. One may use the local speed bound on this initial interval up to its shrinking sides by the same characteristic comparison as in the shoulder proof. Explicitly, start with slightly looser bounds and slightly faster inward sides. At a first loss, characteristics cannot enter across the sides before that loss and the scalar comparison with the initial curvature bounds still holds, a contradiction. Pass to the limit. The displacement $.079$ leaves ample room.

At the weak end $x\ge1.333$ even the full $.849$ displacement stays in $x>.483$, where the input curvature lies in $[.241,.259]$. This also applies at the foot of the taper's mass drift. Indeed $y_u=Jk,\ y_\ell=m+\mathcal E$ in the [mass coordinate](R940-regularity-of-an-exact-weak-limit-on-positive-disks-noncharacteristic-negative-annuli-and-their-parabolic-seams.md), so the $\mathcal E$ drift changes $u$ at speed $|m/k|/J<1.8$, by less than $.000003$ over the taper. Since $p\ge 1/.259$ there before the taper and the drift comparison costs less than $.028883$, **$k<.27$ on that weak terminal interval**.

## The angular derivative can vanish only at the two ends of a quarter

At the initial plane curve $\Gamma$ put $B_0=\Gamma\cdot E_0$, $S_0=\Gamma\cdot N_0$. Compare with the symmetric idealized abrupt curvature change at
$$
 a_0=\frac{.75\pi}{2(2.8-.25)} .
$$
In this comparison only, the curvature is $2.8$ up to $a_0$ and $.25$ afterwards. The two tangent circles have center distances
$$
 c=(4-1/2.8)\cos(2.8a_0)\in(.996,.998),\quad
 b=(4-1/2.8)\sin(2.8a_0)\in(3.503,3.505).
$$
Thus the idealized $(|B_0|,S_0)$ are
$$
 \begin{cases}
 (c\sin(2.8x),\ 1/2.8+c\cos(2.8x)) & x\le a_0,\\
 (b\sin\gamma,\ 4-b\cos\gamma),\quad\gamma=(\pi/2-x)/4 & x\ge a_0 .
 \end{cases}
$$
For clarity the actual angle differs by at most $.0261$ globally and by at most $.0011$ off the chiral bump and transition intervals. The quintic smoothing alone contributes at most $2.55(.04)\int_0^{1/2}t^3(10-15t+6t^2)\,dt<.008$ on each of its two width-$.04$ intervals. The chiral bump has height $.025$, support length $.30$, and the remaining two changes total at most $.001+2^{-14}$. By the centered half-period primitive the position error is less than
$$
                 (.025\cdot .30+.008\cdot .08+.0011\pi)/2<.0059 .
$$
The resulting errors in $B_0,S_0$ are below $.042$ globally and $.0075$ outside these bump and transition intervals, using ideal radius below $1.36$.

On a meridian write $A=X\cdot D,\ B=X\cdot E,\ S=X\cdot N$. Then
$$
 A_\ell=1+|n|S,\qquad B_\ell=-mS,\qquad S_\ell=mB-|n|A .
$$
On $[0,L]$ the proved positivity of $S$ gives $A>0$, and $|B|\le |X|<1.414$. Thus $S\le S_0+1.414 M$ and $0<h\le S_0+1.414 M+HW$ there. Since $(V\cdot E)_\ell=-mh$, the entire change through the terminal port is bounded by
$$
 |V\cdot E-B_0|<.168 S_0+\tfrac12(1.414)(.168)^2+1.62(.049)+.00003
                  <.168 S_0+.100.                                             \tag{2}
$$
The last $.00003$ covers the taper. The inequalities have strict margin.

Compare (2) with the initial circle bounds.

* For $.16\le x\le.52$, $|B_0|>.389$ and $S_0<1.414$.
* For $.52\le x\le1.2$, $|B_0|>.316$ and $S_0<.64$.
* For $1.2\le x\le1.333$, $|B_0|>.200$ and $S_0<.522$.

These loose trigonometric comparisons can for example be obtained by the alternating series through degrees 13 and 14, with the next term for the remainder. Thus throughout this middle part $V\cdot E$ has its original sign, negative from a strong ray toward the weak ray in increasing $u$, positive after the weak ray toward the next strong ray.

At any weak zero we have, differentiating now in increasing angular arclength,
$$
             (V\cdot E)'=1-V\cdot\big((v/\rho)D+kN\big)>0
$$
because $(1.414+1.62)\sqrt{.135^2+.27^2}<1$. In particular the weak zeros are simple and ascending for $f$.

At a strong zero $x\le.16$, use the local row $M<.026$, whence $|B_0|<.026(1.414+1.62)+.00003<.079$. This forces $x<.045$ by the ideal formula with global error $.042$. Here we are off the chiral bump so $S_0>1.337$. On this meridian $|B|\le .079+1.414(.026)<.116$, and $A\le.307+1.414(.056)<.387$. Consequently at the terminal rim
$$
                 S>1.337-.116(.026)-.387(.056)-.00002>1.311 .
$$
In particular $h\ge S$, and $\rho D_3+vz\le1.019+.135(1.62)<1.238$. This proves $\psi<1$ at every strong zero as claimed.

## The strict double winding in the original diameter budget

Suppose now $H\le1.43$. At a weak zero we may improve $M$ using $r,s\in[1/.259,5.09]$. This gives
$$
 M\le .282(.70281)\frac{5.09-1/.259}{5.09+1/.259}<.028 .
$$
Thus $|B_0|<.080$ and $|E_3|<.02$ at the exit by $F\le MW$ and the taper error. The weak ideal formula then gives $x>\pi/2-.101$ and $S_0<.506$. On the whole shoulder the upper integrand used for $W$ is nondecreasing. Its primitive is at most $.601\,\ell/L$. Hence
$$
 |X_{\rm hor}|\le\sqrt{.506^2+.080^2}+.282(.601)/2+w<.600,\qquad
 X_3\ge .025+.282(1-.601^2/6)>.290 .
$$
Here $D_3$ remains positive in the taper. Also the sharper global estimate
$$
 W(L)\le\int_0^L\frac{d^2J}{\sqrt{.241^2-J'^2}}\,d\ell
       =\arcsin(J'(L)/.241)
$$
gives $|N_3|<.558$ including the taper. With $c_0=\sqrt{1-N_3^2}>.829$ we obtain $D_3\ge c_0-.0004$ and
$$
 \psi\ge\frac{1.017(c_0-.0004)+.1319z}{.600c_0+.558z}>.875
                 \quad(0<z<1.14).
$$

On a strong zero, $X_3>.306$ by the stronger $W$ bound. Moreover $N_3<-.040$ at the exit. Indeed on that meridian use
$$
 (N_3)_\ell\le |m|(.00071)-d^2\cos(.056)/3.143
$$
and integrate as before. Consequently
$$
 \psi\le\frac{1.019+.135(H-.306)}{1.311+.040H}<.860 .
$$
There is exactly one ascending zero in each weak interval, since the signs at its ends are opposite and all its zeros are simple and ascending. The positive vertical ray from $(0,.87)$ has these two crossings and no others. This proves the negative double winding with a strict margin. It persists for nearby choices of $P$ by continuity. For a genuine infinitesimal bending of a strictly positive disk with the indicated angular boundary velocities and normal rotation, the [conjugate-pair bound](R940-a-conjugate-pair-with-a-negative-double-winding-rules-out-even-nonradial-positive-fillings-near-the-two-pole-motion.md) at a positive-curvature vertical normal point is at least $-1$, whatever the material velocity there. Only interior positivity was used in that bound. At a parabolic rim apply it by taking the outer limit from the interior. This proves the second assertion whenever the supporting inequalities hold, in particular for the upward normal point of a positive disk by the normal-domain argument below.

## Ruling out two arbitrary positive radial fillings

On each disk the boundary normal graph is below the equator with positive azimuth derivative, as proved above. Gauss–Bonnet gives area $2\pi(1+v)<4\pi$. Thus the Gauss map fills the upper domain exactly once. At the point with normal $e$ the two strict support inequalities $h,z>0$ hold off that point by integrating the positive normal-radius tensor along meridians of the Gauss image. The single possible critical value at the material pole is handled by the open-map and limiting argument in the [radial-pole proof](R940-a-conjugate-pair-with-a-negative-double-winding-rules-out-even-nonradial-positive-fillings-near-the-two-pole-motion.md). At the parabolic boundary take limits from the open arcs, retaining the strictly positive contribution on a compact subarc.

The initial tangent and its perturbations have half-turn symmetry. Uniqueness of the shoulder solution preserves that symmetry, including its terminal jets, so on a radial disk compose the material half turn with the inverse spatial half turn. This gives a second immersion of precisely the same metric and boundary jets. The [two support flux identities](R940-the-true-beta-rim-forces-global-support-and-uniqueness-of-a-common-positive-filling-and-both-material-mirrors.md) give uniqueness. For each immersion choose an origin just below its point of upward normal, which gives strict support distances by the preceding comparisons and compactness. The cofactor proof needs only the equal positive determinants in the punctured interior and agreement on the rim. A small circle excised at the material pole contributes a vanishing boundary term. Thus the material pole is on the vertical axis and has vertical normal, necessarily $e$. Its height is positive since it exceeds the rim.

At initial cylinder angle $.14$, the chiral term adds $(1024/12)(.3\cdot.7)^3(.4)$ to initial curvature $2.8$, and the other allowed perturbations cost less than $.009$. Hence the initial principal curvature there exceeds $3.10$. The reach ratio forces diameter at most $10/3.10$, so at least one pole has $H\le1.62$. Use (1) for that disk with this pole.

The radial angular field supplies a continuous conjugate pair with pole value $(0,1)$, even for a critical pole, by the preceding radial-pole proof. Boundary winding must be nonnegative, and its pole value cannot be in the unbounded complementary component unless the pair is constant. It is nonconstant by the middle signs proved here. If any zero reaches $\psi\ge1$, take a vertical ray from $(0,1-\epsilon)$ for sufficiently small $\epsilon>0$. It crosses only ascending weak zeros and crosses at least one. This gives negative winding. If none reaches that height the ray from $(0,1)$ escapes to infinity, the other contradiction.

In particular the old scalar Neumann matching condition for these angularly homogeneous positive continuations cannot be solved within the required initial thickness. The same conclusion applies after variation through the whole permitted input class. It leaves open nonradial continuations outside the bending test, further changes of sign of curvature, and other initial waists.
