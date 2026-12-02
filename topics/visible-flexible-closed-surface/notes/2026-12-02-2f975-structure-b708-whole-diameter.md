# A complete diameter bound for the 512-span b708 waist

For the terminal physical field of the [three nested steps](2026-12-02-2f975-structure-nested-seven-grid-steps.md), the entire closed image has initial diameter less than **3.689847121**. Combining this with its exact material triangle lower bound gives
\[
 \delta_{\rm mat}/D_0
 > (195937557923202157227013/10^{24})/3.689847121 >0.05310.
\]
This material bound permits the full $\mathrm E(3)$ group, with the original four marks. The curvature and global normal-tube requirements need their own bounds on this field.

## Full radius certificate

For every fixed radial parameter, $f(u)=|X(v,u)|^2$ is a trigonometric polynomial of degree at most 214. Its second derivative in the physical azimuth is $2(|X_u|^2+X\cdot X_{uu})$. At an extremum the first derivative vanishes. With $N=768$ full-circle nodes, Bernstein's inequality applied to $f''$ gives
\[
 \|f''\|_\infty\leq \frac{\max_j|f''(u_j)|}{1-(214\pi/N)^2/2},\qquad
 \max f\leq\max_j f(u_j)+\frac{(\pi/N)^2}{2}\|f''\|_\infty .
\]
At all azimuth nodes the four active radial charts use closed interval enclosures, the R435 shooting-root bounds, the physical meridian arclength and the quintic basis interval in its actual parameter. The static inner region has horizontal radius at most 1.02 and absolute height at most $c f_z+10^{-3}$, including the R395 marks of amplitude at most $10^{-7}$. Its squared norm is at most 2.469556207. The time-dependent active image is a rotation and the other patches stay still, so the radius bound holds at all times. The diameter inequality $D_0\leq 2\max|X|$ follows for the full image.

| Radial denominator | Full-circle angular nodes | Active nodes on closed radial intervals | Active squared radius upper | Full diameter upper |
|---:|---:|---:|---:|---:|
| 512 | 768 | 1,579,008 | 3.407902846466 | 3.692101215550 |
| 1024 | 768 | 3,151,872 | 3.403742942702 | 3.689847120249 |

Archive SHA-256 `57bec7461e0c96a08d40ebaf1cf3b7ddfbb5f42dcda33a0bc5f9e416120861be`. Coefficient SHA-256 `b708efd7661925878f0e3076fa8c3e4c7656057493e80a72a4c139095fc567c0`. The [diameter script](../scripts/2f975-structure-whole-diameter.py) has SHA-256 `2ef540b447bcbf8e419bff2963974a0a1d5786e8470cf27a6763f31585ad6086`. Use `python 2f975-structure-whole-diameter.py "$b708" --rad 1024 --angles 768 --arc 8192`. Raw receipt SHA-256 `a112b23b4e9e58168aa0558df14e37da4e6ce75591b64be9216849c277048c69`, and `3ff8c67826d4b53a89785b2037de7e089f7594e60795f65b3cfab7d2556e047c` for the 512 run.
