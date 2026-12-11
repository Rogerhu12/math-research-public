# A chord-constrained search with broken vertical mirrors

**Status: numerical.** Three complete searches on the physical spheres of [R1739](R1739-preserving-two-low-modes-while-changing-the-closed-reference.md) imposed the actual equatorial diameter chord at every time and allowed full Cartesian displacements. None attained one part per million at the middle position or on the complete time interval.

For either sampled physical word, let $F_\pm=X\pm Y$ be the exact endpoints. The two material marks $(0,0),(0,\pi)$ have initial and final chord lengths $2(1\pm(e_2+e_8))$. Every continuous motion between them must pass through chord length $2$. The search fixes a spatial gauge and imposes the chord vector $2(1+(e_2+e_8)\cos\pi t)e_x$. Its clock is a choice in this search, whereas the occurrence of some middle position with chord length $2$ is necessary for every joining movie.

The initial positions use $X+\cos(\pi t)Y$ and a $\sin(\pi t)$ correction comprising quadrature angular modes of both true infinitesimal fields and an additional $0.015r^3\exp[-(.7y-.34)^2]\sin(3q+.71)$ vertical component. The latter breaks both material vertical mirrors. All three cylindrical displacement components vary freely in a cubic meridian and periodic angular spline space, multiplied by $r^2/\sqrt{1+y^2}$. Their spatial derivatives through order two tend continuously to their polar values by the logarithmic-pole estimates in R1735. Analytic derivatives of the actual position determine each full Gram row and its Jacobian.

At every training node the chord vector is affine in the spline coefficients. The two horizontal constraint rows add the cylindrical components at $q=0,\pi$, and the vertical row subtracts them. The producer eliminates one nonzero pivot per row. It solves at $t=1/4,1/2,3/4$ and interpolates each correction divided by $\sin(\pi t)$ with a quadratic Lagrange polynomial. The required affine correction of the chord is itself proportional to $\sin(\pi t)$. Consequently the hard chord holds throughout the interpolated movie as well as at the three fitted times. The verification grids confirm it to at most $2.23\times10^{-16}$.

The three stages train at $35\times48$, $55\times80$, $75\times112$ in meridian and angle, with $14,17,21$ sparse reweighted Gauss–Newton steps per time, including damping and line search. Previous spatial layers remain in the position. Each stage verifies $17$ times and nearly doubles both spatial sample counts. The final evaluation is $149\times224\times17$. The two narrow words share $s=.12,e_2=.323$ and start with distinct quadrature factors $.28,1$. The middle word uses $s=.32,e_2=.330$ and factor $.72$.

| Word | Final midpoint $(yy,yq,qq)$ | Final complete $(yy,yq,qq)$ | Smallest area ratio | Largest complete row by stage |
|---|---|---|---:|---|
| gentle | .008261,.003540,.004020 | .092883,.068774,.221105 | .93260 | .090620,.112448,.221105 |
| quadrature | .008660,.004391,.005246 | .095598,.068511,.226068 | .93161 | .088963,.113200,.226068 |
| middle | .011025,.002563,.003444 | .062693,.062440,.219631 | .93269 | .092597,.126445,.219631 |

The rise in errors between the separately fitted times prevents interpreting tighter spatial fitting as a fixed-movie refinement. The independent free-rotation search in [R1743](R1743-integrated-three-component-rotation-fields-on-the-deformed-spheres.md) used a different position reconstruction and retained its own budgets. The present finite search gives no general exclusion on these fixed metrics.

Reproduce with [broken_mirror_chords.py](../scripts/r1747/broken_mirror_chords.py) and the common [deformed_two_eight_geometry.py](../scripts/r1739/deformed_two_eight_geometry.py) on the Python import path. Each BROKEN_MIRROR word runs all three stages and writes broken_mirror.json and broken_mirror.npz. The original run is 48705757039.

| Word | Job | JSON SHA-256 | NPZ SHA-256 |
|---|---:|---|---|
| gentle | 149716372346 | de31616c0da431c3af2022ec9cdfb9ad12d37e586275261c3310f21a126a4bd9 | 1d4187234f71a2d9d5f1894d096b8d667b685cabcacb8b9d823e5d008af6f77a |
| quadrature | 149716372935 | be20ac9030c97a247ed3648fe016d69fe956c76f9f3ba9daa8df49cfbb18a569 | 72c9998d49fc8e7c8a57b09a43f5af863552e40761cea4b1064eaaa254c172d2 |
| middle | 149716372745 | f0f9a051c91b69cb6d755f716939a042b133e11cd061d1132f106ac44b29dae8 | 1b0b1f796d63c0311ec7a393e18785591459bce2609bdd657129279fbfe624c7 |
