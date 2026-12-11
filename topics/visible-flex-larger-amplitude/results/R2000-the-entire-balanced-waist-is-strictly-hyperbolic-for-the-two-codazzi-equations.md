# R2000. The whole balanced waist is strictly hyperbolic for the two Codazzi equations

On the unchanged R1808 metric there is one full circular neighborhood of the marked waist on which $K<0$, uniform throughout the balanced $d$ bracket. This gives a real smooth Cauchy problem for the full shape tensor directly from the angular and mixed components of the physical framed waist, simultaneously for the entire material motion. Its two equations have a conservative difference form whose known forcing contains the exact factor $t(1-t)$.

### Sign on the complete launch circle

Write $u=\cos q$, $v=\sin q$, $e=.332$, $A=c+d$, $B=e(c-d)$ and $\sigma=\sqrt{1+b^2}$ with $c=\sqrt{1+b^2+d^2}$. The horizontal positive-endpoint waist curve is $((Au+Bu^3)/\sigma, v-ev^3)$. Its meridian tangent points vertically upwards. The horizontal part of $X_{xx}$ is
$$ {p_1\over2}\big((Au-3Bu^3)/\sigma,\ v+3ev^3\big),\qquad p_1=P'(0)>0,$$
using the exact R1992 meridian jets. Write $V_h$ for the horizontal angular tangent. The chosen normal has horizontal coordinates $( (V_h)_2,-(V_h)_1 )/|V_h|$. Therefore
$$
 \mathrm{II}_{xx}={p_1\over 2\sigma |V_h|}
 \left[u^2(1-3ev^2)(A-3Bu^2)+v^2(A+3Bu^2)(1+3ev^2)\right]>0.
$$
Each bracketed term is nonnegative, at least one is positive, and the inequalities $3e<1$, $A>3B>0$ are strict over the whole bracket. Also $\mathrm{II}_{xq}=0$ and $\mathrm{II}_{qq}<0$ by R1972. Thus $\Delta=K\det g<0$ everywhere on the waist. The metric is the same for both endpoints and for all phases. Compactness of the waist and the closed bracket, followed by continuity in $x$, gives the common strict collar. No explicit lower bound on its width is claimed.

### Conservative Cauchy evolution on the fixed metric

Let $h,m,n$ be the covariant shape components and eliminate $h=(\Delta+m^2)/n$. For $U=(n,m)$ the two Codazzi equations have flux $(-m,-h)$. The principal matrix has eigenvalues $(-m\pm\sqrt{-\Delta})/n$. These are real and distinct for $\Delta<0$ and $n<0$. Smooth strict hyperbolicity on the compact launch cylinder gives a common positive existence time in $x$ for a bounded smooth family of waist data satisfying the same strict bounds. This uses smooth periodic Cauchy theory, so the waist controls can vary smoothly without analyticity. The compatible framed waist and flat development then give the actual periodic isometric immersion on this collar. A continuation to a finite strip with bounded smooth metric coefficients remains regular while the range of $(n,m)$ is compact in the strictly hyperbolic chart and their first angular derivatives remain bounded; this follows from differentiated symmetrizable hyperbolic energy estimates. The estimates do not pass through a zero of $K$.

More explicitly, take the affine interpolation $(\bar h,\bar m,\bar n)$ of the two known endpoint tensors and put $N=n-\bar n$, $M=m-\bar m$, $H=h-\bar h$. With $L=\det(S_1-S_0)$ and $\tau=t(1-t)$,
$$ H={\tau L+2\bar m M+M^2-\bar h N\over\bar n+N}. $$
All coefficients below are the Christoffel symbols of the original metric. Both affine rows obey Codazzi by linearity. Subtraction gives
$$
\begin{aligned}
 N_x&=M_q+(\Gamma^x_{xq}-\Gamma^q_{qq})M+\Gamma^q_{xq}N-\Gamma^x_{qq}H,\\
 M_x&=H_q+(\Gamma^x_{xx}-\Gamma^q_{xq})M+\Gamma^q_{xx}N-\Gamma^x_{xq}H .
\end{aligned}
$$
The true moving waist supplies $N=M=0$ at $x=0$ for every phase. Zero increments solve the complete system at both endpoints. In the interior this Cauchy problem determines a direction able to correct the nonzero affine waist defect of R1992. It does not prescribe the affine conjugate directions after launch.

The present existence argument controls neither the first zero-curvature latitude nor the cap match or global reach. Those require further physical development and estimates. A sampled loss of strict hyperbolicity in an outward march would limit this Cauchy formulation; by itself it would not exclude a smooth mixed-type isometric extension.
