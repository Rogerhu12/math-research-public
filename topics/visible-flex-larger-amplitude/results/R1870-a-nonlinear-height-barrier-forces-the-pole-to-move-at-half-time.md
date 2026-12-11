# R1870. A forced polar displacement from the half-time height of the moving latitude

**Proved for the actual R1808 metric and R1836 half-time trace.** In the aligned upper frame set $s=\sqrt{1+.004^2}$ and let $z_\infty$ be the unboosted pole height. On the closed disk $x\ge16/5$ any $C^2$ isometric immersion with just the prescribed R1836 vertical boundary coordinate at $t=1/2$ must satisfy
$$
 F_z(\text{pole})<s z_\infty-.0007209 .
$$
It cannot retain the R1836 pole. The inverted statement applies to the southern disk. There is no hypothesis on the interior normals of the unknown immersion, the two horizontal coordinates on the boundary, or its time derivatives. This is an obstruction to exact completion of those fixed data. A moved pole, a different trace or a finite error in the metric requires separate analysis.

## A comparison using two actual isometries

Write $P,M$ for the aligned R1820 endpoints at the true balanced root $d_*$. Use the common metric $g$ and Gaussian curvature $K$. Set $u=(P_z+M_z)/2$, $w=(P_z-M_z)/2$. For a scalar $y$ put
$$
 \mathcal D(y)=\det_g\nabla^2 y-K(1-|dy|_g^2).
$$
Every height of a $C^2$ isometric immersion has $\mathcal D(y)=0$. Indeed its covariant Hessian is the second form times the normal's vertical coordinate, whose square is $1-|dy|_g^2$. The common curvature here is valid even at this regularity. In local coordinates the antisymmetric derivative of the Christoffel symbols plus their quadratic terms gives the curvature tensor in distributions. Substituting the tangential and normal decomposition of the second derivatives gives the Gauss products, which are continuous. Equivalently mollify an immersion in a chart in $C^2$, use smooth Gauss and pass to the distributional limit, since the metrics converge in $C^1$. This identifies the continuous Gauss products of both isometries and any competitor everywhere.

By the quadratic identity applied to $u+w,u-w$,
$$
 \mathcal D(u)=-\det_g\nabla^2 w-K|dw|_g^2 .
$$
This quantity is negative near the rim and positive near the tip in the preliminary station survey. We use a nonlinear height change. Put $U=s z(16)$, $D=U-u$, $a=.0155$, $c=.0545$ and
$$
 \zeta=f(u)=u+D(a-cD/2),\qquad \lambda=f'(u)=1-a+cD .
$$
In any material basis let $J=\det g$, $A=\nabla^2u$, $C=-\operatorname{cof}(A)[du,du]$, where the cofactor acts on the column of ordinary first derivatives in this basis. Then
$$
 \nabla^2\zeta=\lambda A-c\,du\otimes du,\qquad
 J\mathcal D(\zeta)=\lambda^2 J\mathcal D(u)+(\lambda-1)(\lambda+1)KJ+c\lambda C . \tag{1}
$$
The determinant update is exact because the added term has rank at most one.

The directed bounds below show $K>0$, $A<0$, $\lambda>0$ and $\mathcal D(\zeta)>0$ on the entire disk. Thus $\nabla^2\zeta$ is negative definite. At an interior maximum of $F_z-\zeta$, the first derivatives agree and $\nabla^2 F_z\le\nabla^2\zeta<0$. Its determinant would be at least that of the comparison function. This contradicts $\mathcal D(F_z)=0$. A maximum must occur on the rim. The argument includes an interior maximum at the pole by a regular material chart.

## The actual boundary value

At $t=1/2$ let $H=(P_q+M_q)/(2v)$, $v=\sqrt{g_{qq}}$ and $n=|H+\beta e_y|$. The scalar $\beta$ and zero-mean primitive convention are those of [R1836](R1836-two-more-moving-metric-collars-on-the-clamped-meridians.md). For $E=\Gamma_z-u$ on the rim one has $\overline E=0$ and
$$
 E_q=\tfrac12(P_q+M_q)_z\frac{1-n^2}{n(1+n)},\qquad
 1-n^2=\frac{|P_q-M_q|^2}{4v^2}-2\beta H_y-\beta^2 .
$$
Using the entire $|\beta|\le.000259460$ interval gives $|E_q|<.000038054$. Averaging the shortest-circle Lipschitz estimate from a fixed point proves $|E|\le(\pi/2)\sup|E_q|<.000059774$. With $p(D)=D(a-cD/2)$, the same directed computation gives
$$
 \inf_{\rm rim}p(D)-(\pi/2)\sup|E_q|-|p(D_{\rm pole})|>.00072094 .          \tag{2}
$$
Here $D_{\rm pole}\le0$ and $|D_{\rm pole}|<3.79\cdot10^{-7}$. In the certificate the last term is added as the nonpositive interval $p(D_{\rm pole})$. Since $F_z-\zeta\le\max_{\rm rim}(E-p(D))$ and $u_{\rm pole}=s z_\infty$, (2) proves the assertion. In particular a uniform vertical perturbation of the rim by at most $\eta$ can relax the bound by at most $\eta$ if the metric stays exact.

