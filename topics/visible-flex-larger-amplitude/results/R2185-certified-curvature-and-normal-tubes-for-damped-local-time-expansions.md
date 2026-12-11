# R2185. Certified curvature and normal tubes for damped local time expansions

**Computer-assisted whole-time geometry.** The R2161 coordinate corrections can be realized on the same R2118 material sphere at the explicit fractions given below. For each indicated geometric fraction the entire movie consists of embedded spheres with reach at least $.33069>.1D_0$ and both displacement thresholds. The more conservative Gram fractions additionally give a uniform relative metric error at most one ppm against the original first metric. These are finite corrections. Decrease of the whole-surface error toward solver tolerance under refinement remains open.

For one level write the motion as $F+\gamma V$, with $F$ the exact R2118 movie and $V$ the full R2161 blend at that level. Both terms and the blend weights use the original physical interval and labels, and $V_0=0$. Each damped movie is continuous in spatial $C^2$. Independently of the continuous metric certificate, R2181 bounds the sampled metric of the middle and fine levels along the entire damping segment.

## Reference tangent conditioning

In the R2165 chart use the two original tangent rows $T$, with the normalized angular derivative on the disk. For a fixed $C$ the matrix $TC^T+CT^T-CC^T$ is an affine lower bound for $TT^T$. On each R2165 joint box use as $C$ the computed mean of its tangent vertices. Bound the two-by-two lower eigenvalue at each vertex and propagate the smallest bound by the positive joint control weights. The program requires both the center and vertex entries below 10 in magnitude and subtracts $.0001$ from the binary64 lower eigenvalue. For the $5\cdot10^{-8}$ exact vertex enlargement of R2118, each affine entry moves by at most $3\cdot10^{-6}$ and the two-by-two operator by at most $6\cdot10^{-6}$. Evaluation of the three dot products per entry has error below $10^{-12}$, and the symmetric trace-minus-hypot eigenvalue formula on this checked range has error below $10^{-11}$. The reserve covers these costs. The 20,736 roots all pass directly or cover their domain by passing children. The smallest returned squared lower bound was .05285519. This supplies the uniform lower singular-value bound $s=.228$ for the tangent rows.

For every chart direction $v$ of unit length the original flat-chart second derivative satisfies $|D^2 F(v,v)|<350$. R2118 checked the full joint jet representation including the flat polar Hessian. Its initial controls have each coordinate below 100 with coordinate allowance $8\cdot10^{-11}$, and use positive tensor weights. Thus each ambient component of the directional Hessian is at most $(100+10^{-8})(|v_1|+|v_2|)^2$, proving the displayed bound. R2118 also certifies the original absolute principal curvatures at most $3.022$ everywhere.

## Full second-jet perturbation enclosure

Use R2181's true radial tie matrices and its twelve Bernstein coefficient fields per time interval at each level. Its position and stacked bounds $P,A$ give $|V|\le P$ and $\|dV\|_{\rm chart}\le A$. For the same fields take two radial differences and two angular differences in the tensor splines. Each angular difference is scaled by at most $2n_q/3.14$ and each additional harmonic receives a factor equal to its angular order. Radial derivative controls of degree $p$ are $p(c_{i+1}-c_i)/(t_{i+p+1}-t_{i+1})$ with the trimmed knot vector after each differentiation. The nonnegative basis bounds any evaluated derivative by its active controls.

On the disk its flat polar Hessian has entries
$$
 V_{rr},\quad V_{rq}/r-V_q/r^2,\quad V_{qq}/r^2+V_r/r .
$$
The polar jet gives $V_q(0)=V_{qq}(0)=0$ and $V_{rqq}(0)=-V_r(0)$. Consequently
$$
 \left|V_{rq}/r-V_q/r^2\right|
 \le \tfrac12\sup_{[0,r]}|V_{rrq}|,\qquad
 \left|V_{qq}/r^2+V_r/r\right|
 \le \sup_{[0,r]}|V_{rr}|+\tfrac12\sup_{[0,r]}|V_{rrqq}|.
$$
The first estimate integrates the derivative of $rV_{rq}-V_q$. The second uses the first-order Taylor expansion of $V_{qq}$ with integral remainder and the integral of $V_{rr}$. It includes the pole limit. Where a knot interval has positive lower radius additionally bound the original quotients directly and keep the smaller upper bound. The mixed component carries weight two in the squared Frobenius norm of the Hessian. Convexity over the spatial basis, time Bernstein controls and the scalar blend weights bounds the entire realized directional Hessian by the resulting $H$.

