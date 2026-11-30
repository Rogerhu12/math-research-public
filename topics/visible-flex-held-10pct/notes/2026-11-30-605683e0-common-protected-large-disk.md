# Actual common large pole disk of the full-inlet λ=0.77571875 shoulder

This record supplies the closed-disk part of R147. The angular protection parameter is exactly 0.77571875 and the true inlet is exactly 1. The physical peak and intermediate angle are the original 0.5381119021027165 and −0.8407551183838202. The later continuation at frozen support has a different physical peak. The full family and its protected open window remain open at this stage.

| Physical input | Immutable return | SHA-256 |
| --- | --- | --- |
| Actual shoulder state | run 46421846673, artifact 15379292858, `state.npz` | `dcd61c395c026c0c5896d6a22d229b6f7a92a080098ba689bd0c2604c616ec9c` |
| Its physical quintic | same artifact, `physical.npz` | `640417b44e76648a8f0d87d48970f5e810506aac920400b8a191d3b9a5e5ba8f` |
| Its nonlinear disk | same artifact, `cap-field.npz` | `e0b66a4e2c60ab7fc7b6ce7e08deb10ee609102ba58b6e368f0e925306f7f02a` |
| Shared shoulder tensor | 46425741409 / 15380468418, `protected-tensor.npz` | `f105e343850c2ee0c1dc4a17036dd2d6ef32d373f4225fafcb4609c960b0b451` |
| Physical cut | same artifact, `cut-cartesian.npz` | `cee9aa579838a56b4d1f3e299d67cd1e61b9b653b2c0b16c725824f49368331f` |
| Fitted horizontal basis | 46429711437 / 15382943094, `bound-polynomial/cartesian-cap-basis.npz` | `b4c185fbc7aa3f3950cc3189bbef28c684a128d458133c4071d7ee80d70448df` |
| Whole joined polynomial certificate | same artifact, `common-seam-certificate/continuous-cartesian-cap.json` | `c2246722489d47945e35107584bea1935348f7dc3b2487b0edeb1f9297291ec4` |
| Norm and fixed boundary witness | 46430062533 / 15385240015 | ZIP `1a605c927ce014306ea5828059a750f2f0bef3aac480f622f750f8b976c72925` |

The fixed `regular_cap_r052_w030.json` has SHA-256 `92ad381ae8802f0460df84259d8bc99b6fc59a2f90546efea0140e4cdd43eed1`. On the unjoined nonlinear height its exact radial development gives continuous relative metric error at most $2.798\,10^{-9}$, $A>0.70206$ and $D>0.90618$. The independent 513- and 1025-radius Cartesian evaluations with 1024 angles agree in position at common points within $6.942\,10^{-14}$.

On the same tensor the full analytic correction and its first two radial jets vanish at the seam. The common exterior-to-interior atlas has exact binary endpoint rate $-1078416525301911/1125899906842624$ and zero second derivative. `regular_tensor_cap.polynomials` returns exact rational monomial coefficients indexed by Cartesian axis and angular harmonic, in $r/R$. Axis $y$ uses sine and the other two axes use cosine. Its endpoint value and first two radial derivatives agree coefficientwise with the complete tensor. Angular differentiation gives every mixed and pure angular second jet. Run 46429711437 checks this identity, a global horizontal embedding lower bound 0.9896018, principal curvatures in absolute value below 1.313405, outward support above 1.0755353, and whole-disk relative metric error below 0.002174290.

Run 46430062533 uses the same exact polynomial and directly encloses the squared Euclidean norm. It subtracts the exact stored dyadic 2.2985906917614467 before applying the tensor-product Bernstein second derivative bound to the remaining polynomial. Outward tables on the cosine radial grid (4096 full-period nodes) and 2048 angular nodes, the exact angular reflections, and the certified normalized nodal deficit yield $|X|\le1.5329704404846194$ everywhere. The shoulder radius bound of 1.5363853526075706 controls the complete reflected surface. The R147 shoulder and this same-rim disk therefore give $D\le3.072771$, everywhere positive support, and $|\kappa_i|<3.1$. R23 gives reach at least $1/3.1>0.1D$ for this one closed surface.

At the prescribed seam point $r=0.52$ and $\theta=2\pi(465/2048)$, the directional relative metric error $g_{\theta\theta}/R^2-1$ lies in $[0.0011909579153981384,0.001190957919365854]$. Keeping the exact cut position as a function of material angle fixes this derivative for every differentiable replacement disk. Bringing the complete surface to $10^{-6}$ therefore requires changing the shoulder cut curve or its physical angular parameterization within the fixed-metric solve. The closed-surface metric upper bound from R147 is 0.002475701196. This does not meet the target.

Run the `regular_protected_cap.py` entry with the real joint directory, tensor directory, output directory, and `--protection .77571875`. The default protection parameter of one is reserved for a genuine full-inlet, full-protection field. All source, normalization and field hashes are checked before development.
