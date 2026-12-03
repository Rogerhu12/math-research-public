# R261. Periodic spatial development of the refined common annuli with continuous bounds for all three Gram entries

**Proved.** On each of the R254 cbb and R257 988d marked annuli $a=.018\le r\le b=.2566$, an explicit periodic quadrature of the finite $C^2$ original-equation fields produces a $C^2$ embedded graph in three-space. The radial metric entry is exactly the target $E(r)$. On the actual 626-cell fields the relative spectral error of the complete induced metric is less than $2.550\,10^{-12}$ for cbb and $2.552\,10^{-12}$ for 988d. Coarse and fine constructions below use exactly the same fixed metric and both complete marked Dirichlet traces within each curve, including its chosen relative inner mean. No circumference normalization or target-metric adjustment enters. These finite physical maps complement the exact annular isometries of R254 and R257. Their adjacent true outer slopes were quantified there.

## Radial development which uses only a continuous second jet

Write $g=E\,dr^2+r^2d\theta^2$, $E=1+w^2$, and $Z$ for physical height. Its exact defining field is a radial quintic Hermite interpolant of the stored dyadic Fourier jets on the exact rational mesh, plus its original physical base height. It is globally $C^2$, smooth in $\theta$, and $\pi$-periodic, including its first and second radial derivatives. Put
$$
 s=Z_r,\quad t=Z_\theta/r,\quad D=1-s^2/E-t^2,\quad
 l=\sqrt{1-t^2},\quad L=rl,\quad A=-st/l,\quad B=\sqrt{ED}/l.
$$
The positive horizontal reference metric is $h=g-dZ^2$. For an angle $\gamma$ let $T=(\cos\gamma,\sin\gamma)$, $N=(\sin\gamma,-\cos\gamma)$. The reference angular and radial vectors would be $LT$ and $AT+BN$. Their formal compatibility conditions require an angular connection $\Omega$ and radial connection $c$ given by
$$
 \Omega=(L_r-A_\theta)/B=
     \frac{1+s\,t_\theta/(1-t^2)}{\sqrt{ED}},\qquad
 c=(A\Omega-B_\theta)/L .
$$
These are the Levi-Civita connection of $h$ in the displayed orthonormal frame, by the two torsion equations. They involve at most second derivatives of $Z$. Prescribe the initial tangent angle
$$
 \gamma(a,\theta)=\frac{\pi}{2}+\theta+
 \int_0^\theta\big(\Omega(a,v)-\langle\Omega(a)\rangle\big)\,dv.
$$
Set $Y(a,\theta)=Y(a,0)+\int_0^\theta LT(a,v)\,dv$, choosing $Y(a,0)=-\tfrac12\int_0^\pi LT(a,v)\,dv$. Along each fixed material ray integrate
$$
 \gamma(r,\theta)=\gamma(a,\theta)+\int_a^r c(u,\theta)\,du,\qquad
 Y(r,\theta)=Y(a,\theta)+\int_a^r(AT+BN)(u,\theta)\,du.
$$
The spatial map is $X=(Y,Z)$. Since $\gamma(r,\theta+\pi)=\gamma(r,\theta)+\pi$, one has $Y(r,\theta+\pi)=-Y(r,\theta)$ and exact closure for every material circle. This choice fixes a single horizontal center and phase for the entire band. As $c$ is continuous, $\gamma_r$ is continuous. Both $A,B$ are $C^1$ in $r$ and smooth in $\theta$. Therefore $Y_{rr}$, $Y_{r\theta}$ and $Y_{\theta\theta}$ exist and are continuous across all radial joins. No third radial derivative at a join is required.

## Full continuous error propagated from the original scalar equation

With R243's convention $F=E(\det_g\nabla_g^2 Z-K_g D)$, the signed-polynomial certificate bounds $|EF|$. On each smooth radial cell, the graph in the product of the base $(\mathcal A,h)$ with the Euclidean line has normal vertical component $\sqrt D$, $\nabla_g^2 Z=\sqrt D\,\mathrm{II}$, and ambient tangential sectional curvature $D K_h$. The Gauss identity hence gives
$$
 K_h=-F/(E D^2),\qquad
 |c_\theta-\Omega_r|=|K_h|\sqrt{\det h}
       =r|EF|/(ED)^{3/2}.
