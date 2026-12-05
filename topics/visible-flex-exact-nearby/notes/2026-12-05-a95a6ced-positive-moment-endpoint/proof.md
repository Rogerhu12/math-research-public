# A positive meridian homotopy at the frozen complete mixed rim

The negative disk, including its exact mixed trace, is the frozen $p=0$ disk of [R407](../../results/R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md). The parameter below changes only the positive meridian. All curvature moments use the normalized average over material angle. This note records the individual checks needed to determine the sign of the first nonconstant circular moment at the far endpoint.

## The radial data

Write $u\in[0,1]$ for the external parameter, $y$ for inward arclength starting from the common uncut root and $a,v=a_y$ for its rotational metric. The initial radius and slope are exactly those computed by the frozen R395 recurrence. Put
$$
 c=.325-.041u,\quad w=.2225+.0055u,\qquad
 P=(6.7+8.3u)y+4y^2+(90-130u)y^3.
$$
Use the R395 cutoff $S$, the quintic smoothstep continued by constants and convolved in its normalized coordinate with the fixed symmetric probability mollifier of support $[-10^{-12},10^{-12}]$. The same mollifier is used throughout. Define
$$
 W=S((y-.015)/.16),\quad E=1-S((y-c-2.5w)/(.8w)),\qquad
 K=(1-W)P+W[.025+A E\exp(-((y-c)/w)^2)] .
$$
The amplitude $A$ is selected by $a_{yy}=-Ka$ and $v^2+.025 a^2=1$ at $T=1.06$, on the branch with $a(T)>0$ and $v(T)<0$. The curvature is already constant on a neighborhood of $T$. The sphere continuation gives one smooth regular pole and meridian length $L=T+\arcsin(\sqrt{.025}\,a(T))/\sqrt{.025}$. The start $u=0$ is exactly the original positive R395 meridian.

The [family checker](../2026-12-05-a95a6ced-positive-moment-metric-family.mjs) subdivides $u$ into 512 closed intervals and $y$ into 10,600 intervals of length $10^{-4}$. All decisions use 30-place outward integer arithmetic. A rough floating calculation chooses only the centers of amplitude brackets. On each parameter interval it separately integrates the low and high amplitudes and the entire amplitude bracket. For the latter it also integrates
$$
 g_{yy}=-Kg-K_A a,\qquad g(0)=g_y(0)=0,\qquad
 \partial_A(v^2+.025a^2)=2(vg_y+.025ag).
$$
The value and first derivative of both solutions use Taylor expansions through order two and the enclosure of their third derivatives over the entire radial cell. For the first derivative the required third time derivative uses $K''$ and $K_A''$. The explicit trial rectangles are checked by first exit. The reported signs for the two fixed bracket ends and positive lower bound for the amplitude derivative over the whole bracket give one continuous solution on each parameter interval. Neighboring rational brackets overlap. At their common parameter their union is an interval with strictly positive derivative, so the roots agree. The first bracket is checked to contain the previously selected R395 amplitude.

