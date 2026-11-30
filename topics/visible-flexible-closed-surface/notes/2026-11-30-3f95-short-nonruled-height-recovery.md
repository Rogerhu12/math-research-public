# Physical height and planar recovery for the complete nonruled gripper family

All calculations here use the original R407 mean of the 48 native first fundamental forms at fixed material coordinates. The large-displacement experiments use two different physical starting surfaces.

## Prescribing both endpoint poses on the cooriented .008 wings

Run 46474947116, job 142046476015, restored the earlier f7bb and 6371 complete height and planar coefficient arrays by their SHA-256 digests. It moved the gripper centers in the shell frame to the actual values of `3f95_strong_unequal_packet_shifted_nonruled_grip.cjs` with its 200 fit samples and 64 radial intervals. The material point was $x=0,y=.005$ in both sources. The complete gripper went through common translations. For each endpoint the code prescribed six successive fractions of the spatial displacement and solved for the remaining scalar heights and planar coordinates using the corresponding conditional linear systems. The code checked the selected three-coordinate grip translation to $3\,10^{-10}$ at every substep.

| Phase | .008 original $(Y,Z)$ | Reached $(Y,Z)$ | Final independent Gram, ppm | Final independent $\max |\kappa|$ |
| --- | --- | --- | ---: | ---: |
| $0$ | $(.005001474680686262,-.0002143902899415708)$ | $(.0050023312340168975,-.00011906001706098025)$ | 16.659164 | 9.743730 |
| $\pi$ | $(.004997886863466457,-.0000021512088918785803)$ | $(.004999404385854918,-.000038966374607947485)$ | 27.773217 | 10.064134 |

The endpoint far-bottom support was .05631935263875224. Both final fields exceed the proposed curvature threshold. The first phase at one sixteenth of the prescribed motion reached 5.057410 ppm with sampled curvature 9.030024. The two full-pose coefficient hashes are 8c795fccd197ea138a41651a8e113ea5260ecee7e2bef79e5135ebe1afa93808 and 13158a8dc1cb38a7760ba2e83d14937bf3d5e07ec27fe6636a664daa83ba2e6e. The producer stores their controls in the job log. See [the conditioned physical height solve](../scripts/3f95_short_cooriented_conditioned_height.py), commit `7eb8295966666341666f2cb37c770583b7398af3`.

## Starting with the entire spatial gripper and both physical wings

The new parent uses the two-dimensional quintic position from `73be87e9fa043fe468f87a9d929ab9455dbeaddc`, with settings $(64,160,200)$. Its six jets are those of that position. Its physical gripper and outside shell are clamped through order two. The height correction and the two planar coframe projections use 649 scalar basis functions, each vanishing on the entire grip and at the shell junction. At each active physical curvature eigenline let $T=lV+mU$ have unit length, $B=l^2X_{xx}+2lmX_{xy}+m^2X_{yy}$, $N$ be the unit normal, $B_t=B-(B\cdot N)N$, and $J=|V\times U|$. Differentiating the normal curvature in this fixed material direction gives
$$
 \delta\kappa=N\cdot\delta B+
 [(U\times B_t)/J-2\kappa lT]\cdot\delta V+
 [(B_t\times V)/J-2\kappa mT]\cdot\delta U .
$$
The optimizer uses both signed principal-curvature directions and both signed metric eigenlines. It evaluates each candidate as an actual height and two actual planar coordinates on both full fitting grids.

Run 46475346331, job 142050223162, frozen source `325799bae9a4a9a7592803794403bb6e6f65b1bc`, accepted three physical corrections at each of five phases. The third spatial grid had $345\times322$ points.

| Phase | Parent peak, ppm | Final peak, ppm | Final physical coefficient SHA-256 |
| --- | ---: | ---: | --- |
| $0$ | 495.532441 | 99.953045 | 415265ed792cfc8f1d65527d5c5c650ed96e1cec76f392ee528aa97dd4612063 |
| $\pi/4$ | 282.853774 | 31.977679 | c4c6f1ba849e3ad2d63dc968852f04bdcb8a7180c9a8215e084864549002b1c8 |
| $\pi/2$ | 404.761330 | 85.158859 | 5a5743b404ca8feca61e04b059fb0c9e714d15bfb67ce12ac261055057675062 |
| $3\pi/4$ | 81.647713 | 29.822368 | 14ae789474b4c747ad3517a5355b2503d2f41c24f48bedf9829e44d17637c154 |
| $\pi$ | 506.130059 | 48.141148 | ea0474015b636515b3fdc8217c7b3754440f6ef65412b7d11849bbb356086dbd |

The separate nine-phase observation found a larger interpolated error at $t=3\pi/8$, $(x,y)=(.0072,.01973257142857)$. The family peak on these nine complete grids grew from 506.130059 to 565.343892 ppm. The largest observed child curvature was 8.502203 and its endpoint support was .05631924987014. These comparisons are numerical. The physical controls and all observations are reproducible with [the full spatial parent and scalar height solver](../scripts/3f95_short_nonruled_height_curvature.py).

## A necessary bound for every recovery of planar coordinates at a prescribed height

Take a fixed longitudinal material line and a transverse subinterval of width $w$ whose ends have prescribed planar positions, separated by distance $D_p$. Fix the entire height function $Z$. If an embedding has relative metric error at most $\epsilon$, its planar arclength along the interval must be at least $D_p$ and at most $\int\sqrt{(1+\epsilon)G-Z_y^2}\,dy$. Concavity of the square root and Cauchy--Schwarz give two necessary inequalities
$$
 \epsilon\ge
 \frac{D_p-\int\sqrt{G-Z_y^2}\,dy}{\int G/(2\sqrt{G-Z_y^2})\,dy},\qquad
 \epsilon\ge
 \frac{D_p^2/w+\int Z_y^2\,dy}{\int G\,dy}-1 .
$$
The second expression is a convex quadratic function of every clamped scalar height coefficient. On the actual parent at $x=0$, quadrature of order six over every spatial quintic knot interval gave 264.220939 and 264.191284 ppm on the initial left wing, and 269.799340 and 269.762902 ppm on the final right wing. With freely variable height the three-dimensional endpoint chord test gave negative excess on both wings. These quadrature values carry no directed error certificate. The calculations are directly reproducible with [the transverse physical height budget](../scripts/3f95_short_nonruled_plane_height_budget.cjs), commit `60e82ae018431012f05f93cb79467403dd312d63`.
