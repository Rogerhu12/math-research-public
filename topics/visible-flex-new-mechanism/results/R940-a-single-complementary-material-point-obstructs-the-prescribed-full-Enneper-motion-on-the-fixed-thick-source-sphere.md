# One free material point imposes simultaneous metric and rolling-ball conditions on the Enneper sphere

The fixed $q=43/40$ complete initial metric passes every prescribed hard-to-hard path inequality throughout $0\le t\le.60$. This test leaves the future position of each complementary material point unspecified. For a single such point its entire set of distances must be realized around the same three-dimensional position. On this reference the coupled necessary conditions have a different outcome from the hard-to-hard tests. The construction and estimates below retain the one-ppm tolerance and allow arbitrary changes to the shape of the complementary cap at the later time. [Full hard-disk distance result](R940-continuous-rim-cell-distance-certificates-for-the-complete-broadened-Enneper-cap.md) · [Fixed true regularization](R940-a-fixed-relative-smoothing-of-the-entire-Enneper-sphere-has-computable-physical-two-jets.md)

**The fixed metric is excluded throughout $[.59,.61]$.** A single material point of the complementary cap and three prescribed native positions suffice. At $t=.60$ the same three positions impose quantitative restrictions on any proposed replacement initial cap. An exact weighted two-ball calculation below gives a compact certificate; an independently replayed full-space tree supplies a second verification.

## Three material labels

Write $p$ for the native parameter radius and $u$ for its angle. The material point $x$ numbered $19732$ lies within $7/Q$ of $(.5438154602050781,-.7114549255371094,-1.6650233459472656)$, where $Q=6553600$. Its certified initial distances are

| Hard label | $p$ | $u$ | True initial bound used |
|---|---:|---:|---:|
| $A$ | $43/40$ | $\pi/2$ | $d_0(x,A)\le 16129675/Q$ |
| $B$ | $43/40$ | $99\pi/64$ | $d_0(x,B)\le 4000644/Q$ |
| $C$ | $.61(43/40)$ | $23\pi/16$ | $d_0(x,C)\ge 9615618/Q$ |

The bound in the last row already follows from the initial Euclidean chord and the two true position errors. The two upper bounds come from paths on the complete initial surface. The declared normal graph smoothing costs less than one additional lattice unit in these paths, included in the conservative factor $1.000002$. At the terminal time the hard positions, rounded in units of $1/Q$ with Euclidean error $<2/Q$, are

$
 a=(-1833098,9046288,-2744318),\quad
 b=(1835226,-9561652,-577087),\quad
 c=(-240094,-4361463,-1948578).
$

These coordinates follow by substituting $p,u$ at $t=3/5$ in $(p\cos u-p^3\cos(3u+4t)/3,\;p\sin u+p^3\sin(3u+4t)/3,\;p^2\cos(2u+2t))$. A common rigid motion of all three positions preserves the proof. Their speeds are below $2.9$ over the whole native disk. [Independent directed evaluation and integer certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/47802412531)

## The intersection of the two upper balls

Let the two initial upper distances each increase by at most $k/Q$. For a test radius $R/Q$ and phase interval $|t-.60|\le h$, set $s=\lceil 2.9Qh\rceil+4$, $l=2R-s$, and take the integer upper radii
$
 u=\left\lceil(16129675+k)1.000002\right\rceil+s,\qquad
 v=\left\lceil(4000644+k)1.000002\right\rceil+s.
$
Whenever $d_0(x,C)\,(.999998)>\pi R/Q$, the reach chord bound requires $|QY-c|\ge l$. The nearest-integer and initial-to-final metric comparison errors have been paid in these inequalities.

For $|Z-a|\le u$ and $|Z-b|\le v$, the identity for the weighted sum of squared distances gives
$
 16\left|Z-\frac{a+3b}{4}\right|^2
 \le S=4u^2+12v^2-3|a-b|^2 .
$
Put $T=|a+3b-4c|^2=37286712033081$ and $D=16l^2-S-T$. In each row below $S,D>0$ and $D^2-4ST>0$. Consequently $4|Z-c|\le\sqrt S+\sqrt T<4l$. This excludes every simultaneous world position.