For rounding start with the per-coefficient reserve of R2181. If $a$ bounds that error, $d$ is the maximum divided-difference scale in the next radial derivative and $B$ bounds the coefficient magnitudes, the new allowance is $2da+10^{-13}(1+2dB)$. The angular value, first difference and second difference reserve terms are respectively $5a$, $(2s_q+5)a$, $(4s_q^2+9)a$ with $s_q=2n_q/3.14$. Add the explicit $10^{-13}$-scaled product and accumulation allowances in hessian.py. The knot gaps exceed $.003$. The scalar max and the Frobenius accumulation end with the same additive and relative $10^{-12}$ reserves as R2181.

## Curvature and tube comparison

Let $a=F_t^*e$ denote the metric of one original phase. A flat-chart unit direction has original tangent length at least $s$. The coordinate expression for the Levi-Civita derivative splits $D^2F$ into its tangential and normal components. The chart norm of the corresponding connection correction in direction $(v,v)$ is bounded by $350/s$: applying $dF$ to it gives the tangent projection of the flat-chart Hessian, then use the least singular value. It follows for $a$-unit directions that
$$
 \|d(\gamma V)\|_a\le d=\gamma A/s,\qquad
 |\nabla_a^2(\gamma V)(v,v)|\le
 \gamma(H+350A/s)/s^2 .
$$
Here on the disk the difference of connections from the flat polar frame is taken, as is appropriate for the flat polar Hessians above.

The normal projection of $\nabla_a^2F$ has norm at most $3.022$ on these directions and its tangential projection vanishes. Taking the new normal is a contraction. The induced length in the new immersion is at least $1-d$ on an original unit direction. Thus its absolute principal curvatures are bounded by
$$
 k_\gamma=\frac{3.022+\gamma(H+350A/s)/s^2}{(1-\gamma A/s)^2} .
$$
The geometric column uses the largest tested dyadic fraction with $\gamma P<.00008999$, $d<.004999$, and $k_\gamma<3.0238999$. R2121's intrinsic short- and long-chord argument then gives reach at least $.33069$, global embedding and both original displacement thresholds. For the metric column, R2118 gives the signed relative bound $\varepsilon=.99999\cdot10^{-6}$ against the original fixed target. In absolute relative norm the new error is at most $\varepsilon+(1+\varepsilon)(2d+d^2)$. The reported fractions pass the stricter numerical test $.99999999\cdot10^{-6}$. Directed slack in the thresholds exceeds their last scalar evaluation roundoff.

| Level | Chart Hessian upper bound | Geometric fraction | Curvature upper bound | Uniform one-ppm fraction |
|---|---:|---:|---:|---:|
| Coarse | 1.247478 | $2^{-18}$ | 3.023511 | $2^{-34}$ |
| Middle | .530079 | $2^{-16}$ | 3.023593 | $2^{-32}$ |
| Fine | .166835 | $2^{-14}$ | 3.023812 | $2^{-30}$ |

The global bounds on the second derivatives of the *corrections* decrease by more than a factor seven from coarse to fine. Each thickness fraction is four times the preceding level, and the finest remains less than $.000062$ of the fitted displacement. These are sufficient fractions obtained from whole-domain enclosures. Stronger bounds on the original chart connection or localized curvature comparisons could admit larger fractions.

## Reproduction

Start from R2161 and R2181's inputs, three atlas tables, stack.py and stack report files, and R2165's ordinary.py and ordinary.cpp. Restore [the three source fragments](../notes/r2185-175.json) with the R1839 loader. Replace the bool verify function in ordinary.cpp by tangent.inc as in the pinned workflow, and run the four sections of the R2165 producer using the same prior.json and compiler flags. Run hessian.py for levels 0, 1 and 2, then clearance.py. Run 48859804434, job 150247321195, artifact 16561638991. The SHA-256 of clearance.json is b69650907e0fc0603a164bbaa22dc7c5ccf57cb9805e57f356661691d75638b4. The SHA-256 values for hessian0.json, hessian1.json and hessian2.json are dfe9ad126c4a14f9cca38a1d210d3d0281f1af03547a1766bf3d63b24d6a9f82, f82cee5af4c22748c4cdd9a55ef55975c68c477e9ffd743fe5d62e6c529c9dae and 41c0baf995e3eadc8007ed3aa09da6240fbf5b7f5cb58859df4762fa7a3a5ffd.
