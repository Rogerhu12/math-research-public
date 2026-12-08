# Two true face-constrained steps retain the complete thirty-ninth sphere

**可信度：数值证据；共同度量与连续裸管仍未完成。**

Run [48026571099](https://github.com/Rogerhu12/math-research-public/actions/runs/48026571099), job 147340629896, starts only from the [actual thirty-seventh sphere](2026-12-08-two-qualified-real-steps-retain-the-complete-thirty-seventh-sphere.md). Its trigger is f8a6584d8fa518ac8b7ffdb096a0a9630800e6f2. The wrapper is 0ea33e60847820ef88ddd68e64bbcb91b9889958, the true face helper 6133e59cfdacc2dc2fdd6e1d965dfc74c675afed, the focal cone 1ba77b16d2eed3455047b8834c4c9702d08b4d51, and the whole nonlinear field driver d1e125d04babe9da5e3536ee6934d4b1dd70f842. Scientific time is 4871.421252197 s; outer time is 4871.813205597 s. The exact triggering configuration SHA256 is a9ac768b52ac24434c8adb2356abe324461d7e56c315926de0287c694840b88d.

## Actual changes

| Actual joint step | Factor | Log peak | Relative Gram peak | New cones |
|---:|---:|---:|---:|---:|
| 38 | 0.43376469569201975 | 0.22020214067292132 | 0.24632863883580702 | 3 |
| 39 | 0.4165169018898688 | 0.2170543930633748 | 0.24241167887708115 | 2 |

There were five new cones, four successful same-base exchanges and two actual accepted endpoints. Cone 005 returned NumericalError. Its vector was rejected: the second accepted step uses the preceding qualified cone 004 at the same true base. All 316 retained physical/chart face constraints survive in the checkpoint. The complete work sets grow from 17531/11901 to 18667/12358 metric/geometry stations; no old cone, PDE, or accepted physical step is repeated.

The new face rows constrain proposal orientations. They do not replace the original nonlinear mesh checks. The complete accepted physical mesh has zero nonpositive faces and minimum signed face orientation 1.9045354185554895e-9. The complete spherical mesh has zero nonpositive faces, minimum oriented area 8.311112764855884e-12 and absolute degree one. Its minimum relative differential area is .8524059438593047 and minimum normalizer .9999999999999998. The sampled proposal JVP errors and the finite-difference face audit are preserved in the native log; neither is a continuous orientation certificate.

## Actual final field

The final log peak is .2170543930633748 and relative Gram peak .24241167887708115. The full relative eigenvalue interval is [.807078931134845,1.2424116788770811]. The log RMS is .15694376118286513 and the minimum target Gram eigenvalue .6368340298688691. The target metric still moves.

The actual diameter epigraph is 9.402746948223397, with working normal radius .9412746948223397. The maximum sampled curvature is 1.062020416306655; the minimum geometry pencil eigenvalue is .00034760830462298185. Point and inside-ball diameter maxima are respectively 9.402385502803954 and 9.402624130811386. Capsule support is .08116341397516101, and the maximum original finite geometry violation is zero.

Both nonlinear closed-waist parameters and all four positive-cap parameters remain frozen at this branch's original values. The modulus is 11.443909874013428 and the free polar density vector is [.14767234103520532,.17123785929717983,-.3599692048877888]. Hard relative metric error is 3.4638958368304884e-14 and the cap Darboux residual 6.807040695000488e-11. These hard equalities do not imply an exact whole-surface common metric.

## Exact continuation

Native artifact **16158181847**, **246085548 bytes**, SHA256 **9e7010342087f6abd895a17045fdb2e92e9a4d2e55030c8233976eb84683975e**, name actual-thirty-seventh-preserved-directions-48026571099-1, retains the complete field, original-material six-jets, coordinate map, radial snapshot, two basis banks, every actual station and every retained face. Its historical name identifies the input; the actual output count is 39. The local accepted count is two, the inherited physical count ten.

The unique successor is defined by [the thirty-ninth configuration](../computations/20261208-continue-the-real-thirty-ninth-sphere-with-actual-face-orientation.json) and trigger **5d1fdd95f8608e226b2d858c2e801e15748472dc**. It restores this exact artifact and reprices only the new actual field. Its source and all original nonlinear acceptance thresholds are unchanged.

The common metric error remains far above $10^{-6}$. Continuous chart invertibility, whole-surface reach, the changed moving-panel family and frozen-parameter refinement are still open. No finite mesh or solver termination is substituted for those requirements.
