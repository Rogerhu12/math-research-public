# Cooriented packet positions with the original transverse metric

This construction starts from the degree-four polynomial in $a^2$ defined at `6d7145d51415363c6152629fad8f4ce5e964e25c`. The scalar target is the complete R407 48-phase metric $g$. The initial normalized transverse angle and the physical longitudinal coordinate use the same finite amplitude coefficients as that parent. In particular the position, its first-coordinate derivatives, and the turning-angle derivatives are evaluated using the polynomial. The older finite-difference realization is a separate input.

Write $X$ for the first Cartesian coordinate, $W=X_y$, and $L=\sqrt{g_{yy}-W^2}$. For a turn $v$ and a fixed transverse function $h$, reconstruct the other coordinates by integrating $L(\cos\psi,\sin\psi)$ in material $y$, where $\psi=a(\beta v+\gamma h)$. The two moment equations prescribe the horizontal displacement $8w$ and vertical displacement zero across the full width. This gives $G=g_{yy}$ wherever the positive square root and the two-moment solution exist. For $a=0$ the transverse tangent is the original constant vector. Off the flat seam the two moment residuals are evaluated after division by $a^2$ and $a$. Their spatial derivatives are obtained from the same two-by-two implicit matrix. Six real material jets then determine both the first and second forms.

The coefficient accessor is `63eb8363079efc22b83f64643f6f8114c7ce6c41` and the working solver is `d7648ba73a97848bd12cb304b063a74cba75e520`. In the physical fixture the extracted first-coordinate and angle components agreed with the source position to $6.94\cdot10^{-18}$. Two nonzero Gram Jacobian columns of sizes $3.17\cdot10^{-7}$ and $2.52\cdot10^{-8}$ agreed with central differences to $1.67\cdot10^{-13}$. Reflection discrepancies were zero at the tested points. The transverse discrepancy relative to the reconstruction's own 6828-node quadrature was bounded by $4.19\cdot10^{-16}$ there, and the largest end-jet closure residual was $7.78\cdot10^{-16}$.

## The first full-width solve