$$
This identity is used cell by cell; $\gamma_\theta$ and $\Omega$ are continuous across every join, so integration introduces no point masses. On the actual fields $|\nabla Z|_g<.083$, $E\ge1$, and $(1-.083^2)^{-3/2}<1.011$. Set $v=\gamma_\theta-\Omega$. Its initial value is the negative of the one scalar mean defect $\sigma_a=\langle\Omega(a)\rangle-1$. Thus
$$ |v(r,\theta)|\le |\sigma_a|+1.011\int_a^r u\,f(u)\,du,\qquad f|_{I_i}=\sup_{I_i\times S^1}|EF|\text{ upper bound}. $$
Differentiating the **actual** radial integral gives the exact vector identity
$$
  \partial_r(Y_\theta-LT)=v(BT-AN),\qquad
  (Y_\theta-LT)(a,\theta)=0 .
$$
The multiplier length is $\sqrt{E-s^2}<1.003$. Both integrations now admit rational whole-cell bounds. If $I_i=[u,u+d]$ starts with a bound $v_i$ for $|v|$ and a running horizontal error $e_i$, advance by
$$
 v_{i+1}=v_i+1.011 f_i d(u+d/2),\qquad
 e_{i+1}=e_i+1.003\left(v_i d+1.011 f_i(ud^2/2+d^3/6)\right).
$$
Then $x=\max_i e_{i+1}/u_i$ bounds the continuous normalized tangent error $|Y_\theta-LT|/r$. This uses the increasing positive upper integrals, including interior points in each cell. The signed rotation mean is evaluated by R243's entire-angle integral. The source recomputes all $f_i$, the full gradient bound, positive convex angular Hessian and the target $E<1.005$ over each whole cell. The recurrences are evaluated with 240-bit outward-rounded rational interval arithmetic.

Since the actual radial vector equals $AT+BN$ exactly, $g^X_{rr}=E$. Cauchy--Schwarz and $L\le r$ give the other two normalized entries and the spectral estimate
$$
 \frac{|g^X_{r\theta}|}{r\sqrt E}\le x,\quad
 \left|\frac{g^X_{\theta\theta}}{r^2}-1\right|\le 2x+x^2,\quad
 \|g^{-1/2}(g^X-g)g^{-1/2}\|_2\le 3x+x^2 .
$$
This result bounds the actual three-dimensional map on every material point.

## Global embedding

The finite data give $|v|<10^{-9}$ on all four fields. For the convex sign $U=-Z$ the verified inequality $E U_{\theta\theta}+rU_r>0$ gives
$\int_0^\pi |t_\theta|\,d\theta\le 2\pi\sqrt{.083^2/E}$. Indeed, the negative part of $(U_\theta/r)_\theta$ is bounded pointwise by $\sqrt{.083^2/E}$ and its positive and negative integrals are equal. With $1\le E<1.005$, $|1/\sqrt{ED}-1|<.0035$ and $1/[(1-t^2)\sqrt{ED}]<1.011$. Consequently
$$
 \int_0^\pi|\gamma_\theta-1|\,d\theta
 \le\pi(.0035+2\cdot .083^2\cdot1.011+10^{-9}).
$$
The $\pi$-periodic function $\gamma-\theta$ ranges over an interval of length at most half this total variation. At each radius select the midpoint to measure the phase, obtaining a rotation $\beta(r)$ with $|\gamma-(\theta+\pi/2+\beta)|<.0137$. The pointwise tangent comparison gives
$|Y_\theta/r-e_\theta(\theta+\beta)|<.0172$ since $x<2\,10^{-11}$. Integrate a half-circle, using the exact antipodal identity with the very same origin at all radii, to obtain $|Y/r-e_r(\theta+\beta)|<.02703$. In particular
$$
 \det(Y,Y_\theta)/r^2 >
 .9965(\cos(.0137)-.02703)-(1+.02703)x>.9694 .