Each parameter cell also checks $4K-(K''+vK'/a)/K<7.34^2$ wherever $K>0$, $L<1.690$, $a(T)>.56$, and $v^2+a^2K<5.5$ on $[0,T]$. The comparison at the zero of $K$ uses the nonnegative Laplacian numerator where available. The curvature for $y$ immediately above zero is the displayed polynomial with positive linear coefficient. On the constant spherical tail $v^2+.025a^2=1$. Along the selected branch $a>0$, $v$ decreases until the pole, and $|v|<1$ in the open disk.

## The true positive Dirichlet disks along the path

The tighter common boundary box is
$$
 \operatorname{osc}Q\le.217,\qquad |Q'|\le.237,\qquad -1.16\le Q''\le1.07 .
$$
R407's certified donor $Q_*$ lies inside this box, including in the essential derivative sense. Its signed 384-term dyadic approximation lies inside too by the three true difference estimates in R407. The second R399 barrier proof applies with $m=1.07$, $M=.237$, $Y=.21$, $P_{\rm lower}=4-2y$, and an increasing comparison $p$ started at $.20$. The radial checker evolves
$$
 \tau'=(a^2p)^{-1},\qquad
 p'=.02+\frac{m}{a^2(1-2m\tau)}
       +\frac{v}{ap}\left(a^2K+\frac{M^2}{a^2}\right).
$$
On the full collar it checks $a>1$, $0<v<1$, $\tau<.405$ and $\tau_{\rm lower}<.044$. The two potential gain margins at $Y$ exceed $.228$ and $.26$, both strictly above $.217$. The lower Hamilton--Jacobi potential has a strict differential sign since $-2<-1.16$. Continuous dependence on the starting radius makes both endpoint inequalities uniform on sufficiently small regular crops. The HJ boundary comparison consequently gives $p(\epsilon)\le a_\epsilon C\le4-2\epsilon$. Together with $|B|\le.237/a_\epsilon^2$ and the true crop curvature tending uniformly to zero, this bounds its boundary trace below $3.8$. At an interior maximum R395's cofactor inequality bounds the trace by $7.34$. Fixed-crop continuation, elliptic uniqueness and passage to the complete fixed mixed rim are then exactly the arguments of R399. These require the family check on every one of the 512 parameter bands.

For fixed boundary $Q_*$ each weak circular moment varies continuously with this radial parameter. Normalize $q$ to zero at the pole. The shape bound implies $|q|\le 7.34\,r^2/2$ at meridional distance $r$ from the pole, since $|q_r|\le7.34\,a\le7.34\,r$. Uniform concavity gives $a\ge (a_*/1.690)r$. In the full Green formula of R399 the integrand $q(\phi''+(v^2+a^2K)\phi)/a^2$ is therefore bounded uniformly for every fixed smooth test $\phi$. An interval of pole length $\delta$ contributes $O_\phi(\delta)$ uniformly. Away from this interval compactness of the normalized primitives and local strict ellipticity give a subsequential limit. Its boundary primitive has the specified angular variation, and the maximum principle and the pole normalization give the unique interior tensor and primitive. Uniform convergence up to the rim follows from the common Lipschitz bound. The integrated Green formula, followed by $\delta\downarrow0$, gives continuity for the tested circular moment even at the limiting parabolic root.

## Endpoint at $u=1$

At this endpoint the near-root polynomial is $15y+4y^2-40y^3$ and the center and width are $.284$ and $.228$. Independent energy enclosures at $A=3.423640952$ and $A=3.423640961$, using the full mollified profile and 21,200 cells of width $1/20000$, strictly bracket unit energy. The two exact upper and lower energy endpoints nearest one are respectively $.999999997074768533123032041646$ and $1.000000003073955148121936121298$. This bracket is within the final family bracket.

The [selector](select.mjs) reads pinned sources and applies the [endpoint patch](metric-and-collars.patch). It solves a numerical design problem with the complete 384 prescribed harmonics, 416 output harmonics, 1,300 radial intervals, and 38 relaxed iterations. The resulting two byte-selected trial files have SHA256 values

- root field, `0cd4569d6865b087ec27ee4441cc4c0e7c8da14713a056479713e9b2225f3baa`
- annular field, `0d6e284fbf5efe32ea95d7411729f5176dbf0fa642a7d11cfa3b94c3a63fd43e`

Run `node select.mjs /tmp/positive-end design` from this directory. Subsequent arguments `amplitude`, `root`, `polar` and `shard j 12` check distinct parts using the selected files. The comparison programs recompute the entire positive endpoint metric in interval arithmetic. The third cutoff derivative is bounded over the convolution-enlarged cell, with zero included at each endpoint of the unsmoothed polynomial. The constant sphere is known from $y=1.03645$ onward. The inner positive pressure comparisons use 870 Hermite nodes and 2,607 weighted segments. The polar comparisons for this selected sphere give strict margins greater than $3.9543\cdot10^{-6}$ and less than $-3.8896\cdot10^{-6}$ respectively. The root trial uses the exact negative $a_*^2 b_n/n$ primitive at zero, with $P\pm(.00135-.014y)$ and comparison circles at $.02$ and $.065$, totaling 120 closed root cells. The new root and annular test use the signed Laurent and jet identities of the [original verification](../2026-12-05-a95a6ced-root-moment/proof.md). The enlarged angular projection has at most 416 nonconstant entries, forcing root products of degree at most 1,664 and annular products of degree at most 1,248. The positive and negative endpoint signs each require all assigned segments and terminal crossings.

For an accepted root band $|a_*C[Q_{384}]-P|\le.00135$ its error in the normalized $\cos(2\theta)$ test is at most $2(.00135)/(\pi a_*)$. The first nonconstant real pressure coefficient in the root file is $-.10654087379638563$. In R408 use a gnomonic disk of radius $.55$, contained in the new spherical cap by $a(T)>.56$. With $H=7.34$, $W\le5.5$ and $L<1.690$ its altered $\beta$ is below $4363.301207$, the regular annular integral is below $3.810846$, and the normalized second-moment transfer coefficient is below $6655.917803$. Using the already certified $\operatorname{osc}(Q_{384}-Q_*)<1.823609\cdot10^{-8}$, the two positive-side fees are below $.000747480536$ and $.000121377917$. Subtracting the rigorously enclosed donor moment from R407 then gives the conditional strict difference
$$
 \langle(C[Q_*]-C_*)\cos(2\theta)\rangle>.0000667763041 .
$$
The [scalar checker](weak-fees.mjs) performs this arithmetic on the selected root pressure coefficient. At the time of source publication the complete set of 512 radial bands, 120 root cells and 2,607 annular segments was still being validated. The stated lower bound depends on those checks. A change of sign against the original endpoint would fix one independent circular moment along the path. Equality of every circular moment is still required at a single parameter before the seam closes.


## Improved transfer on the fixed interior annulus

[R414](../../results/R414-interior-energy-transfer-of-the-full-weak-circular-response.md) bounds the normalized second-moment difference for the two genuine fixed-metric disks by $232\,\operatorname{osc}(Q_{384}-Q_*)$. Its interval $[.18,.43]$ lies inside the altered disk's regular Gaussian core and has $K>1.97346$. With the family's certified shape bound, this gives a transfer cost below $.00000423077288$ (allowing equality at the product of the published rounded bounds). The pressure and donor terms of the selected trial calculation are unchanged. Replacing its spherical transfer fee by this independently proved interior bound increases the conditional true endpoint lower sign margin to $.0001839234473$. The selector uses Node 24.22.3 to reproduce the two declared trial files. A first public run on the runner's Node 22.23.5 stopped at the root hash check before any signed comparison.


## Completed whole-parameter radial and mixed-chart certificate

All eight residue classes of run **47473717635** succeeded on the parameter source SHA256 **1932e35a6be20ff830dab1cd1cd84446a0f959d408cef66cb96412635194f0f3**. In order of residue $0$ through $7$ the job IDs are 145528104612, 145528104572, 145528104680, 145528104651, 145528104608, 145528104625, 145528104382, 145528104717. Each covered 64 closed parameter intervals and all 10,600 radial cells in each. Their 30-decimal fixed-point extrema, rounded outward here, give
$$
 \begin{aligned}
 &E(A_-)<.9997970,\qquad E(A_+)>1.0002031,\qquad \partial_A E>.7516407,\\
 &\sup(4K-\Delta_gK/K)<53.733778,\quad L<1.686609,\quad a(1.06)>.5696368,\\
 &\sup W<5.385333,\quad \int_0^{1.06}a^{-2}dy<1.220676,\\
 &\tau<.387567,\quad \tau_{\rm lower}<.038415,\quad
 I_{\rm upper}-I_{\rm rot}>.2556281,\quad I_{\rm rot}-I_{\rm lower}>.3107344 .
 \end{aligned}
$$
Here $E(A)=a_y(1.06)^2+.025a(1.06)^2$. Both adjacent bracket overlap and inclusion of the original amplitude at $u=0$ were checked. Thus every real $u\in[0,1]$ has the stated genuine positive metric, all the strict R399 mixed disks for the common box, and a true limiting disk carrying the same complete frozen $Q_*$. Its shape bound is $7.34$. The complete Caccioppoli transfer of R414 consequently applies throughout this whole homotopy. The fixed-profile regularity and compactness argument of R413 applies uniformly because the metrics vary over this smooth compact family with a simple parabolic start and common strict radial conditions. In particular these caps have an actual classical continuous circular row at the limiting root. Complete agreement of their circular rows with the frozen negative one remains to be established.

Run **47476176188** on Node **24.22.3** independently reproduced both displayed Q384 trial hashes and the identical four energy endpoints in its selector job **145536071650**. Its full signed root and annulus comparisons are separate from the preceding meridian and existence conclusion.
