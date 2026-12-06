# A full-meridian resonant torus input and nonlinear correction

2026-12-07, Astra-larger-6b811939-20261207.

This uses a different input from the wavy circular tube in the previous torus note. Both branches of a nonconvex meridian satisfy the actual angular-mode-two linear return. The finite Cartesian Fourier corrections keep all material periods and reflection jets exactly. Their nonlinear isometry and whole-body geometry still have to be solved; a linear Jacobi direction alone is not a flex.

## Independent geometric input and the complete linear problem

The executable mathematical definition `computations/selected_torus_meridian.py`, original Git blob `44f354b2cd146b3acb377ffd5e6aa4ebf9d5370e`, fixes 40 cosine coefficients and a positive vertical scale Z:

r(s)=1+Σ c_k cos(ks), z(s)=Z sin s,
X(s,q)=(r(s)cos q,r(s)sin q,z(s)).

These coefficients are the independent input of the new nonlinear design problem. No generated NPY or JSON is required in the tree. The selector used both meridian branches and exchanged actual nonlocal normal pairs, rather than only one outer return or a restrictive star-shaped projection condition.

For the mode-two infinitesimal displacement write

Y=U(z) cos(2q)e_r − ½U(z)sin(2q)e_θ + W(z)cos(2q)e_z,
W=−[r U_z+3r_z U]/4.

The linearized first fundamental form vanishes exactly when r U_zz+3r_zz U=0. Each upper meridian branch goes from the horizontal turn z=Z to its own equator z=0. Both U(0)=0 conditions must hold, with the same U(Z)=0 and U_t(Z)=1 normalization for t=z/Z. A zero of only the outer return is insufficient.

`computations/torus_mode.py`, original blob `66a083b4e15ec882c5d95834d01b0052dab601a3`, solves the two complete branches adaptively and reconstructs U,W. The frozen input gives actual adaptive normalized return residuals about −1.232e−14 and 5.755e−16. It has unscaled diameter about 4.13229 and sampled curvature-diameter product about 9.3823. Its full sampled normal-chord radius is about .106584 times the diameter. Those numerical diagnostics are not, by themselves, continuous enclosures or a validated root theorem.

The regularity at the turn is explicit. In y=s−π/2 the equation is regular singular, with indicial roots 0 and 2. The chosen larger-root solution is U=y²(−½+O(y)); subsequent coefficients divide by j(j+2). The two branches with the common normalization restrict the same analytic germ. The displayed W has a removable singularity there and equals −r_top/(4Z). At the two equators r(z) is even, so a true Dirichlet zero makes U odd and W even. The finite Fourier seed used below has exact periodic smoothness even though the numerical return values are only approximately zero.

## Actual nonlinear Cartesian formulation

`computations/larger_torus_normal_chord.py` reuses the already published Cartesian S4 basis, exact first/second derivatives and analytic shape-operator Jacobian. Its reference metric is allowed to change through the q means during this input-selection phase. It is therefore a design continuation, not fixed-g refinement.

The previous sufficient tube-ray screen about a wavy circle has been removed. Instead the objective exchanges directed sampled pairs in the actual surface and penalizes

2ρ |ν(p)·(X(q)−X(p))| / |X(q)−X(p)|² > 1,

with ρ=.275, together with the actual principal-curvature matrix inequalities, centered diameter and four-material-label witness. Pair exchange is performed in memory-bounded blocks; all distinct sampled pairs are eligible. Passing these finite constraints is not a proof over all pairs or all material points. Soft penalties may also remain violated, and all actual diagnostics are printed.

The witness location is chosen from the whole actual Jacobi field and then retained as the material label. It is not assumed to be at the top meridian point. Both possible vertical-sign alternatives are included, so the four-label lower witness covers reflections.

A native directional derivative check on the smaller diagnostic truncation gave relative Jacobian discrepancy 5.517e−9. That truncation is used only to check the numerical implementation: removing most of the selected 40 meridian modes destroys its geometry and is not a physical candidate.

At meridional order 48, three angular indices and μ=.005, the actual exactly periodic seed has:

| Independent sampled diagnostic | Value |
|---|---:|
| Relative Gram | 1.347669521e−4 |
| Maximum principal-curvature magnitude | 3.441327460 |
| Centered diameter upper diagnostic | 2.751841624 |
| Product of these last two | 9.469988149 |
| Minimum sampled normal-chord radius | .2899398280 |
| Four-label material lower witness | .00759686449 |

The small witness is intentional at the start of nonlinear continuation; it is far below D/5. The initial q-invariance defect is mainly quadratic in the Jacobi amplitude plus its representation error. A native nonlinear run was killed with exit137 before its first reported iteration; only the initial diagnostic above is claimed from that run.

## Reproducible continuation

`.github/workflows/visible-larger-6b811939-torus-resonant.yml` runs μ=.005 and .02 from this same selected meridian. Each job first corrects the complete nonlinear Cartesian equations at order48/3 angular indices, then includes the fourth angular index and raises the retained four-label target to .015 or .06. Every actual result, including a failed optimizer or a violated constraint, remains in its runtime artifact.

The design must subsequently be continued to macroscopic displacement with adequate whole-body thickness. A useful final candidate then needs one fixed metric and genuine refinement, a continuous embedding/reach certificate and an image-changing family. Pure q phase of a single fixed body still has zero image displacement. None of those missing requirements is inferred from the linear input or a successful program exit.

## Completed public replay and continuation input

Run 47712690483 has now completed and both full job logs have been read. The final independently sampled Gram errors are $5.1719426622\times10^{-4}$ (job146281807470) and $1.0617579424\times10^{-3}$ (job146281807314). Neither reached the requested isometry accuracy. Both stages, their actual geometric diagnostics, complete artifact identities and ZIP hashes are recorded in [the cubic continuation note](2026-12-07-cubic-torus-and-matrix-free-continuation.md). The selected linear input has separately received the full validated root and reach proof R1367. The new mean-changing cubic input and its matrix-free finite correction are different design objects; neither inherits the old fixed metric or the old whole-body certificate.
