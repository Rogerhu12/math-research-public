# Whole angular curvature and mirror positions on the planar-waist sphere

**Numerical investigation.** The one-sign shoulder restriction is removed. Use Fourier coefficients for the normal differential $(a,m,n)$ on every polar distance from the pole through the planar waist. The material angle starts at the short mirror. The frame is positive angular and north, while our integration variable $u$ is arclength **southwards** from the upper pole. The metric is $du^2+P^2d\theta^2$. The residuals include
$$
 P''=-K P,\quad (Pa)'=P'n-m_\theta,\quad (P^2m)'=-P n_\theta,\quad an-m^2=K.
$$
They use a three-node integrated quadratic rule on each radial element, with the two subintervals separate, and impose $P=0$, $P'=1$ and the polar directional tensor at the upper end. At the bottom $P'=0$, $m=0$, $P\bar a=1$. Both mirror positions and angles are solved simultaneously, with agreement at the pole and at the waist. Additional samples check the inward mirror centers against radius $3.995$, and the normal differential against $.995$. These checks do not certify a tube.

For the initial rotational profile use $f_{xx}=B f$, $f(0)=1$, $f_x(0)=0$ in the coordinate on which height increases by $dx/f^2$ from the waist. Then $P=1/f$, $a=f/\sqrt{1+f_x^2}$ and $n=Ba^3$. For angular frequency $j$, take $Y''=j^2 B Y$, $Y(0)=1,Y'(0)=0$, with a decaying last block. The linear seed of $a,m,n$ is proportional to
$$
 -a(1+f_x^2)Y\cos(j\theta),\quad -f^2Y'\sin(j\theta)/j,\quad
 n(1+f_x^2)Y\cos(j\theta).
$$
The code varies all three entries and the common radial profile at finite amplitude. Even a small sampled residual has yet to be transferred to positions and an isometric family.

## Single second mode