## Directed verification including the polar limit

The script uses the R1736 word zero initial-value system, the full $d$ bracket $[.00000176,.00000668]$ and the R1836 alignment. With $G$ the inverse radius, $\rho=1/G$ and $k=hG^2$, use the basis $\partial_\rho,\rho^{-1}\partial_q$ and moving orthonormal ambient frame $(e_\rho,e_q,e_z)$. The two actual endpoint jets are the opposite R1600 polar perturbations followed by the linear alignment, applied to every derivative. On the horizontal base coordinate $p_x$ of the plus input and $m_x$ of the minus input set $B_1=\sqrt{1+b^2+d^2}\,p_x+d m_x$, $b=.004$. The aligned vertical components are $(bB_1+b^2m_z+p_z)/s$ and $bB_1/s+s m_z$. Consequently
$$
 D=s(z(16)-z)+(b^2Y_z-bB_1)/s,\qquad Y_z=(p_z-m_z)/2 .
$$
This retains the tilt and the quadratic correction.

For the two endpoint tangents $U_i,V_i$ let $N_i=U_i\times V_i$. Then $J=|N_i|^2$ and $A_i=(N_i)_z(N_i\cdot F_{i,jk})/J$ gives the corresponding height Hessian. Subtracting any polar tangent connection terms from second derivatives leaves these contractions unchanged. The arrays in (1) use $A=(A_0+A_1)/2$, $\nabla^2 w=(A_0-A_1)/2$ and the true inverse first form for $|dw|^2$. Reflection in the $xz$ plane covers the other half of the angular domain. These polar estimates have uniform margins in rotating Cartesian unit directions, so the inequalities persist in a Cartesian pole chart by continuity.

The directed initial-value step is $1/640$ with the R1600 Taylor remainders, using 128-bit Arb balls. On a step abbreviate $v_0=G'/G$ as $v_0(x)$ and the profile by $P_0=B\phi(\tanh x)$, $B=.5704$. Enclose $v_0$ first by the step enclosure for $G'/G$ and then by integration of $v_0'=V-v_0^2$, $V=P_0^2-P_0'/2$. Positivity gives monotone radius bounds. Integrate $(\log k)'=2(v_0-P_0)$ on that step. Both the radial and angular boxes may subdivide.

For $x\ge16$ the end value and polynomial $V$ at all $T=\tanh x\in[\tanh16,1]$ put $v_0$ between $l=.5703$ and $.5705$ by the Riccati inward signs. Let $m_P,m_V$ be upper bounds on the absolute polynomial derivatives of $P_0,V$ with respect to $T$ there. Since $P_0(1)=B$, $V(1)=B^2$ in the polynomial variable and $\int_{16}^\infty(1-\tanh x)\,dx\le e^{-32}$,
$$
 \left|\log\frac{k(x)}{k(16)}\right|
 \le 2\left(\frac{|v_0(16)-B|+m_V e^{-32}}{l+B}+m_P e^{-32}\right).
$$
Indeed $(v_0-B)'=-(v_0+B)(v_0-B)+V-B^2$ and the absolute variation-of-constants kernel has integral at most $1/(l+B)$. Also $0\le z(x)-z(16)\le L/(2lG(16)^2)$. These bounds include the infinite end in one polar interval, with angular subdivision.

| Meridian indices in units of $1/640$ | Successful angular checks including subdivisions | $K$ lower bound | $-A_{11}$ lower bound | $\det A$ lower bound | $\mathcal D(\zeta)/K$ lower bound |
|---|---:|---:|---:|---:|---:|
| 2048 to 2272 | 14848 | .926 | 2.25 | .89 | $1.32\cdot10^{-7}$ |
| 2272 to 2592 | 9184 | .555 | 1.20 | .557 | $6.14\cdot10^{-6}$ |
| 2592 to 3456 | 24336 | .242 | .55 | .25 | $1.62\cdot10^{-6}$ |
| 3456 to 10240 and infinity | 531108 | .183 | .436 | .190 | $2.65\cdot10^{-9}$ |

The verified $\lambda$ is everywhere above $.98449$. Every interval was covered, with no unresolved leaf. The rim used 4096 boxes in $[0,\pi]$. The counts include successful partial checks before a radial subdivision. The survey in run 48750088618 is separate from the continuum proof in run 48750554976.

[Both native receipts](../notes/r1870-polar-verification.json) give the original source, workflow identities, jobs, governing reads and artifact digests. The [proof code](../scripts/r1870/polar_barrier.py) runs in the same directory as directed_geometry.py from R1600 and the two Python members actual_endpoints.py and directed_interior_ring.py from the R1736 and R1836 JSON sources. The immutable workflow at 98ea9e6854ba797756a4dff71410e2064a56b776 specifies all three exact extractions and versions. Use WORD=0, PART=waist and SECTION from 0 to 4 in the public native runner. The [survey source](../scripts/r1870/survey.json) is retained for its separate original station budget.
