# A large material chord as input to a rotational-metric search

**Numerical evidence; this is an input test and not a new flexible family.** The old physical forty-span initial sphere already has enough material axis displacement to be useful as a large-amplitude seed. Its ordinary equatorial reflection is retained. The alternating waist condition of the small-chord direct solver is different and is not imposed on this input.

## Exact input and two numerical evaluations

The [program](../scripts/r940_test_the_large_material_chord_initial_sphere_against_one_rotational_metric.py) and [workflow](../../../.github/workflows/macro-initial-rotational-target.yml), commit `b5ff5aac41df8ea6dcc4178eb41937187c8d2cdc`, use dependencies pinned at `3217c59017d5c15d574589e285dcd993949ee914`. Restore the actual forty-span inputs and compact terms from the hashes in that workflow. Let `Domain`, `basis` and `corrected` have their meanings in the pinned physical code. Only the first output of `corrected(D,basis(D,old,False),plan,x,2)` is used. Thus these are derivatives of one actual initial position, including its restored coefficient row, not the full later 75 ppm or 74.75 ppm quartic input.

The six rows give $X,X_v/L,X_\theta/[(1-v)C],X_{vv}/L^2,X_{v\theta}/[L(1-v)C],X_{\theta\theta}/[(1-v)C]^2$. Multiplying back these known latitude factors recovers the genuine coordinate derivatives. The material latitude is $v=0$ on the waist and $v=1$ at the pole; the evaluated quarter angle is $0\le\theta\le\pi/2$. Three physical mirrors give the rest of the sphere. The pole itself is not a sample in these diagnostics.

| Numerical grid | 240 angular intervals, 3 samples per radial span | 384 angular intervals, 5 samples per radial span |
|---|---:|---:|
| Radial points | 306 | 510 |
| Waist axis half-chords | 1.3352075316787297, .43872277103972135 | same |
| Waist half-chord difference | .8964847606390084 | same |
| Twice the sampled maximum radius | 2.9864296669340638 | 2.9864138044048274 |
| Raw-chart mean diagonal target error | 1.247790109857395 | 1.2497545624848923 |
| True angular-arclength mean target error | .9525835930839716 | .9525073303634177 |
| Necessary same-parallel normal-speed price | .859944117838082 | .8600476144959861 |

The two sampled radius values are not continuous diameter bounds. The archived underlying motion has separate rigorous geometric bounds; they are not replaced by these samples.

## Removing the angular chart distortion before the comparison

Put $q=|X_\theta|$ and
$$
 s(v,\theta)=\int_0^\theta q(v,a)\,da,\qquad
 \ell(v)=s(v,\pi/2),\qquad
 u=\frac{\pi s}{2\ell}.
$$
The derivative of the speed uses the true mixed position derivative:
$$
 q_v=\frac{X_\theta\cdot X_{v\theta}}q,\qquad
 \theta_v\big|_u=-\frac{s_v-s\ell_v/\ell}{q}.
$$
Thus the two tangents in angular arclength coordinates are
$$
 U=X_v+X_\theta\theta_v\big|_u,\qquad
 X_u=\frac{2\ell}{\pi}\frac{X_\theta}{q}.
$$
Write $E=|U|^2$, $h=U\cdot X_\theta/q$. In the frame
$(\partial_v,(2\ell/\pi)^{-1}\partial_u)$ the actual Gram matrix is
$\bigl(\begin{smallmatrix}E&h\\h&1\end{smallmatrix}\bigr)$.
The displayed mean-target values use the arclength-weighted mean of $E$ and angular coefficient one. These are **relative errors, not ppm**. The worst such sample is near $v=.1861$, so this fixed input in these orbits is very far from the desired error.

The [three-angle minimax formula](../results/R940-three-angles-sharply-determine-the-best-rotational-metric-of-a-whole-parallel-and-a-regular-unit-tangent-sphere.md) is also evaluated on selected latitudes. With angular coefficient fixed to one the finite-angle optimum is obtained from the closed pair formula; with both diagonal coefficients free the one-dimensional Schur-complement feasibility problem is bisected. The selected list is diagnostic and is not asserted to contain the global optimum over all latitudes.

## The part no latitude-preserving angular relabeling removes

The identity
$$
 E-h^2=|X_v|^2-
           \frac{(X_v\cdot X_\theta)^2}{|X_\theta|^2}
          =:A(v,\theta)
$$
is checked numerically after the full derivative transformation. It also proves exactly that $A$ is unchanged by any smooth angular relabeling that preserves $v$. A common diagonal rotational metric with relative spectral error $e$ would have
$$
 (1-e)g_{vv}\le A(v,\theta)\le(1+e)g_{vv},
 \qquad
 e\ge\frac{\max_\theta A-\min_\theta A}
                  {\max_\theta A+\min_\theta A}.
$$
The inequalities follow by monotonicity of the Schur complement under the two positive-matrix comparisons. The maxima and minima in the table are finite-sample versions of this necessary lower bound. On the finer grid the witness is at $v=.01964$, with angles .09408415499031932 and $\pi/4$. Numerical quadrature used for the arclength transformation is irrelevant to this last witness, since its right side uses the original actual first derivatives directly.

This excludes treating the original latitude leaves as approximately rotational by angular relabeling alone. It does **not** exclude changing the physical position, changing the latitude leaves, or using a different intrinsic circle action. In particular the next input test uses orthogonal surface geodesics starting at the whole waist with its true arclength label. Until that computation is made, the above large number is not a general obstruction for this physical sphere.