Use [the script at dec19be7](https://github.com/Rogerhu12/math-research-public/blob/dec19be7347fce863e72e0c2058286f1b0c4d685/topics/visible-flex-new-mechanism/scripts/r940_planar_waist_to_pole_joint_curvature_and_position.py) with arguments from the workflow at that commit. The run was 49211259751, job 151391270745. The three seeds give $(k,t,\mathrm{scale},E,J,\mathrm{steps})$ respectively
$(1,.45,2.15,16,5,36)$, $(.8,.52,2,18,7,36)$, $(.95,.47,2.1,22,9,40)$.
Here $E$ counts radial elements and $J$ counts nonconstant harmonics. The third seed at axis gap target $1$ gave gap $1.000008$, sample peak $.888831$, fine-angle determinant error $.00050731$, SHA-256 of the state ca3c2db5583616454da38afbaae670a2d2066b94f11da8b92d74f64a746ced7b. At $3.01$ it gave gap $3.00241$ but peak $1.00955$, determinant error $.05846$, planar position error $.02962$ and eleven sampled changes of curvature sign. The state hash was 026d22271be2898ced26d467fdf56b20cd88b69151a6f210e1cb5a1a3c6e79a1. No initial mode reached the required accuracy.

## Two angular modes

The revised script starts with two negative blocks and a positive tail. It adjusts the second negative coefficient and positive impedance for simultaneous decay at frequencies $(2,6)$ or $(2,8)$. Mixed curvature may have either sign. It controls the ratio of the resonant coefficients near the waist up to target $1.30$ and releases it thereafter. The low part of the determinant receives more weight, keeping the full spectrum as a separate check.

Run 49211634398, job 151392449366, at commit 1bab3657b4d9b66e0ab5b9a36932977a1d85eb6f used the arguments in the workflow. The second seed $(.45,.32,1.70,21,11,44,.28)$ had a last gap $3.0032$ with peak $1.0226$ and determinant residual $.11376$. The state hash was 30afb01a42c80e7491cb55a533ed69c40392ca21756dcfc6fac2b93698fc8120. The low-frequency improvement did not extend to the whole determinant on any of the three seeds.

## Normal longitude with a regularized pole

The [regularized script](../scripts/r940_regular_polar_longitude_on_a_physically_closed_waist.py) uses the [one-scalar generating function](../results/R940-a-branchwise-generating-function-for-the-sphere-of-normals-reduces-an-entire-rotational-metric-to-one-scalar-closure-equation.md). Write $C=b_v$, $q=h_v/P^2$, $p=P'$ and $R=(1-p^2)/P^2$. The code takes cosine coefficients of $C,q$ and the radial derivative of $C$. At every latitude
$$
 j=p+P^2q,\quad \xi^2=R-(p+j)q,\qquad
 \mathcal A=\xi^2\cos\gamma+q_v\sin\gamma,\qquad
 \mathcal B=q_v\cos\gamma-\xi^2\sin\gamma .
$$
The integrated radial equations include $(P^2 q)'=-P K C$. The closure residual used at positive chart values is
$$
 \frac{\mathcal B-K(1+C)^2\sin\gamma-P b_s\mathcal A}{(1+C)\xi}.
$$
It comes directly from the linked equation after dividing by $P^2$. The polar conditions impose $R=K$, $q=-KC/2$ and a truncated Poisson series for the derivative of the longitude determined by the two polar curvatures. In fact a diagonal tangent map changes the tangent angle to a normal angle, and its inverse derivative is proportional to $(\cos^2 v+\lambda^2\sin^2 v)^{-1}$. The code clips small divisors in trial states and separately penalizes chart violations.

Run 49212025876, job 151393713971, at commit 63804b89f40e3253106bf9ba9cc17bd84d577b21. With arguments $.8,.22,2.1,22,10,38,.08$ the gap reached $3.00210$ but the finer longitude check produced peak $1.00195$ and closure residual $.02520$. The state hash was 303d0bfb4484a768218f2d0866adad0a05f3fbd47538ea26c3b604e784ac3170. All three designs also failed to join exactly to the planar waist.

## Odd second harmonic

The next run changes to a nonplanar geodesic joined by a quarter turn and height reversal. Take $Y(0)=0$, $Y'(0)=2$ in a shallow negative strip followed by stronger negative curvature and a positive end. At the waist, $b_v$ is invariant under quarter turn, and $h_v$ and $\partial_s b_v$ change sign. The two waist heights now have opposite signs. Their difference is the negative integral of $P(1+b_v)\sqrt{1-j^2}\sin\gamma$ over the quadrant. The calculation keeps both this integral and the radius of each mark.

The [odd script](../scripts/r940_odd_modes_from_a_negative_waist_in_regular_polar_longitude.py) at 04b8ea2139ebe507908bdf452f06cab57efad4c6 ran as 49212318307, job 151394634325. The third set of arguments $(.15,.165,1.135,24,9,46,1,.76)$ reached height difference $2.94954$. The chart constraint, angular closure and focal bound failed. The finer angular nodes returned peak $1.07215$ and closure error $.08897$. The final vector hash was de65a64585519925a892fbe48db043eaf3b81a665ad8f031fa9b91d6cb7685e6. None reached the required gap.

## Independent hemispheres

Allow unequal lengths, separate meridian profiles and independently placed positive ends, sharing the waist geometry. Both angular maps are developed from their own pole. Reflect the second one in the horizontal plane. At the common geodesic one matches $P$, $K$ and $b_v$, with opposite $h_v$ and opposite radial derivative of $b_v$. The two positions on the mirrors are matched after the vertical reflection. This allows the two radii and heights to change together. The mixed second mode has waist data $(Y,Y')=(1,\pm2c_0)$, with each positive tail impedance separately determined by decay. The paired numerical model does not impose the earlier reflection interchanging the hemispheres.

The first [paired calculation](https://github.com/Rogerhu12/math-research-public/blob/272d3313a6b250cec2169d8ba69b83d7ee394e84/topics/visible-flex-new-mechanism/scripts/r940_independent_hemispheres_with_a_mixed_waist_in_normal_longitude.py) used a geodesic seam, run 49212649200 job 151395736248. The first input $(1,.70,.22,.35,1.95,18,7,32)$ at requested gap $.6$ gave $.59999955$, fine peak $.99431$, closure $.00003822$, state SHA-256 403e3987eae3547042039e32da7ae362d19a9658c6bbbebe9ac43d6239a0be32. At $3.01$ it got $2.99187$, peak $1.01335$, closure $.01629$, final hash d2e8c8c9da2b7f12569444fbdc77233511c5583af9217a7163c1db5a2c12a729. No set attained the gap before the other checks.

The next version releases the common latitude slope. The two values of $P'$ have opposite signs there, rather than both being zero. Every parallel gets a separate check against both integrated meridian positions. The iteration additionally uses the longitude primitive to price strain on an exact differential chart. Chart identities solved only by discrete residuals still require separate checks. The sample curvature diagnostic uses the proposed second tensor, not the true curvature of an inexact reconstruction.

Run 49213168290 job 151397393082 at 64ec0ae18f095229539f00c38cea8f926d40b5fb used the new free latitude. Arguments $(1,.85,.13,.60,1.85,22,9,42)$ gave at final target gap $2.99424$, inclination slope $-.05554$, trial peak $1.00611$, angular diagnostic shear $.01908$, state hash da51d7e0418d2f9117ef81763184d4435840635d41ac559767f4e5dde7c9f8b4. The symmetric baseline $(1,.45,.45,0,2.1,24,11,42)$ at target $.6$ gave sampled primitive shear $3.30\cdot 10^{-8}$ but the radial conditions are still discretized. Its state hash was 9a6dbc2632e5954268481089959c300b382092de09214aceb76f13e310b24fa4. None reached the requested amplitude and accuracy. Move to the [globally projected polar family](../results/R940-an-exact-global-polar-parametrization-with-free-height-two-unequal-pole-tensors-and-no-unresolved-differential-constraints.md) to remove the differential constraints.

## Actual projected polar family

Run 49213965036 job 151399944915 at fa0e53848ab3f34b656b30faa875f669e368b48d used [the projected script](../scripts/r940_projected_normal_longitude_with_exact_global_frame_and_both_poles.py). The finite coefficients now satisfy the generating equations analytically. The tests on longitude primitives, angular inversion, true normal tilt and shape operator are sampled. An iterate violating the chart conditions no longer defines the proposed physical trial, even if the clipped working residual stays finite.

For arguments $.45,.45,0,2.15,13,11,6,30$, target $1$, the measured mark gap was $.99999835$, physical Gram error $776.51$ ppm, fine peak $.99333$, state hash 0a4f8017b2a212d0c22520552161213bdce8e0740de6eb64ca676fa8786b69d0. At target $3.01$ the fine gap was $2.97872$, peak $1.41921$, and the normalized square of the horizontal normal reached $.000298$ on the fine grid and $.0000131$ on the working grid. Both are below the imposed working margin or close to the clipping threshold. The final vector hash was 84881df0fcac74ba2cf76e334bb36a0e30d25828e62d86d396237980508304b3. The asymmetric inputs also left the admissible chart during continuation. The next parametrization works with the tangent of each parallel instead.

## Unit tangents and a separate angular clock

Use [the unit tangent parametrization and latitude target test](../results/R940-three-angles-sharply-determine-the-best-rotational-metric-of-a-whole-parallel-and-a-regular-unit-tangent-sphere.md). [The first script](https://github.com/Rogerhu12/math-research-public/blob/327fcc14a737f70543eac16674d8cc16c397aa92/topics/visible-flex-new-mechanism/scripts/r940_global_tangent_sphere_without_a_normal_longitude_chart.py) used the [existing asymmetric seed](../scripts/r940_the_entire_asymmetric_two_pole_mode_and_the_off_center_material_shift.py) transformed to physical tangent angle and inclination. It fixes the angular coefficient to the actual one and the meridian coefficient to the mean square speed. Run 49214407259 job 151401370572. For arguments $(4,20,6,28)$ and final target $3.01$ the finer grid gave gap $3.00943$, its ratio to twice the sampled maximal radius $.301476$, maximum absolute curvature $1.07315$ and spectral error $75908.71$ ppm. The final state hash was a48a13a45c5b3e48d45a974d469cfc4199fab171187d2d2c2921302d174bd9ea. Both errors are far above the admissible values. The radius statistic is only a sampled diagnostic.

The next run adds a smooth angle $\tilde u=u+\zeta(t,u)$ with fixed mirrors and $\zeta=O(\sin^2 t)$, plus independent target coefficients. If $j=1+\zeta_u>0$, the measured meridian component along $e$ becomes $h-P\zeta_t/j$, the normal speed stays the same and the angular speed is $P/j$. The independent two- and three-angle optima apply to the old chart of each resulting physical shape and allow a comparison without the clock.


[The variable-clock run](https://github.com/Rogerhu12/math-research-public/blob/e3573e93181c2e274db3e4e68014c5aef90cc150/topics/visible-flex-new-mechanism/scripts/r940_global_tangent_sphere_without_a_normal_longitude_chart.py) was 49215003678, job 151403292894. Finer-grid figures at final target $3.025$ follow. The last two costs are the best sampled latitude tests in the arclength chart of that same physical position. The first fixes the angular component and the second leaves both free.

| Parameters | Mark over twice maximal radius | Focal | Clock ppm | Fixed ppm | Free ppm | Final state SHA-256 |
|---|---:|---:|---:|---:|---:|---|
| 1 16 4 32 | 0.303063 | 1.35477 | 60175.83 | 59462.74 | 59458.61 | 42f84e53f580fa33971e739224b365d5575a9bc504ce5c995144521c7d9d13a6 |
| 2 18 5 32 | 0.303162 | 1.03591 | 59747.27 | 59237.92 | 59127.71 | 322eea3e6b4b69adfd9a79d8d48f802d22fbb27b9c8a7d86c3134402205cf602 |
| 4 18 5 32 | 0.303056 | 1.17352 | 62681.26 | 60308.08 | 60307.31 | 5eec9dd786e8309daedaeebf4173c9b16d4e0d08184121084395f03e7153c6d3 |

All three runs failed both focal and Gram requirements. The objective optimized mean squared residual and constraints jointly, so the fitted clock need not beat the separate minimax tests. These measurements give no lower bound against a changed embedding.