Run [46459302195](https://github.com/Rogerhu12/math-research-public/actions/runs/46459302195), job 141990820428, completed both fixtures and the full three-grid experiment. Its two selection grids had respective parent peaks $6.0532163252\cdot10^{-6}$ and $6.0238492814\cdot10^{-6}$. The independent $39\times67\times14$ parent peak was $6.0596737662\cdot10^{-6}$, at $(x,y,t)=(.168218276,-.003118642,\pi)$, with sampled maximum absolute principal curvature $8.937111$.

| Step length | First grid peak | Second grid peak | First grid curvature | Then-used lower estimate for held separation |
| --- | ---: | ---: | ---: | ---: |
| 1 | $5.283176748\cdot10^{-6}$ | $5.284479766\cdot10^{-6}$ | 9.071698 | .054694385 |
| .5 | $5.667952179\cdot10^{-6}$ | See job log | 9.002764 | .055014940 |
| .25 | $5.860527081\cdot10^{-6}$ | $5.819773948\cdot10^{-6}$ | 8.968004 | .055172414 |

No trial passed the complete historical numerical acceptance rule. Consequently the selected field equals the new zero-control parent. In particular the independent grid is a parent observation. The four-node angular-panel quadrature used in both training runs differed from the independently evaluated 12-node frozen target by about $1.21\cdot10^{-13}$ in $G$ already at the parent. The algorithm compared this to $8\cdot10^{-15}$. The five-node independent observer instead gave $1.56\cdot10^{-15}$. This quadrature diagnostic and the pointwise spectral target concern different numerical scales. The original one-sided support test used the far point $y=.699$. The inlay's actual endpoint grip angles change under the homogeneous two-moment ansatz.

The archived 243d control of the older R412-based branch was verified separately in the same job. Raw coefficient SHA-256 `243d30a112413d0835645324d7996f837db00790d3d536264dde1c75fc1c0224` reproduced its independent peak $9.5741408163\cdot10^{-7}$. Six-jet reflection error of its explicitly even-turn field was $1.74\cdot10^{-17}$. This control uses a different position ansatz from the cooriented polynomial.

## Relation of the position parameterization to transverse curvature

For any physical position with transverse metric $G$, write $P_y=\sqrt G\,T$. In an orthonormal frame with first Cartesian unit $e_x$, let $e=(\cos\psi,\sin\psi)$ in its orthogonal plane and $e^\perp=(-\sin\psi,\cos\psi)$. Write $T=(\sin\rho,\cos\rho\,e)$ and $P_x=(X_x,m e+b e^\perp)$. On a material band where $\rho=H(x,t,\psi)$, direct differentiation gives
$$
(P_x\times T)\cdot T_y
=\bigl[\cos\rho\,(X_x\cos\rho-m\sin\rho)-bH_\psi\bigr]\psi_y.
$$
Thus a positive bracket transfers the sign of the physical plane turn to the actual normal curvature even arbitrarily near a zero of $\psi_y$. Equivalently it is enough to bound $|b\rho_y|$ relative to $|\psi_y|$. For the original packet pulse the explicit soft-end formulas give $4p(1-p)/|p_y|\le w(.476)(.985)<.00455$ on its open sloped segments. At either soft end this follows by bounding $\min(p,1-p)/|p_y|$ by $w(.476)(.015)/2$. In the interior $1/|p_y|=w(.476)(.985)$. These identities provide local bounds for the transverse derivative of longitudinal displacement in candidates designed to preserve the sign.

A follow-up ansatz fixes the real material angle on the complete held rectangle prior to solving the two closure moments. It uses six smooth transverse turn directions with zero derivative on the protected material bands, permits both odd and even first-coordinate perturbations, and tests the true signed normal curvature on the original metric's elliptic sample. The bracket above is an additional condition for a continuum sign conclusion. The numerical observations in this note give no continuum curvature or convergence assertion for the new cooriented candidates.

## Fixing the relative grip orientation

A first inhomogeneous trial increased the grip angle by $0.3\%$ and allocated a constant angle to the wide material band containing that rectangle. Its genuine nonzero Gram Jacobian fixture passed. At $(a,t)=(1,2.7174776453551712)$ the two closure equations failed. Independently eliminating the vertical equation on the actual first-moment wings gives a stationary normalized horizontal residual $-1.69310\cdot10^{-7}$ at $\beta=.03828664015$ and $\gamma=.00079971999$. This is a measured loss of horizontal slack for that design.

There is a simple corresponding concavity test. Write $\psi=b+a(\beta v+\gamma h)$ with the nonnegative vertical direction $h$. Along any vertical-closing branch $\gamma(\beta)$ let $q=v+\gamma' h$. Put $R(\beta)=\int L\cos\psi-8w$ and $\eta=\int Lh\sin\psi/\int Lh\cos\psi$. Two differentiations of the vertical constraint give
$$
R''(\beta)=-a^2\int L(\cos\psi+\eta\sin\psi)q^2.
$$
Thus the reduced function is strictly concave on any branch with $|\psi|<\pi/4$ and nonzero $q$ in positive measure. A useful choice takes the horizontal scale direction to be $h v_0$, with the unperturbed angle $a\theta v_0$. For $d\mu=Lh\cos(a\theta v_0)\,dy/M$, $M=\int Lh\cos(a\theta v_0)$, the reduced first derivative at the unperturbed angle is $-aM\,\mathrm{Cov}_\mu(v_0,\tan(a\theta v_0))$. Its absolute value is at least $a^2\theta M\,\mathrm{Var}_\mu(v_0)$, by applying monotonicity to two independent copies of $v_0$.

The next physical construction retains the original fixed grip angle. It keeps the true cooriented profile throughout its own central band, and scales the outer wings. A 99-point amplitude/phase diagnostic of those directions before optimization gave a vertical root of absolute value below $3.11\cdot10^{-17}$, a normalized horizontal residual below $7.00\cdot10^{-18}$ and a magnitude of the reduced derivative above $.000381$. The endpoint estimate now uses the genuine shell point $(0,.70960,-2h)$ and the directed diameter bound $D\le1.105771121681388554$ from `4d7727f2cc7f3b4df42187e01c5de0a85e9f7bd2`. Each new position must still have its own true endpoint poses, remain in the original shell projection, and stay above the bottom supporting plane.

## Measured refinements with the held band retained

Run [46462726598](https://github.com/Rogerhu12/math-research-public/actions/runs/46462726598), job 142003025963, used `390c54d51e6cea5e2d91e94a1f9b6e90f683ca3f`. The nonzero physical Jacobian fixture reproduced its two columns to $1.12\cdot10^{-13}$ and $5.67\cdot10^{-14}$, and its own transverse discrepancy was below $5.0\cdot10^{-16}$. The original and final grip tangents were exactly $.0406$ and $-.0406$ numerically. The true starting positions of their centers in the hull frame were $(0,.00485158818131,-.00022047861699)$ and $(0,.00484803012008,.00000393711816)$. With the farther bottom point the measured initial support estimate was $.0561875916$.

| Raw physical control SHA-256 | Step | First peak | Second peak | Least signed transverse curvature on the original 13-phase probe |
| --- | ---: | ---: | ---: | ---: |
| Zero | 0 | $6.053218\cdot10^{-6}$ | $6.023851\cdot10^{-6}$ | .00541063 |
| `fa669ad1ccc4a63bab9bc4f8de239e70d131742545cb86145f8de20471306d52` | 1 | $5.343202\cdot10^{-6}$ | $5.346567\cdot10^{-6}$ | .00525665 |
| `0c024d189625d37d4e327ac5a625dcd4bef1f0660fe9ead084b5681d515e0aab` | .5 | $4.907889\cdot10^{-6}$ | $4.959578\cdot10^{-6}$ | .00527915 |
| `a946f2d5fd25dce537fdfb7578b91630df12a8b380fadc616451176d33f80939` | .5 | $4.667963\cdot10^{-6}$ | $4.710728\cdot10^{-6}$ | .00526593 |

Every one of the 12,636 positive-curvature sample comparisons retained its prescribed orientation at each of the listed states. On the independent $39\times67\times14$ comparison the metric peak decreased from $6.05967471\cdot10^{-6}$ to $4.94869891\cdot10^{-6}$. Its maximum curvature rose from $8.937111$ to $11.255756$, above the required curvature budget, despite the two selection meshes reporting $8.935160$ and $8.932713$. That independent observation excludes treating a946 as a reach-certified refinement. Its actual raw coefficient bytes can be recovered from the independent observation row and SHA above. The mathematical curvature and rank of the original 34a2 position are separate.
