# R2145. A strict decrease of the actual maximum at the original initial metric

**Computer-assisted bound.** Use precisely the R2118 coordinates, labels, interval, maps $F_t$ and target $g=F_0^*e$. For $P$ on this fixed domain set
$$
 E(P)=10^6\max_{t,p,v\ne0}
 \left|\frac{|d(P_t)_p v|^2}{g_p(v,v)}-1\right|.
$$
A continuous change of scale at fixed time gives a new motion $G$ with
$$
 E(G)\le .8019<.802<E(F).
$$
Both extrema refer to the actual continuous maps. The improvement follows from changing the positions.

## Two motions

At the nodes $j/128$ take the scalar trial of R2137. Define $h_j$ by rounding its value multiplied by $10^{-6}$ to the nearest multiple of $2^{-42}$, using the binary64 operation in scaled_source.py for the definition. Interpolate these dyadics linearly in time. The computed controls satisfy $h_0=0$ and $|h_j|<.2\cdot10^{-6}$. Set
$$
 G_t=\sqrt{1+h(t)}F_t .
$$
These are embeddings, continuous in spatial $C^2$, with the initial position unchanged. Put $m=\sqrt{1-.2\cdot10^{-6}}$, $M=\sqrt{1+.2\cdot10^{-6}}$. R2118 gives
$$
 \begin{aligned}
 D_0&<3.3068,\quad \inf_t {\rm reach}(G_t)\ge .3308m>.33079,\\
 \delta_{\rm mat}&>1.3751-.7102M>.66489,\\
 \delta_E&>1.72m-1.6534>.06659 .
 \end{aligned}
$$
Here the displacements use opposite pairs at the waist and at the final shoulder. Both tests allow the full Euclidean group.

For the old motion take the single material label
$$
 x=1509744965565/10^{12},\qquad
 \tan(q/2)=818257581/1073741824,\qquad t=125/128 .
$$
The determinant of $F_t^*e-(1-.802\cdot10^{-6})g$ is strictly negative. The calculation old_witness.py uses rational quintic interpolation in this interior shoulder cell, the rational half-angle recurrence through order 25 and the R2118 weights at local parameters $0$ and $29/32$ of slabs one and three. This supplies the strict lower bound independently of angular or temporal gridding.

## Upper bound for the changed motion

Use the R2118 matrix calculation with its $H_h,C_h$ written here as $H,C$ at each radial control. The subscript here denotes a Bernstein index, separate from the scale shift $h(t)$. The rounded scale controls have a common dyadic denominator, and their extrema on each time subinterval are attained at its endpoints or at interior knots. On depth at most eight, a denominator $2^{50}$ suffices for these values, which are computed exactly by dyadic linear interpolation.

Write $\epsilon=.8019\cdot10^{-6}$. At each homogeneous time control $(Z,w)$ for $C-H$ on the current subinterval, check the same two positive diagonals and determinant threshold as in R2118 on
$$
 \big(\epsilon+i b_i\big)H+i(1+b_i)Z/w
 -\big(.00075\cdot10^{-6}T+1.5\cdot10^{-9}\big) I ,
$$
where $i=\pm1$, $b_+$ is the minimum of $h$ on the subinterval and $b_-$ the maximum. Here $T$ is the upper trace bound of R2118 on the given radial control at the 4096 angles.

After the positive time combination the expression before the shift becomes $\epsilon H+i[(1+b_i) C-H]$. The original R2118 grid comparison gives $C\succeq0$ at each such angle and time, already **before** the radial combination, because the two original bounds imply $H\succeq0$ and $C\succeq(1-.99999\cdot10^{-6})H$. Replacing $b_i$ by the same $h(t)$ for the two signs can only increase their matrices. They now sum to $2\epsilon H$. The angular estimate of R2118 applies without changing the degree, since $h$ is independent of angle. In detail, each directional quadratic form on a unit vector, minus $\epsilon T$, has angular degree at most 50. At the 4096 angles its absolute value is below $(1-.00075)\epsilon T$. Multiplication by $\sec(50\pi/4096)<1.00075$ still leaves it below $\epsilon T$. Positive radial combination, reflection and the polar limit prove the stated upper bound.

The rational radial conversion drops only vanishing parity components and unused rows. Retain the R2118 entry allowance $6\cdot10^{-11}$ and initial weighted numerator allowance $1.3\cdot10^{-10}$. With $u=2^{-53}$, at most 400 pair averages along a path give relative weight error below $860u$ and numerator error in exact weight units below
$$
 1.3\cdot10^{-10}+871(800u)<2.1\cdot10^{-10}.