| Test radius $R/Q$ | $h$ | $k/Q$ rounded down | Integer $(u,v,l)$ | $D^2-4ST$ |
|---|---:|---:|---|---:|
| $\lfloor .3844Q\rfloor/Q$ | 0 | .03849990 | 16382025, 4252970, 5038402 | 8881658888872554088878400 |
| $.4$ | 0 | .05379989 | 16482295, 4353240, 5242876 | 66062583598783185200124480 |
| $.4$ | .01 | .01049987 | 16388579, 4259524, 5052821 | 55871180950171646304215040 |
| $\lfloor .3844Q\rfloor/Q$ | .005 | .01699996 | 16336151, 4207096, 4943374 | 69681631027708963655895360 |

Here the fixed initial diameter exceeds $4.28365$, so radius $.4$ is required. For *any* completion keeping the native disk, put $H=q+q^3/3$ and $K=2q/(1+q^2)$. At the two opposite diagonal-angle marks the horizontal position is perpendicular to the horizontal normal. Their interior radius-$r$ ball centers are separated by $2\sqrt{H^2+K^2r^2}$ for either orientation. Taking $r=D_0/10$ bounds this by $D_0-2r=8r$, giving $r\ge H/\sqrt{16-K^2}>.3844$. This lower bound is independent of the free cap.

At $.60$, a replacement cap for this donor must therefore avoid **every** material point $x$ satisfying all three conditions
$
 d_0(x,A)\le16129675/Q+.03849990,\qquad
 d_0(x,B)\le4000644/Q+.03849990,\qquad
 |X_0(x)-F_0(C)|\ge1.208 .
$
The last bound suffices because $.999998(1.208)>\pi(.3844)$. At the certified old point the initial chord is above $1.46722$; entering the region below $1.208$ requires at least $.25922$ relative position change. Keeping that chord large requires one of the two genuine initial paths to become longer than its threshold. The statement tests a redesigned cap on its own material paths.

