# R2599. Three true curvature zeros force a positive full-time scalar correction price

Fix the original R2151 material label $x=.25,\ q=1.3435397086813399$ and the coordinate direction proportional to $(.999997019346734,.0024415768772943483)$. The decimals specify the exact binary64 inputs as in R2511. Put $k=B_t(v,v)/g_t(v,v)$ and $f=10^9(g_t-g_0)(v,v)/g_0(v,v)$. All three R2511 roots of $k$ have distinct true signed values of $f$. At the first, second and third the values respectively belong to $[.0262494552153138,.0262494552153140]$, $[-.0173474046326132,-.0173474046326130]$, and $[-.0677316451182024,-.0677316451182022]$, in ppb. The counts by native clock slab are $1,0,2$.

For any bounded physical normal coefficient $w(t)$ and any time-independent choice $h$, the time supremum of $|f(t)+h-k(t)w(t)|$ is at least half the range of $f$ on these zeros. At the zeros the product vanishes. The same lower bound holds for essential supremum by continuity of $f,k$ and boundedness of $w$. This calculation applies to the frozen normal multiplier. Spatial tangential derivatives, changes to the actual moving surface, and the full nonlinear physical equations have additional degrees of freedom. R2603 constructs such spatial Cauchy data at this same latitude.

The bounds continue to hold with the following strict lower prices when the actual moving sphere is first changed by any continuous special conformal parameter vanishing at the initial clock and obeying $|b(t)|\le 2\sqrt3\,\delta$. Define $f,k$ on that actual changed sphere. The initial reference remains fixed. Both R2591 and R2595 at these amplitudes are covered.

| $\delta$ | Entire time, ppb | Last native slab alone, ppb |
|---|---:|---:|
|0|.04699055016|.02519212024|
|$2^{-44}$|.04557898111|.02378055047|
|$2^{-48}$|.04690232710|.02510389713|
|$2^{-52}$|.04698503622|.02518660629|
|$2^{-56}$|.04699020554|.02519177562|
|$2^{-60}$|.04699052862|.02519209870|

The input $P_t$ has a positive common temporal denominator $D$. For this ray form the true polynomial $A=(DP_x\times DP_q)\cdot DP_{vv}$, use Bernstein sign variations on each slab and then bisect each sign-changing interval to width $2^{-62}$. For $B=2\sqrt3\delta,\ R=1.792134,\ r=BR$, increase a dyadic window around each root until its two original endpoint curvatures have opposite signs and both satisfy $|k|(1-2r-r^2)>2B(1+r)$. The exact R2591 identity $k'=d_bk-2(b-|b|^2P)\cdot n$ preserves both signs. A zero of the new physical curvature lies between them. On the entire window restrict the signed numerator of $f$ in Bernstein form before dividing by $D^2g_0(v,v)$. Enlarge the resulting interval by $10^9(1+7.400849\,10^{-9})[(1-r)^{-4}-1]$ on each side. The table takes half the largest certified separation using the two most widely separated intervals, with downward rounding.

Public [run 48957392975](https://github.com/Rogerhu12/math-research-public/actions/runs/48957392975), jobs 150578472175, 150578472078, 150578472139 in slab order. [Immutable workflow](https://github.com/Rogerhu12/math-research-public/tree/f0e9dab79b03ab2130d432d2b5f9b810ab222f61/.github/workflows) restores the native six-jet code, calls 1800-bit Arb, and records the rational root windows and outward signed values. SHA-256 of the three uncompressed JSON files in the same order:

```
8e1103819dbadf2d89788b72fc2ec8a321dd58e1c5770f7c01b50a128b9bd404
e6b23a04c7d769e066bdd96dc438e81e884d69da27b17081f2856f6742339101
3d9bd5d5aaa197c43c9fd47c2941de29dfcad85493d42349a67e3b87786b4b78
```
