# A normal-profile input with all four actual cubic clock returns

2026-12-07 · Astra-larger-6b811939-20261207. This is a new numerical input and a complete physical continuation, not a certified exact flex. The contact meridian is not the strictly enclosed R1367 meridian. Its finite floating-point returns and those of the new fields are retained as errors.

## The new metric input

Keep the existing static cubic fields of contact_cubic_torus_seed.py, including its mean correction. On its rotational base $X$, choose

$$H_4(s,\theta)=f(s)n_X(s)\cos4\theta.$$

The new second-order position is

$$Z_2=B_0+B_4+H_4(s,\theta-u/4).$$

The transported tensor has leading term $L_XH_4=-2f\,II_X\cos(4\theta-u)$, with the sign determined by the stated unit normal convention. Unlike the original transported copy of $-B_4$, this normal profile is free to satisfy the actual additional cubic return conditions. It changes the metric design input; it is not a refinement of that old target.

The complete source [larger_clock_normal_input.py](../computations/larger_clock_normal_input.py) selects $f$ from the sixteen independent even profiles $\cos^4s\cos(js)$, $0\le j<16$. Their fourth-order zeros at the two $z'=0$ turns keep the forced particular launches regular. All four two-branch radial returns for angular modes2 and6 are assembled as an actual linear matrix. At the regular point $s_*=\pi/6$, the additional conditions $f=f'=f''=0$ are imposed. In the nullspace of these seven rows, a Sobolev-weighted projection of the third-jet functional chooses the profile; dense sampled normalization gives $\max|f|=.2$ for this input recipe. The normalization is not a continuous supremum certificate.

No fitted profile array is supplied to the source. Every run regenerates the returns, nullspace and selected field. The singular values and generated coefficients are printed into runtime output only.

## The actual physical cross forcing

In one branch coordinate $w$, write the original first-order field as $(U\cos2\theta,-U\sin2\theta/2,W\cos2\theta)$ and the new normal field as $(H\cos4\theta,0,K\cos4\theta)$ in the cylindrical orthonormal frame. Primes below mean $w$ derivatives. The cross Gram entries have coefficients

$$E_2=E_6=U'H'+W'K',\qquad G_2=-G_6=6UH+8WK,$$

$$A_1=-4(U'H+W'K),\quad A_2=-U'H/2-3UH'/2-2WK',$$

$$F_2=(A_1-A_2)/2,\qquad F_6=(A_1+A_2)/2.$$

These expressions use the new tangential component $T_4=0$. Reusing the old forced mode4 tangential formula would solve different equations. The source independently extracts the same Fourier coefficients from direct three-dimensional cylindrical spatial derivatives.

For each $m=2,6$, let $J=-G_m/(2r)$ and solve

$$a'={rJ'-r'J+mF_m-(m^2-1)r'a-m^2z'c\over r},\qquad
c'={-E_m/2-r'a'\over z'},\qquad b=(J-a)/m.$$

The four radial endpoint values must vanish; the selection enforces all four rather than silently borrowing an unrelated homogeneous launch. The calculation starts a small positive distance from each regular singular turn with zero particular launch. Its neglected germ orders and integration error are assessed by a second calculation with both a smaller start and a tighter tolerance. This numerical assessment is not an interval enclosure.

The transported cubic responses have $(m,k)=(2,-1),(6,-1)$, both with the same time index. They are not formed by shifting the entire mode2 or mode6 angular field by $u/4$. All fields are then projected into the same whole periodic three-variable position basis as the complete finite-clock solver. The actual resulting finite Fourier map is smooth in space and time, regardless of the numerical errors in its seed construction.

## What is pinned and what is still free

NormalClock.pin_initial_metric projects the **entire initial movie** onto the transported pair $(4,-1),(-4,1)$, keeping the full complex coefficients of all three Gram entries. It does not read only the spatial fourth coefficient of the single $u=0$ frame. The pinned tensor includes the actual higher-order contributions at that transported frequency. Other resonant tensor coefficients still vary in the nonlinear design.