$$
As $|Z/w|<871$ entrywise, division and assembly of both scaled expressions keep the total below $4\cdot10^{-10}$ per entry. Even with different $b_i$, the sum of the computed shifted diagonals in each coordinate is bounded above by
$$
 2\epsilon\cdot10+.4\cdot10^{-6}(871+10)+10^{-8}<.01 .
$$
This uses the trace bound and positivity of $H$ from R2118. On a pass each shifted diagonal is positive. Thus the determinant comparison again loses less than $10^{-14}$ in the lower eigenvalue. Twice the entry error and these rounding losses fit inside $1.5\cdot10^{-9}$.

Of 1728 pairs of a radial cell with a time slab, the first pass settled 1718. The only open pairs were on the shoulder, cells 168 through 177 with indices starting at zero, all on the last time slab. On these ten cells convert to the two radial halves by the exact substitutions $s\mapsto(j+s)/2$, $j=0,1$. Rebuild the initial radial reference on the corresponding halves. The new radial Gram controls are the de Casteljau subdivision of the original ones. Thus the positivity of $C$ used above still follows from R2118, whose proof extends each radial control to all angles.

Use 8192 angles with $\sec(50\pi/8192)<1.00019$ and replace the two shift terms by $.00019\cdot 10^{-6}T+10^{-9}$. The upper time depth ten requires at most 500 pair averages. Here $2^{52}$ suffices for the common denominator of the interpolated scales. The relative weight and numerator allowances become $1060u$ and $2.3\cdot 10^{-10}$ respectively. After division and signed assembly the entry allowance remains $4\cdot10^{-10}$. Thus $10^{-9}$ suffices on this pass. Fifteen of these twenty half cells passed.

For the five remaining halves, both halves of cells 174 and 175 and the first half of 176, use 32768 angles, depth at most twelve, angular term $.000012\cdot10^{-6}T$ and rounding reserve $1.70\cdot10^{-10}$. Now $\sec(50\pi/32768)<1.000012$. Scale interpolation is still exact, since its integer multiples of $2^{-54}$ have fewer than 40 significant bits. The determinant threshold is $10^{-25}$, retaining the same eigenvalue rounding allowance.

To justify the smaller reserve, on this pass the checked derivative control entries have modulus below 5. The same $2\cdot10^{-13}$ coordinate allowance gives dot product error below $6.2\cdot10^{-12}$. The sum of absolute weighted products is below 76. Including the R2118 normalization and accumulation bound of $350u/(1-350u)$ gives Gram entry error below $1.1\cdot10^{-11}$. The initial difference is below 152 in modulus. The homogeneous starting allowance is therefore below $2.31\cdot10^{-11}$, and the 600 averages add at most $153(1200u)$. The weight error stays below $1260u$. Hence each final entry allowance, including the division and assembly operations, is below $7.5\cdot10^{-11}$. Twice this plus $10^{-14}$ fits inside the reserve. All five halves passed. In fact their highest visited time depths were 7, 7, 7, 7 and 5, and the largest derivative entry had modulus below 1.359.

This establishes one strictly improving step for the original metric. It supplies no rate of decrease for further steps.

## Reproduction

Use the R2118 motion file and the R2137 linear_clip.npz. Restore [the three programs](../notes/r2145-161.json) with the R1839 loader. Export topics/visible-flex-larger-amplitude/scripts/current-matrix-launch.json at revision cb7ae7ead55d0bc6534eafa8f603c4a928daa832 as prior.json. In Python 3.11 with NumPy 2.2.6 and python-flint 0.8.0 run scaled_source.py and old_witness.py. From each directory piece0 through piece3 run ../scaled.py with SECTION equal to its index, one BLAS thread and the R2118 C++ options. Run summarize.py in the parent directory. Run 48839791854, job 150176313933, artifact 16552483192. The SHA-256 of scaled_all.json is `e1f4602306b6d8c3258597ff2181040de3d175457f4471fb376176f981a7371e`.

Use [the second pass](../notes/r2145-164.json) on the same files and the preceding scaled_all.json. After running scaled_source.py, run refine.py, execute the four sections as above and use tally.py. Run 48841940677, job 150183995326, artifact 16552213896. The SHA-256 of half_report.json is `6301793cbb5e1f77a3653192dfc981b6030434897170bd1aeceecdf22f4b1ff3`.

For [the last five halves](../notes/r2145-167.json), apply five.py to the output of refine.py with the preceding JSON files available. Run the sections as above, then check.py. Run 48843654372, job 150190052988, artifact 16555400275. The SHA-256 of final_five.json is `96bcb89309be0e85b645f1c8572e836f3841131bedf9aaeec83f6a83e4666c68`.