Run [49358286749](https://github.com/Rogerhu12/math-research-public/actions/runs/49358286749); archive 16793401663 SHA-256 ea6a93c79fc6c8ed4976fbafbf2a855fad1311437a874106a7099e441fd50337. The raw evaluated six-jet array digests on the two grids are respectively `dce670ed4c99a69c934cfb0ff78684652d744c28dca9fe638c6860b462e98d37` and `3a3e8b4fa3d04b09a8b0b099244d07632eb4e001b6d6e48583e5510922bebe4a`. The temporary artifact holds the numerical report and the evaluated positions for the next diagnostic; no regenerable position array is committed.

## 2026-12-14: waist-normal geodesics give a different, still nonrotational foliation

**Numerical evidence.** The [new program](../scripts/r940_follow_true_waist_normal_geodesics_before_choosing_rotational_material_orbits.py), source `935581eba46ac90ea866d5d34524500084c93880`, uses both actual initial-position evaluations from the preceding section. It changes the latitude leaves. Starting with true arclength $u$ on the waist, follow the surface geodesic with unit initial tangent perpendicular to that waist. The ordinary equatorial mirror makes the waist geodesic, so the transverse Jacobi coefficient has data
$$
       a(0,u)=1,\qquad a_s(0,u)=0,\qquad a_{ss}+K(s,u)a=0 .
$$
Before focal points these are Fermi coordinates with metric $ds^2+a(s,u)^2du^2$. A diagonal rotational target on a fixed $s$ leaf has the finite-sample necessary error
$$
       e(s)\ge\frac{\max_u a(s,u)^2-\min_u a(s,u)^2}
                         {\max_u a(s,u)^2+\min_u a(s,u)^2}.
$$
The same expression is the optimum on those samples with free angular coefficient and radial coefficient one.

### Physical evaluator and its numerical limitation

A quintic radial Hermite interpolant uses the saved actual $X,X_v,X_{vv}$ at every radial grid point. Its six radial Bernstein coefficients are interpolated by angular cubic splines, with the appropriate even/odd mirror conditions. All Christoffel symbols and $K$ then come from the first and second derivatives of **this same position interpolant**. Thus the geodesic and Jacobi calculations are geometrically consistent with each other; they are not a fit to an independent metric tensor.

The interpolant is not asserted to equal the original position between nodes. Against separately evaluated actual source jets at sampled grid nodes, the maximum discrepancies, in derivative order $(0,v,\theta,vv,v\theta,\theta\theta)$, are
$$
\begin{split}
240:&\quad (1.12\!\times\!10^{-16},\ 2.59\!\times\!10^{-12},
 2.265\!\times\!10^{-6},\ 5.20\!\times\!10^{-8},
 9.069\!\times\!10^{-5},\ .022526),\\
384:&\quad (1.12\!\times\!10^{-16},\ 4.61\!\times\!10^{-12},
 2.381\!\times\!10^{-5},\ 1.532\!\times\!10^{-7},
 .003146,\ .019359).
\end{split}
$$
The angular first-derivative maximum is not monotone between these grids, so the following table is a numerical diagnostic, **not an interval lower bound for the exact source sphere**. No convergence-to-tolerance claim is inferred from it.

### The new latitude test

| Distance $s$ from the waist | 33 rays on the 240-angle interpolant | 65 rays on the 384-angle interpolant |
|---:|---:|---:|
| .002 | .0000161804323 | .0000161806097 |
| .01 | .0001354484945 | .0001354546331 |
| .04 | .0009955461490 | .0009957462207 |
| .1 | .006318452497 | .006319882258 |
| .2 | .02118809223 | .02161282047 |
| .5 | .1113776448 | .1127378811 |
| .9 | .3890732077 | .3962925235 |
| 1.3 | .7974991761 | .7974916959 |

The entries are relative errors, not ppm. The initial sampled Gaussian curvature ranges are approximately $[-1.89663,8.32918]$ and $[-1.89685,8.32903]$. The measured waist quarter-lengths are 1.534403576158051 and 1.5344035759049355.

The stopping condition $\min_u a=10^{-4}$ is first met at $s=1.5898023200783358$ and $1.5900128377468234$, respectively. At the latter time the old material latitude ranges from .6283025594571047 to .6588045562142832, far from the pole; the alternative $v=.97$ stopping condition is not met. This is a transverse focusing event of the new geodesic coordinates, not loss of embedding of the original sphere.

Maximum unit-speed defects are $1.076\times10^{-7}$ and $1.209\times10^{-7}$. A fourth-order difference between neighboring computed geodesics checks the Jacobi length to .05606 and .01383 over the entire traced strip. The improvement of this additional ray-spacing check supports the qualitative diagnostic but does not remove the position interpolation errors above.

The original-latitude test and this distinct Fermi test therefore both require substantial new physical shaping before they could provide a rotational-metric static input. Other orbit choices and actual changes of position remain available; these computations do not exclude either. The next physical-position search must retain the ordinary equatorial mirror and the two large axial material marks, rather than reuse the alternating small-waist boundary condition.

Run [49362027721](https://github.com/Rogerhu12/math-research-public/actions/runs/49362027721); archive 16795299025 SHA-256 b1b9be4751387012225e18142bb3989141528c0fc1668ffc57d6c4b8bef03e30. Report SHA-256 `946ded355f61206e9da6bb51b4170a3de0680105a38598522b0efcadb9e0bd81`. The two geodesic calculations took 18.37 and 24.82 seconds and recorded peak memory at most 559.5 MiB. Their ray files are temporary computation artifacts.
