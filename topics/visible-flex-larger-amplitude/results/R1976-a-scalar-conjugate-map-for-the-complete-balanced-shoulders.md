# R1976. A scalar conjugate map on the actual balanced shoulders

**Status.** Proved on the full R1972 chart, up to the explicitly stated sign condition for new data.

R1972 gives $n=\mathrm{II}_{qq}<0$ everywhere on both analytic R1808 endpoint shoulders. Fix their one metric $g$ and write $h,m,n$ for the coordinate second form, $\Delta=K\det g=hn-m^2$. Put $A=\Gamma^x_{xq}-\Gamma^q_{qq}$, $B=\Gamma^q_{xq}$ and $C=\Gamma^x_{qq}$. For *each exact endpoint*, $\mu=m/n$ has a smooth complete flow $Q_x=-\mu(x,Q)$ on the finite cylinder with $Q(0,\theta)=\theta$. Each $Q(x,\cdot)$ is a degree-one circle diffeomorphism, since $Q_\theta=\exp(-\int\mu_q\,dx)>0$. It fixes the physical waist labels and has $Q_x(0)=0$ since the incoming vertical vector is constant there.

### One integral, one remaining compatibility equation

For general smooth $Q$ with the same initial data and $Q_\theta>0$, evaluate all metric coefficients at $(x,Q)$. Prescribe the actual waist coefficient $n_w<0$, set $I(x)=\int_0^x (B-AQ_x-CQ_x^2)\,dx$, and set
$$
 Z=e^{2I}\left(n_w^2-\int_0^x2 e^{-2I} C\Delta Q_\theta^2\,dx\right).
$$
Where $Z>0$, put $n=-\sqrt Z/Q_\theta$, $m=-Q_x n$, and $h=(\Delta+m^2)/n$. These are coordinate tensor values composed with the material map $Q$. They satisfy Gauss and one complete Codazzi equation on the original fixed metric. Conversely every compatible tensor with $n<0$ is represented. Indeed,
$$
 n_x-m_q=A m+B n-C h
$$
in the original coordinates. Substituting $m=\mu n$ yields $(n^2)_x-\mu(n^2)_q=2(\mu_q+A\mu+B-C\mu^2)n^2-2C\Delta$. Along the material conjugate curve, $\partial_xQ_\theta=-\mu_q Q_\theta$. Multiplication by $Q_\theta^2$ gives precisely the linear equation integrated above. The one remaining Codazzi equation is
$$
m_x-h_q=(\Gamma^x_{xx}-\Gamma^q_{xq})m+\Gamma^q_{xx}n-\Gamma^x_{xq}h.
$$

Both true endpoint maps meet the strict $Z$ condition globally. By compactness it persists for all sufficiently small smooth perturbations of either map and waist, with $Q,Q_x,Q_\theta,n_w$ uniformly close. For the complete R1820 waist motion there is also an all-phase sector statement. At each launch angle choose the endpoint with smaller $n_w^2$. Its *entire* ray supports positive $Z$ for any intermediate phase using that endpoint's $Q$, because the R1820 $n_w$ interpolates the two negative values linearly. Relative to the endpoint solution, $Z$ increases by $e^{2I}$ times the increase in the squared initial coefficient. The prescriptions on different sectors still need a common smooth $Q$.

### Physical development and metric check

Use $v=\sqrt{g_{qq}}$, $a=g_{xq}/v$, $b=\sqrt{g_{xx}-a^2}$. The incoming frame uses $V=F_q/v$, $T=(F_x-aV)/b$, $N=V\times T$. Along the conjugate rays the entire development becomes
$$
 \dot F=bT+(a+vQ_x)V,\quad
 \dot T=\gamma V+\kappa N,\quad
 \dot V=-\gamma T,\quad \dot N=-\kappa T,
$$
where $\gamma=-b(\Gamma^x_{xq}+Q_x\Gamma^x_{qq})/v$, $\kappa=\Delta/(bn)$ and dots hold the launch angle fixed. These formulas follow from the Gauss formula applied to $V$ and $T$. The normal derivative of $V$ vanishes because $m+Q_x n=0$. With the R1820 actual incoming frame, $F_\theta=vQ_\theta V$ throughout together with the displayed $\dot F$ gives the entire position differential and proves all three Grams directly. The inverse material coordinate gives $F_q=F_\theta/Q_\theta$ and $F_x|_q=\dot F-Q_x F_q$. A closed realization also requires the actual cap boundary pose and its conormal.

### Numerical record

The two-field evaluation of the same fixed metric is run 48839814945, `.github/workflows/larger-6b811939-osc-frozen-metric.yml` at `dbdd9fc0bd250eef2d5264b633ff6d0ddcb39dd0`. The 9/13-knot words completed 14/17 new iterations per interior phase. The determinant residual stayed below $6.7\,10^{-16}$ on independent 17/25-phase evaluations. The two Codazzi maxima were 10.017/1.578 and 8.493/2.600. The developed relative Gram operator reached 1.336 and 1.189. The two out-of-tree ZIP SHA256 values are 6c3701c47c26c98480aa5466da73ff9addccd97151594c9902d8dc0ca8aadd12 and 30c834bf9ffa954d130074818fac2b5b3e9c47de4ef0b8b2bdc79733f6139e1d.

In the first conjugate solver, run 48840676461 at `85683fde60b60a67196160d1d68ec614ca0fcf3a`, the measured positive endpoint angular derivatives .00286644/.00286634 fell below a program guard of .003. Both words ended before any optimization step. The coarse Fourier angular derivative differed from the ray variation by .256/.136 on the other endpoint. The corrected calculation uses actual neighboring launch rays and relative positivity scales.