The separate Python arbitrary-integer spatial replay uses 330 leaves and a least squared slack greater than $6.6478\,10^{-6}$ over $[.59,.61]$. All 1,200 original points also pass the zero-time controls. Its proof artifact is $16051703392$, SHA-256 `add7965a4d2a0bfc7d1b8e1829e0a213b433b6a6575c97bba36d9e956a283b64`. A second run independently relaxes both upper lengths and the initial lower distance together. Its artifact is $16050773459$, SHA-256 `892d801cc3c04f30624b8471f138903983d57ac3b777d4f3314d2c4012033239`. [Whole-space replay](https://github.com/Rogerhu12/math-research-public/actions/runs/47802412531) · [Length perturbation certificates](https://github.com/Rogerhu12/math-research-public/actions/runs/47802635539)

## True initial distances

The integer scale is $Q=6\,553\,600$. The bank contains 33,622 original true-zero brackets and 353 exact native material targets, comprising the pole, 32 angular labels at $.32q$, 64 at $.61q$, 128 at $.85q$, and 128 at $q$. Every graph edge of Euclidean length at most $d<2r_0$, including both endpoint errors, receives upward cost $2r_0\arcsin(d/(2r_0))$, with $r_0=.4299$. A segment in hard parameter coordinates from $z$ to $w$ gives the additional true upper bound $|z-w|\,[1+(|z|^2+\Re(z\bar w)+|w|^2)/3]$. Integer shortest paths in the resulting graph of 3,018,625 edges give upper bounds $U_i(x)$, each coming from an actual surface path. The exact diameter lower from two enclosed initial zeros is $4.283659973144531$. The fixed relative smoothing changes diameter by at most $4(2^{-100})^2$ and tangent lengths by factors in $[1-10(2^{-100}),1+10(2^{-100})]$. [Source graph and material path bank](https://github.com/Rogerhu12/math-research-public/actions/runs/47793740337)

For a complementary initial point $x$, any path to a hard mark $p_i$ must first meet the closed-disk rim. If $\ell_C(x,a)$ bounds from below the length of complementary paths up to that first contact, and $h(a,p_i)$ is a proved lower bound on whole initial distance, then
$$
 d_0(x,p_i)\ge \inf_{a\in\partial D}\{\ell_C(x,a)+h(a,p_i)\}.
$$
The functions used for the first term are the Euclidean chord and 36 already-certified integer potentials on the true complementary tetrahedra. Each is composed with its 400-level monotone calibration, with verified tangent Lipschitz constant one. The $x$ and rim evaluations use the full *spatial* gradient bound over their respective position brackets. For $h$ take the maximum over retained times of the registered hard-to-hard physical chord, which the previous full initial-distance theorem proves to be a lower bound on the initial metric. Each endpoint covers its nearest rim station with expense $q(1+q^2)\pi/128$ per leg. Direct initial chords and reverse triangle inequalities give further lower bounds. The largest applicable bound is denoted by $L_i(x)$.

A whole-cell input is a possible occupancy set. Of 248,387 candidate tetrahedra, 773 have $L_i>U_i$ for at least one hard index and so cannot contain a point of the complementary cap under these certified initial bounds. All other 247,614 cells have a point satisfying all 353 enlarged upper balls at time $.60$, with worst radius slack $5931/Q$. All 33,622 registered actual world zeros also pass the enlarged upper-ball test at this time. The initial hard-ball power calculation has no positive four-site contradiction. [Registered positions](https://github.com/Rogerhu12/math-research-public/actions/runs/47794684186) · [Volume-cell completion](https://github.com/Rogerhu12/math-research-public/actions/runs/47796052825)

## A single simultaneous physical position

Set $\xi=\sqrt{(1-10^{-6})/(1+10^{-6})}$. For any reach lower bound $r$ required of the moving surface, every candidate $Y$ at time $t$ must satisfy, for each hard material $p_i$ and each hard foot $p$,
$$
 2r\sin\!\left(\min\{\xi L_i(x)/(2r),\pi/2\}\right)
 \ \le |Y-F_t(p_i)|\le U_i(x)/\xi,\qquad
 |Y-F_t(p)\pm rN_t(p)|\ge r.
$$
The lower chord follows from the global reach short-chord inequality. These constraints require no parametrization or normal at $Y$. The orientation of the moving hard patch is immaterial to the two signed inequalities. For a finite selected hard bank this is a necessary system for any complementary motion on the fixed metric.

An independent branch-and-bound search examines 1,200 distinct genuine free zero brackets, chosen in separated physical bins among the difficult registered trials. Their distance from every native hard surface point was certified positive, using all 22,529 directed native surface representatives and a bound $.05$ on the hard sampling distance. With 353 pairs of length bounds and 16,386 actual signed normal balls at $.60$, 1,152 searches exclude all of space, 35 supply a point and 13 reach their node limit. The domain of each search contains every upper-ball intersection. A leaf is deleted only if its entire box misses an upper ball or lies strictly inside one of the excluded balls. The box test uses actual squared distances in the integer lattice. This distinction matters because failure of several trial placements alone would give no obstruction. [Genuine material points and complete empty-box search](https://github.com/Rogerhu12/math-research-public/actions/runs/47798824831)

The original bank is artifact $16048586457$, SHA-256 `ef9c17f884e405c91c682de60ccbeb73250275928ccdf08d39d8e316eceae02e`. The complete 1,200-point search is artifact $16050037549$, 6,041,614 bytes, SHA-256 `46f5789b7b39e9e35324416cf647b43d782740721482b4e59f24803d96b102f1`.

## The independent $q=11/10$ initial cap

The larger native disk and its completed cap were constructed and certified independently. The additional native collar has intrinsic width $s(1.10)-s(1.075)=.05456770833\ldots$, where $s(p)=p+p^3/3$. The exact source has 40,019 initial sites. For the present test, 913 directed root queries register the vertices of the proposed paths on its actual zero surface, with zero missing vertices. Each link receives an upward reach price using $.4448$, below the certified initial radius. The initial diameter lower bound from two of the true zeros is $4.425096740722656$; a terminal test radius $r=.442509002685546875$ therefore applies. The nearest raw mesh only proposes paths. Each certificate uses the independently registered zero positions and the physical path lengths.

| Initial and final native labels | Guaranteed free point | Upper paths to $A,B$ | Initial chord lower to $C$ | Strict lens exclusion margin at $.60$ |
|---|---:|---:|---:|---:|
| Original radii $q=43/40$ and $.61q$ | 19953 | $2.331496277,\ .915749817$ | $1.697786712$ | $>.04245$ |
| Corresponding labels at $q=11/10$ and $.61q$ | 19961 | $2.222718659,\ .917159577$ | $1.722796173$ | $>.29640$ |

Both rows use the same three native angles as before. The first point lies within $10/Q$ of $(.4659033203,-.5933900452,-1.9670831299)$ before decimal display rounding. The second lies within $9/Q$ of $(.4659321594,-.5574176025,-2.0102130127)$. Their heights lie below the entire native disk. Among the 295 actually registered complementary points under examination, 176 give a strict certificate with the original labels and all 295 give one with the larger-disk labels. For those two displayed rows the respective weighted sums use $92/128$ and $91/128$ on the center of the second upper ball. The code increases the upper distances by a factor $1.000002$, and decreases the lower distances by the factor $.999998$, before paying lattice errors. These margins also allow an arbitrarily close relative smoothing with the same native hard piece. The necessary test thus fails on this different initial metric even with the original three material targets kept fixed. Run $47803894753$, job $146576690531$, artifact $16050679974$ ($88{,}174$ bytes), SHA-256 `d07381839d1fb2e679ebc7456cc146e15faed47b27d8d25c7047f84b35c568c3`. [Actual point brackets, chains, and sharper finite witnesses](https://github.com/Rogerhu12/math-research-public/actions/runs/47803894753)

## What the hard pair alone forces

For two material points $z,w$ in the native disk put $h=|z-w|$, $s=|(z+w)/2|^2$ and $a=h^2/12$. In every phase the Enneper chord satisfies $d_t\ge h(1+s-a)$. Indeed the exact squared chord divided by $h^2$ is at least $1+|(z+w)^2/4+(z-w)^2/12|^2+2s-2a\ge(1+s-a)^2$. The straight parameter segment joining them has actual length $S=h(1+s+a)$. For $q\le1.15$ and $d_t\le2r\le1$, one has $h<1.12$: the minimum of $x-x^3/12$ on $[1.12,2.30]$ is at an endpoint and both endpoint values exceed one. It follows that $S/d_t\le(1+a)/(1-a)<1.24<\pi/2$ and $S<\pi r$.

The complete Enneper parameter plane is simply connected and has $K=-4/(1+|z|^2)^4<0$. The native disk is its metric ball about the origin, since its radial coordinate is $s(p)=p+p^3/3$. Its two points have a unique minimizing intrinsic geodesic entirely in the disk. Its length is at most $S$ and the magnitude of its spatial curvature in every prescribed phase is at most $2\le1/r$. Schur comparison on that geodesic gives
$$
 d_H(z,w)\le2r\arcsin(d_t/(2r))\qquad(d_t\le2r,\ r\le .5).
$$
Thus the short-chord upper bounds forced by any complete continuation between two *hard* marks already hold on the native disk alone. Taking sums or shortest paths through other hard vertices preserves that conclusion. For a proposed station at fraction $\lambda$ along an unspecified shortest $A,B$ route, the known native minimizing geodesic supplies a station that obeys the resulting upper budgets. Hard-chord lower comparisons also hold at that station in every phase. This explains precisely which datum the fixed-reference obstruction uses: the short route to an actual point of the complementary material. To force that obstruction in all completions one would additionally have to force such a point or a shortcut through the complement by other information.

### Sharp reach of the complete disk, including the rim

Let $q_c$ be the unique solution in $(1,\sqrt3)$ of $q_c-q_c^3/3=1/2$. The reach in $\mathbb R^3$ of the entire closed native disk $D_q$ is
$$
 \operatorname{reach}(D_q)=
 \begin{cases}1/2&0<q\le q_c,\\ q-q^3/3&q_c<q<\sqrt3.\end{cases}
$$
The chord bound above gives injectivity when $q<\sqrt3$. Write $r$ for the displayed value. If $2q<1.12$, then $h<1.12$ immediately. Otherwise the minimum of $x-x^3/12$ on $[1.12,2q]$ is at one of its endpoints; both are at least $2r$. Thus $d_t<2r$ implies $h<1.12$ throughout the larger parameter range. The native minimizing geodesic argument gives $d_H\le2r\arcsin(d_t/(2r))$ for *every pair* in the disk. The characterization of reach by intrinsic distance distortion applies to arbitrary closed subsets of Euclidean space, so this proves the lower bound including boundary points. The two principal curvatures at the interior pole have magnitude $2$, giving the upper bound $1/2$. On the second branch choose the weak pair on the opposite ends of one diameter in the rigid image of the disk. Their chord is $2(q-q^3/3)$ and their unique geodesic goes through the center, with length $2(q+q^3/3)>\pi/2$. Any larger test radius up to $1/2$ fails the same intrinsic-distance characterization. [Boissonnat, Lieutier and Wintraecken, Theorem 1](https://doi.org/10.1007/s41468-019-00029-8)
