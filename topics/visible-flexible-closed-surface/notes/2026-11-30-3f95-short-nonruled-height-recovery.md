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

## Seventeen actual physical phases and thirty-three independent observations

Run 46477479819, job 142055437195, independently restored the five labelled $649\times3$ control arrays from the earlier run and formed their original smoothstep interpolant $C_5(t)$. On 17 phases it accepted 51 new positions. It interpolated *increments relative to $C_5$*, so the new field at every phase is the original $C_5(t)$ plus the interpolation of 17 genuine increments. Eleven accepted moves came from matching the transverse height energies with the complete gripper and rim clamped. Thirty came from signed metric and curvature directions, and ten from the weighted least-squares direction.

The original and new positions were measured at identical $345\times322$ material sites and 33 phases. The original maximum on this finer observation was 950.202032 ppm. The new one was 344.562027 ppm at $t=13\pi/32$, $(x,y)=(-.13931288235294,.02825471428572)$. At the 17 fitted phases the maximum on the independent spatial grid was only 59.894469 ppm. Thus the phase interpolation remains material to the reported family maximum. The largest observed curvature over all 33 phases was 9.022834, and the endpoint far-bottom support was .05631924987014. Neither curvature nor Gram has yet been enclosed over every point and phase of this family.

Reproduce with [the transverse height and coframe solver](../scripts/3f95_short_nonruled_transverse_height_energy.py) at `dc09c71e25695f1a647aafe37a07db00491854db`, with arguments `--previous PREVIOUS_JOB_LOG --n 7 --steps 3 --phases 17`. Each selected physical coefficient array was printed with its SHA-256 digest. The final 17 digests are separately bound in [the continuous per-phase physical update](../scripts/3f95_short_nonruled_continuous_phase_positions.py) at `2aae1f353e8373086967dfad268a8a5f3900c962`.


## The 65-phase physical update

Run `46482238569`, job `142072367980`, used scientific tree `2aae1f353e8373086967dfad268a8a5f3900c962`, workflow `301a17e7a0d3a8098a333a279ca2e243af614cc2`, and request `73f186392e6fa430b2a3e6432d18d744c6e9accc`. The runner restored both original job logs and verified the final five and seventeen coefficient arrays against their recorded hashes. At the seventeen nodal phases no additional step was taken. The incoming and outgoing 65-phase arrays match byte for byte at those nodes. The binary64 reconstruction $C_5+(C_{17}-C_5)$ has a different hash from the originally stored $C_{17}$ at every node. An independent little-endian replay matched all seventeen reconstructed hashes, with maximum coefficient difference $2.711\times10^{-20}$ from the historical arrays. The separate nonzero curvature and Rayleigh line fixture passed before the physical solve.

Across 48 intervening phases, 139 nonzero physical line steps were selected. The independent $345\times322$ spatial grid recorded decreases at 47 of these phases. Over all 65 phases the maximum fell from 344.562026110 to 87.086644616 ppm on the same fixed R407 target. At the old maximum, $13\pi/32$, the observation fell to 55.915769775 ppm. Its final coefficient hash was `4309d4c9c1b57dff8063dd9450ac60b86b43c94a3ff7bb55c53b6dd378debc23`. The new maximum occurred at $37\pi/64$, $(x,y)=(-.11343,.00263285714286)$, with coefficient hash `8004b1767d31ae54829ce13062509b0508b5834b751d9c9ef4ec2023e00f90f2`. At the seventeen zero-step phases the independent-grid maximum was 59.894468462 ppm.

The finer phase grid also found a curvature of 9.085274221 at $3\pi/64$ in the incoming family. All four line steps there returned zero. At $2\pi/64$ the independent spatial observer found 9.033482869 after the update, above the two training grids' 9.033 limit. The endpoint far-bottom support comparison was .05631924987014392. These observations leave the full curvature and reach checks open for this position family. A direct interpolation of the complete physical anchors is a separate family on the same target. Its solver and material-time variance calculation are in [the complete-position interpolation source](../scripts/3f95_short_nonruled_physical_position_interpolation.py).


## Interpolating the actual positions

The [direct-position worker](../scripts/3f95_short_nonruled_physical_position_interpolation.py) read the seventeen original control arrays directly. Run `46486425639`, job `142087197668`, used scientific tree `64952e1a7ee710fcb1b42c2ee4d3347045718e80`, workflow `ca929eae8d562ce33f21a3149c6b35fa8b80ddf3`, request `4163e19431fcf025d915e5eb72f95e0c8565f53a`. In the common static shell frame, interpolate two complete endpoint positions and add
$$
 \chi(x,y)(y-.005)\left[e_{(1-s)\alpha+s\beta}-(1-s)e_\alpha-se_\beta\right],
 \qquad e_\theta=(0,\cos\theta,\sin\theta).
$$
The $C^2$ cutoff equals one on the grip and vanishes with two spatial derivatives near or along the outer rim. Thus the material grip is a rigid plane at every time and the outer shell remains attached. The third-grid maximum absolute mismatch over all six grip jets was $1.12\times10^{-16}$ at 257 phases. The largest sampled absolute principal curvature was 8.880781428. The endpoint far-bottom displacement bound stayed .05631924987014392.

For the uncorrected position chord the tangent Gram matrix equals the affine interpolation of endpoint Gram matrices minus $s(1-s)(dX_1-dX_0)^T(dX_1-dX_0)$. The remaining rotation arc differs from the chord by at most $(\beta-\alpha)^2/8$. Applying these bounds on each of sixteen subdivisions per interval gives a floating-point full-time estimate at the 111,090 actual material nodes. The largest observed error was 364.956347 ppm, and the time estimate was 366.376536 ppm. The largest interval runs from $6\pi/16$ to $7\pi/16$. The neighboring tangent variation makes the direct seventeen-state path worse in metric despite the favorable curvature values. Intervals 0–4 and 11–15 all had observed metric maxima below 41.701 ppm. These time estimates use finite spatial observations and ordinary floating-point evaluation.
