# R3305. A 1.72 ppb bound for the 27-position W13 motion

Keep the R3293 and R3289 motion unchanged. The full relative Gram price against $g'$ of R2698 is below **1.72 ppb**. Outside piece 13 the price is below **1.55 ppb**. This keeps the two accurate intervals, prescribed maps and neighborhoods, R3082 amplitude, spatial $C^2$ continuity and full reach $>.3307$. These are tighter bounds on the same maps. No extra refinement or decrease of the true peak is asserted.

## Charge the cross term in the material norm

Take $V,L$ from R3362. On the shoulder the quantity $S$ in zero-based column 9 of each SURFACE_SLAB array in [run 49102898850](https://github.com/Rogerhu12/math-research-public/actions/runs/49102898850) is the maximum measured Frobenius norm of $dV$ after the R3362 frame change. Indeed scan accumulates both transformed columns in mass and outputs the square root. Use all the R3362 report hashes, jobs 151044841857 and 151044841859. On 13 we have $S<.3746\cdot10^{-6}$ and on all 26 pieces $S<1.398\cdot10^{-6}$. In both cases the upper bound for $\|dV\|_{g'}$ on unit vectors is
$$
 \sqrt{1.262\cdot1.62/.9782}\,(S+10^{-13}).
$$
To see this, apply R3362 spatial norming to the transformed Gram of $dV$ alone. Its two factors have radial degree at most 5 and angular degree at most $87+16$ after the frame. The reference defect including losses is below $.0218$ by column 8 and R3362. The displacement arithmetic of R3362 costs below $2\cdot10^{-16}$ in norm, with the slack covering the six squares and square root. Next fix any material unit vector and apply the time multiplier of R3362 to its squared image length. The degree 16 polynomial fits those nodes even on pieces 8 and 13 after multiplication by the squared denominator of degree 32. Neither extension of the displacement square needs a background approximation.

Thus $\|dV\|_{g'}<.55\cdot10^{-6}$ on shoulder 13 and $<2.1\cdot10^{-6}$ on every shoulder. For $D=Y_*-Y_R$ the polarized cross term costs at most
$$
 2\cdot10^9\|dV\|_{g'}\|dD\|_{\rm chart}/.22476,
$$
below $.0064$ ppb on 13 by R3275's $1.29\cdot10^{-6}$, below $.032$ on all shoulders by R3179's $1.69\cdot10^{-6}$, and zero on the fifteen R3203 intervals.

## Lower radial degree in the transfer

On shoulder 13 use the same job. SPECTRAL_COMBINED is below $.007624$, and the measured transformed increment difference in column 7 is below $.207402$ ppb. In this difference the pure spectral square cancels. Apply R3203's first approximation with degree 19. The entry error is below $35^3\cdot3\cdot10^{-16}<1.3\cdot10^{-11}$. Both polarized terms at both times together cost less than
$$
 4(4.81)^2\sqrt6(1.3\cdot10^{-11})(4.13\cdot10^{-6})<3\cdot10^{-14}
$$
by the frame and ordinary displacement bounds of R3362. The radial degree is now at most $19+5$ and the angular degree at most $131+87+2\cdot16$ by the array widths 132 and 88. The reflection parities are unchanged. Hence the numerator multiplier is below
$$
 \sec(24\pi/160)\sec(250\pi/1344)<1.35.
$$
Keeping R3362's original reference estimate and charging truncation on the grid and after extension gives a transfer price in ppb below
$$
 1.262\left(\frac{1.35(.207402+.001+.00003)+.00003}{.9782}+.000201\right)+.000201<.364.
$$
Consequently the price of $L$ there is below $1.00004(1.348765)+.364+.0064<1.72$.

## Other intervals and interfaces

On shoulder 9 column 13 in job 151044841859 gives transfer below $.356$. Hence R3227 gives $1.00004(1.156)+.356+.032<1.55$. The other nine changed shoulders excluding 13 and 9 have B price below $.891$ by R3227, and the fifteen unchanged ones below $.84$ by R3203. Use R3362's $.591$ transfer. On all disks use R3179, R3227 and R3275 with R3362, giving below
$$
 1.00004(1.156)+.073+2\cdot10^9(.000000314)(.00000169)/.22476^2<1.26 .
$$

The surviving R3249 live supports with $c=.55$ and R3289 right chord with $c=.25$ stay below $1.55$ using that price in R3245 outside piece 13. The left support at $.622$ uses piece 12. The right chord at $s_3$ and the left chord of R3293 lie inside 13 and cost below $1.363,1.001$ by R3265 and R3293. All intervening supports there have been removed. The R3126 terminal interval costs below $.409$. Thus the estimates hold on the whole movie.