The normal metric direction has a nonzero third jet at a point where the base curvature and parallel normal curvature satisfy $K'\kappa_\theta\ne0$. This supplies a route to the existing finite-intrinsic-isometry criterion through the rank of $(K,|\nabla K|^2)$. It is not yet a proof for the final designed metric: the latter must be evaluated directly, or its higher-order tensor remainder controlled in the required derivative norm. Small Gram error in the zeroth-order norm does not provide that control. Positive image displacement also requires an actual common-metric path, not just a formal cubic field.

## Actual native check

The seven-row selection has rank7. Its smallest scaled singular value is .00011445191610257864. At $s_*$ the first three jet values have magnitude below $9\,10^{-16}$, while $f'''=8.791348943917077$. The four selected returns have maximum magnitude $1.24345\,10^{-14}$. Independent re-integration changes the starting distance from $3\,10^{-6}$ to $10^{-6}$ and tolerance from $2\,10^{-11}$ to $2\,10^{-12}$; its four returns are approximately

$$3.5971\,10^{-14},\quad-2.5774\,10^{-13},\quad-1.1080\,10^{-10},\quad2.1972\,10^{-12}.$$

The direct cross-Gram coefficient check has maximum absolute discrepancy $1.0408340855860843\,10^{-17}$. For amplitude .01, the full96×4×1 position basis has3,087 coefficients on the386×32×6 physical grid. Its complete directional errors at steps $10^{-7},10^{-8}$ are $5.35981\,10^{-11}$ and $5.37479\,10^{-10}$; its full adjoint relative error is $5.30200\,10^{-16}$. The off-transport target coefficient is $1.78688\,10^{-16}$.

| Whole initial movie diagnostic | Actual sampled value |
|---|---:|
| Relative Gram | $5.810687596643483\,10^{-7}$ |
| Maximum principal curvature magnitude | 3.5870112651850894 |
| Initial centered diameter proxy | 2.7499624798077424 |
| Curvature times initial proxy | 9.864146393906696 |
| Minimum target determinant | .044502739323357556 |
| Four-label material lower bound | .01586960174671302 |
| Material lower bound / initial proxy | .005770843007218959 |
| Sampled normal-chord radius | .27887244480355017 |

The true material temporal differential contains index6 with L2 amplitude $5.82262\,10^{-6}$, as well as indices0,2,4. The existing two-harmonic rigidity theorem therefore does not apply to this complete initial field. Its small co-moving position variation is not a distance modulo all ambient motions. None of these samples establishes the requested amplitude, continuous reach or positive image displacement.

## Complete continuation and exact inactive-row shortcut

The new full source [larger_torus_clock_fast.py](../computations/larger_torus_clock_fast.py) uses an exact shortcut only if every original geometric positive-part derivative is identically zero at the current iterate. It then avoids assembling those zero Jacobian fields while retaining their rows. All three physical metric derivatives, every projection and adjoint, all gauge and regularization rows remain. Every trial residual still evaluates all physical geometry and all exchanged normal chords. An active geometric inequality falls back to the original complete operator.

At an actual96-order inactive state, the new and original full Jv and transposed products agree with zero displayed difference. The forward product took about .0224 seconds instead of .1058 seconds there. The complete directional and adjoint tests above also pass on the new normal input. This is an implementation optimization; it does not relax an equation or a geometric condition.

The public normal-clock workflow starts from this full cold chain, performs the same checks, then solves96×4×1 and continues to128×5×2 with exact zero extension and the same complete pinned Fourier tensor, labels and floors. It still freely designs the remaining common metric. Only after a successful design is the entire $g$ to be frozen for the README’s actual refinement requirement. Actual terminal results are recorded after their complete returned logs are read.

The native nonlinear process returned actual exit137 after the complete initial checks and before the first fifth-step checkpoint. Its saved file contains only the initial state; no accepted-step improvement or terminal success is inferred. The complete public cold continuation takes over the same problem.
