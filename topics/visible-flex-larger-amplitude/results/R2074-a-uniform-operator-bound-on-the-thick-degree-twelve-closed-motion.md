# R2074. A uniform 22.75 ppm operator bound and macroscopic displacements on a thick closed motion

**Computer-assisted proof.** A strongly spatially $C^2$ motion of the closed sphere with the independent spatial half-turn satisfies
$$
      (1-\epsilon)g_0\le g_t\le(1+\epsilon)g_0,\qquad
      \epsilon=22.75\cdot10^{-6}
$$
for all times on the whole domain. It has $D_0<3.3055$, $\delta_{\rm mat}>.6649$ and $\delta_E>.10725$. The same sphere is embedded at every time with
$$
          \inf_t\operatorname{reach}(P_t)\ge .33055>.1D_0 .
$$

This specific state fails one ppm even with a new reference.

## The precise motion

Start with [R2042](R2042-a-half-turn-projection-of-the-full-rational-film.md) section 3, the degree-twelve numerator with all 118 updates. Use [body.py](../scripts/r2074/body.py) to emit the complete producer, in the environment of [R2046](R2046-the-normal-tube-and-two-displacements-of-a-single-rational-sphere.md) with R2042 dependencies. Run 48791218851 at ee3c7233d2cb9fae022b1572cd9d4ac7adf87143, SECTION 0. The input archive 16522564566 and SHA256 are recorded in R2042.

Take 216 and 120 end-biased shoulder and disk cells with the R2030 rule. Extract knot positions and first and second radial derivatives by the 64-point transform through angular order 19. Enforce the zero coefficients exactly, including all even horizontal and odd vertical harmonics. Use R2046's positive time conversion in degree twelve with the original degree-six denominator. The computed weights lie between .52 and 4.84. Use the resulting stored binary64 controls as exact, and define the shoulder rim by the exact two chain rules from the disk. All matching arguments of R2046 apply, with the additional independent rotation by $\pi$ about the vertical axis. Reflection in the waist plane gives the southern half. The two vertical mirrors reduce the angle to a quarter circle.

The uncommitted ZIP 16525856326 has SHA256 1aa57e33078bff564783240c0984ae06400d641ffe00ebb2ace451dcd38a1cc3. Its exact motion file has SHA256 b15a16bfebabcf4e832f907b206fd016a4f6b299226161e4e41b3543c21befba. The new scripts in this result output source text to be run as coupled.py.

## Relative form and immersion

Use [operator.py](../scripts/r2074/operator.py), run 48792008772 at 044118e5fbc4c4bcc818c451aac0c333e733823c, SECTION 0. It located the unique input by run and artifact name, verified the ZIP digest and returned the same inner digest. Apply [R2050](R2050-an-all-time-relative-operator-bound-on-the-thick-large-motion-sphere.md) with Gram time degree 24. The angular grid now has 4096 points, of which 1025 are needed. At each radial control index use the same trace upper bound $T$ as there, and test with the shift
$$
          .00043(50\cdot10^{-6})T+6\cdot10^{-9}.
$$
At the start of each radial cell try 52 units of .25 ppm. If either sign fails after at most six time splits, increase the integer by one and restart that angle and radial control. Earlier successes remain valid since adding the two signed inequalities already proves positive definiteness of that initial control at that angle. The shift does not depend on the trial. Failure at 200 units would stop the cell and set a flag.

All 336 cells passed, with 11,197,648 visits including retries and parents, maximum depth six, no flag and largest integer 91. The largest initial trace was below 9.094. For the angular extension use $\sec(38\pi/4096)-1<.00043$. The stored shift exceeds the required one for any passed trial. Both signs thus hold strictly at all angles at the final common tolerance, by the midpoint argument of R2050. Adding them and taking the positive radial combination proves initial immersion on both charts, including in the limiting polar frame. The lower relative bound proves immersion at all times.

For the arithmetic allowances, use the same checks as in R2050 on coefficient sums, component magnitudes, trigonometric conversion and radial denominators. Twenty terms instead of fifteen still fit the 50-step dot product allowance. The convolution now has at most 104 ordered terms per control, with at most 13 terms in either normalization sum, within the 300-step estimate. Initial time weights of the Gram have relative error below $40u$, with $u=2^{-53}$. Each scalar pair average incurs just one rounding from addition since division by two is exact in this range. At step $l$ the relative weight error is at most $(41+1.01l)u$. Including division and addition of normalized products, use $(95+2.1l)u$ for each term's error relative to its multiplier times the maximum coordinate magnitude. Thus even for 144 stages the entry allowance is
$$
      4\cdot10^{-11}+433u\sum_{l=0}^{143}(95+2.1l)<1.8\cdot10^{-9}.