$$
The circle has winding number one by its proximity to the reference circle. Its polar angle is therefore a strictly increasing degree-one parametrization. Also $\det(Y_r,Y_\theta)/r\ge\sqrt{ED}-\sqrt E\,x>0$. At fixed horizontal polar angle the horizontal radius strictly increases with material radius, by these last two Jacobian inequalities. This proves global horizontal injectivity and hence spatial embedding for the whole annulus, including both boundary circles.

## Actual marked inputs and refinement

For each curve begin with its own R254 or R257 fine relative-height witness (626 cells). For its 313-cell comparison restrict that witness to the even-numbered material knots and then solve the original collocation equations again, with all interior values and all node slopes and accelerations free, using 97 cosine coefficients and 256 angular nodes per material half-period. Both continuous Dirichlet heights are fixed throughout. On 988d the physical relative inner mean is exactly the binary64 word for $-4.199151577721339\,10^{-11}$ at both levels. On cbb it is the R254 word for $-1.737879171975696\,10^{-9}$ at both levels. The precise placements of the exact zero-period solutions are within $1.1634\,10^{-11}$ and $1.1630\,10^{-11}$ of these two choices, respectively. A single additive physical reference height is used for each entire annulus.

| Marked curve | Cells | $\sup |EF|$ | $|\sigma_a|$ | $\sup|Y_\theta-LT|/r$ | Relative spectral Gram error |
|---|---:|---:|---:|---:|---:|
| cbb | 313 | $1.912251\,10^{-8}$ | $4.198\,10^{-14}$ | $1.20902\,10^{-11}$ | $3.62704\,10^{-11}$ |
| cbb | 626 | $1.199475\,10^{-9}$ | $1.001\,10^{-15}$ | $8.49701\,10^{-13}$ | $2.54911\,10^{-12}$ |
| 988d | 313 | $1.912243\,10^{-8}$ | $4.198\,10^{-14}$ | $1.20902\,10^{-11}$ | $3.62705\,10^{-11}$ |
| 988d | 626 | $1.199469\,10^{-9}$ | $1.006\,10^{-15}$ | $8.50542\,10^{-13}$ | $2.55163\,10^{-12}$ |

All entries are upper bounds. The full relative Gram bound decreases by a factor greater than 14.2 on each fixed marked problem. On the finer 988d field the cross and angular entries are below $8.50542\,10^{-13}$ and $1.70109\,10^{-12}$, respectively, and the full connection error is below $5.11947\,10^{-12}$. The strict gradient bounds on all four trials are less than $.080647$. The finer jet and complete signed row hashes are those of R254 and R257. The corresponding cbb coarse hashes are 2cfdea5c7f07a4bf79c2a2d0417743b434a12bcd6e6cbceb2db6b39bd3100179 and 6d94f6c78f748bcfb8d0aa27944772bc3f63c4f3f80b1509f6ff852c49268dfd. The 988d coarse hashes are 45f4f5a6924fec2410aeefc711dbaefe91a3e7c3086d4987575e7d23a41131f6 and dfd2e9b08ff359ec3b99e84d49ff97155b6f27d88ff7876cfe21b917405c695f.

The actual 626-cell `points` evaluation on 988d at material $(r,\theta)=(.2566,\pi/4)$ gives approximately $(.181470071539418,.181403827574467,1.22135581824719)$ in the displayed center and phase. This coordinate uses an ordinary numerical evaluation of the defining integrals. The metric and injectivity estimates above are independent of its quadrature error.

Run `node joint_radial_development.cjs coarse RAW GEOMETRY TUNED COARSE` to construct each separate coarse return. Run `verify RAW GEOMETRY WITNESS RECEIPT` for either grid; `points RAW GEOMETRY WITNESS POINTS 2` exports five actual marked rays using the specified RK4 substeps per radial cell. Inputs are R254/R257's original raw and geometry files and their own generated tuned fields. The witnesses, closed-cell arrays and Cartesian samples are regenerated outside the repository. The physical outer slope discrepancies from the neighboring cap collar are retained; the theorem by itself does not glue either annulus to its caps.
