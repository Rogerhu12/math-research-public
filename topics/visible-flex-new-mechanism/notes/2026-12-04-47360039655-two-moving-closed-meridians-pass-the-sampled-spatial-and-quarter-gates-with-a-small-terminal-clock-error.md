# Nine joint updates give a pair of closed meridians and a curvature-bounded clock with a small outer mismatch

[Run 47360039655](https://github.com/Rogerhu12/math-research-public/actions/runs/47360039655) recovered the physical-arclength inverse by locating its individual spline span. The incoming checkpoint had zero recorded physical iterations. The first physical parent produced a new recoverable pair of meridians and a common clock. The second parent's trial triggered the exact-length guard and did not produce a second selected world.

## First parent

Let $\Lambda=R/r$, $x=s/R$, $a_i=rn_i$ on the actual meridians, and $t=.015[4x(1-x)]^2$. The continuous common rate is

$$
 c=\frac{2a_0a_1}{a_0+a_1+\sqrt{(a_0-a_1)^2+(t a_0 a_1)^2}},\qquad
 k=w c,\qquad (P/r)'=\Lambda v,\quad v'=-\Lambda k(P/r).
$$

Here the prime is with respect to $x$, $v=P_s$, and $0\le w\le1$ is a cubic B-spline. The continuous rate satisfies $0\le k\le\min(a_0,a_1)$, so $\lvert K/n_i\rvert\le1/r$ throughout the positive-radius meridian, with $K=k/r^2$. The prescribed multiplier limits give the pole product and the two transverse limits on arrival. The variables include the spline densities of both physical curves. Every finite accepted update retains their affine endpoint and common-length equations. The independent clock readings use piecewise constant midpoint transfer of the continuous rate.

The first 11 directions had accepted fractions $1,1,1,.67,.67,1,1,1,1,0,0$. The last two had different trust widths. The initial dimensionless displacement and slope residuals were $(2.351264,.946854)$. The final two readings gave a physical radius error of $-1.7964\,10^{-5}$ and $-1.7990\,10^{-5}$, and a slope error of $-1.8236\,10^{-5}$ and $-1.8164\,10^{-5}$. These discrepancies remain in the saved metric.

| Measured on the first complete new pair | Coarser layout | Finer layout |
|---|---:|---:|
| $H,R,r$ | $1.417012535,1.753518467,.2929509535$ | Same |
| Maximum endpoint coordinate residual | $8.89\,10^{-16}$ | $4.45\,10^{-16}$ |
| Difference in physical lengths | 0 | 0 |
| Twice largest sampled norm | 2.927295924 | 2.927318341 |
| Largest meridional curvature | 3.410131 | 3.410131 |
| Largest transverse curvature | 3.409388 | 3.409388 |
| $1/r$ | 3.413541 | 3.413541 |
| Two signed normal-ball maxima | $-3.18\,10^{-6},-4.19\,10^{-6}$ | $-2.68\,10^{-8},-7.38\,10^{-7}$ |
| Maximum radial chord deficit with one-ppm allowance | $-1.74\,10^{-7}$ | $-9.64\,10^{-8}$ |
| Four quarter-transport maxima | $-.08163,-.05417,-.00001993,-.04734$ | $-.08163,-.01718,-.00001993,-.00856$ |
| Clock transfer subintervals | 2211 | 3979 |

The measured quarter inequalities and the sampled two-meridian spatial bounds are satisfied on the two independent layouts. The angle-dependent interior of the disk has yet to be constructed. At this scale, the registered shoulder also needs a wider tube than the previously proved .25. The four traditional equatorial marks give a physical displacement lower bound of .7518, while a diameter of 2.92732 requires a displacement of about .87820 to reach the requested fraction. The existing mark bound alone does not decide that inequality.

## Second parent and provenance

A finite trial on the second parent left the affine normalized-length equation by approximately $1.29\,10^{-8}$. The monotone inverse detected a requested material coordinate outside that trial's physical interval. The trial supplied no independent final pair. The first parent's complete fields and definition were already archived.

- Job 145134799853, attempt 1. Recovery source 5bb483961dbca3c91258d8d960b2a7c87e5b5358, underlying model 61b1f81be18b8668310bdb54789680eeb9faf7e9, configuration d25a8fdceb6109871b36d536bae5f618f65e7124, workflow 6c708304b880be9ac6e165b22a617c1c63a719bd, trigger 33772d909fd1eb69637de73de3e782548c383eb5.
- Artifact 15854450761, 93732 bytes, SHA-256 1023703034188234b6e0c762b7f0a07b39b7af0469be0f2b79fa0df6b342169c. Summary 20132 bytes, SHA-256 6a4ea6ee4007d3421f21579e6b1b701b001db1dd5fccc32475674744d4b3012f.
- Scientific time 18411881065 ns. Wall clock including import 19133873827 ns.

- one-joint-density-and-structural-common-polar-clock-0.npz, 4098 bytes, SHA-256 9935b9f3536cfc46af9d75146fbf1c3bcfe83ef4281cf9cefd4035a2ad9b533a.
- curvature-overlap-and-the-true-clock-0-held-0.npz, 31305 bytes, SHA-256 835140f232cbbefe78d2434b13f59c9c16614f6e61d32be950575fe4facdb905.
- curvature-overlap-and-the-true-clock-0-held-1.npz, 55081 bytes, SHA-256 43ce7b6522ce55a3860ebae60990fbea1cea770e33e266485d7e1c7903dd75a3.