$$
The exact norm of the perturbation of the signed matrix is bounded by twice the maximum entry error, including the additional original reference error below $5\cdot10^{-11}$. The remaining scalar rounding and positivity tests are covered as in R2050 by the reserve $6\cdot10^{-9}$.

Uncommitted block report ZIP 16525737408, SHA256 b6954d08343067ce7479e28772222b0bfb0819ef6ec0c22209a7fb6b6111afb4.

## Initial face and witnesses

The producer uses the R2046 hull test on this state with $(\rho,k)=(.3312,3.019)$ and initial radius threshold 1.6556. The angular conversion uses exponents $19\pm m$, with denominator $(1+u^2)^{19}$ on the eight subintervals. All but three of 2688 starting blocks passed. The only unresolved blocks are on the disk at radial indices 113, 114 and 115, angular index 2. The initial face bound from this calculation therefore holds outside those three blocks. The whole initial bound in the statement additionally requires the following observation.

At time zero, even on the exceptional blocks, it suffices to check the norm of initial-face controls independently of the second-derivative test. Use [the local test](../scripts/r2074/local.py) with the same exact motion file. Native run 48794009661 at 2b082900820a6cd518ce3b6a634ffde6b13398c0, SECTION 0. This checks the initial face on **every** block with sharper radius 1.65275, and treats just the three unresolved blocks for the all-time geometry. There are 2689 initial-face leaves, maximum depth one. The largest control radius is below 1.652743.

For all blocks retain the weighted support threshold .3312. On the three exceptional blocks relax just the curvature bound to 3.0252. The original 721 unresolved leaves are replaced by fresh trees from these three roots. In increasing radial order the new trees have 14, 24, 13 leaves, depths 9, 10, 8 and zero unresolved nodes. On the original passed blocks the determinant lower tests exceed .04053 and $1.62\cdot10^{-7}$, and the support surplus exceeds .000185. The three new trees have corresponding lower tests exceeding 4.77, .23 and .735. Maximum squared tilt is below .245 throughout. The support condition decreases monotonically with the radius required of the tube. Thus [R2034](R2034-a-convex-full-jet-test-for-the-moving-normal-tube.md) applies with **tube** radius .33055 since $.33055(3.0252)<1$. The larger support threshold alone is not a reach estimate. On the waist the original smaller curvature bound 3.019 applies.

Use the arithmetic proof of R2046 with the following changes. The angular order gives 20-term products with sum of absolute values below 8001. Allowing 50 rounding steps per path plus input divisions gives initial absolute error below $5\cdot10^{-11}$. Every starting coordinate has modulus below 100, and the joint positive weights are checked between $10^{-12}$ and $10^8$. Even using $18\cdot38=684$ successive averages, the bound
$$
  5\cdot10^{-11}+101u\sum_{l=0}^{683}(35+5l)<4\cdot10^{-8}
$$
fits the enlarged coordinate allowance. For the independent initial-face split the code averages weighted products directly, increasing the allowance per stage by at most $5(101)u$. At most 38 such stages occur. The reserve $4\cdot10^{-7}$ in radius covers the Euclidean norm perturbation and final norm evaluation. The unchanged vertex tests use the original interval enlargements. No timing or geometry calculation on a different set of controls enters the inequalities.

Local report ZIP 16526858886, SHA256 01868d415d438f16e142a28cc5b793f6d0c44c7724aa491024c6f301c34bf82d.

The exact cardinal-angle rational test in the operator script gives the two radii at the waist label zero respectively above 1.3699 and below .7050. The final point at shoulder knot 189 and angle $\pi/2$ has squared norm approximately 3.22643 and strictly above $1.76^2$. Use central antipodes, the two-label triangle inequality and half the diameter difference as in R2046. At knot 116 and angle $\pi/2$, the R2050 rational endpoint ratio for squared radial lengths exceeds $10^{-6}$ (about $3.75627\cdot10^{-6}$). Thus one ppm is impossible for this fixed motion.
