# Common material area on the complete bending capsule and an independently checked physical fit

The [complete bending capsule](R940-a-smooth-closed-bending-capsule-preserves-area-and-its-complete-intrinsic-pole-distance-and-exceeds-both-visible-motion-thresholds-with-global-reach.md) gives a closed spatial starting family with a verified tube, diameter and motion. The following material registration and physical fit use that family independently.

## A common area form including both poles

Write $u$ for the circumferential angle and $s$ for signed axial arclength continued as meridian arclength on the caps. Let $a$ be the tube radius, $L$ the centerline length, $\alpha$ the signed centerline angle from its midpoint and $K$ the total turn. The closed surface area is $2\pi A$ at every phase. The accumulated physical area density from the first pole at fixed $u$ has the following form on the tube.

$$ W=H(s)+J(s)\cos u,\qquad H=A/2+as,\qquad J=-a^2(\alpha(s)+K/2). $$

The caps extend $H$ by integrating their actual radius against meridian length, and extend $J$ constantly. At the second pole $W=A+c\cos u$, where $c=-a^2K$. Introduce material coordinates $(v,\theta)$ by

$$ W=Av+c\chi(v)\cos u,\qquad \theta=u+(c/A)\chi'(v)\sin u. $$

The function $\chi$ has plateaus 0 and 1 near the poles. The selected smooth ramp of its derivative uses margin .015 and width .08. The native density $W_s$ is positive on the open cylinder. At fixed $v$, the angle map has derivative $1+(c/A)\chi'(v)\cos u>0$. Indeed $a^2K=A-da+(c_d-c_A)a^2$ decreases with $a$ on $[1,1.53]$. At $a=1$, where $a^2K$ is largest, the lower derivative bound exceeds .652. These facts give a unique material inverse on the whole cylinder. The area forms satisfy

$$ \mathrm dW\wedge\mathrm du=A\,\mathrm dv\wedge\mathrm d\theta. $$

Near each pole use plane coordinates $z=\sqrt{2A\min(v,1-v)}(\cos\theta,\sin\theta)$. The spherical patch of physical radius $R_s=a/R_0$ has position

$$ X=X_{\rm pole}+\sqrt{1-|z|^2/(4R_s^2)}(z_1 n+z_2 b)-\sigma |z|^2T/(2R_s). $$

Here $\sigma$ is the sign of the pole and $T,n,b$ is its orthonormal frame. The two plane charts have unit area density including at their origins.

The source at fc2b980bf771063981a8af41a02410735d66d673 uses implicit differentiation in both material variables to second order. Run 47845670245, job 146720664832, retained world six traces at nine phases, 110 by 96 interior sites and both pole charts. The measured area density differed from $A$ by at most $2.14\times10^{-14}$. At the final phase the relative Gram eigenvalues ranged from .2386075865 to 4.190981581. Coordinate differences reduced the worst relative second-trace discrepancy from $6.82\times10^{-6}$ to $1.54\times10^{-7}$ as the check spacing decreased from .0001 to .000015. The geometric tube and motion bounds of the original image survive this registration, which fixes both pole labels. Artifact 16071626364 has 12551818 bytes, SHA256 5985848e11af8d88850960cfeccf30b9b045c056757eae0183ff6137de18d71b.

## Physical coefficients free throughout time

An independent run used smooth three-component displacement fields in world coordinates. Five natural cubic time coefficient vectors include an independent coefficient field at time zero. Initial and later Gram matrices enter the matrix log objective with both derivatives. Active inequalities include focal radii, both ordinary balls, opposite normal balls, the initial image and interior-ball diameters, and the initial-to-final change of the marked pole chord. The poles use regular Cartesian charts. The diameter constraint applies to the initial phase. Both caps and the bridge can move.

Source 2e2f9ae8b93325ce45f515a341a3748045a5c1c6, run 47844441478, job 146716358733. Twenty-four directions decreased the working objective, moving initial positions by up to .66524663. The measured half pole-chord change was 3.35725618. On the independent 33 by 52 material layout the log Gram RMS was .30257286 and the maximum relative Gram error was 3.39628008. The training peak was 3.54893415. The metric derivative had relative finite-difference error $5.25\times10^{-9}$ and transpose discrepancy below $7\times10^{-18}$.

At 25 working phases the normalized worst geometry violation reached $1.40\times10^{-6}$. At 49 held phases it reached $8.56\times10^{-4}$. This candidate fails the finite geometry check and the target metric. The measured initial and final sample diameter difference, halved, was 1.12123008. A bound on the whole terminal image diameter would be needed to deduce image motion from this statistic. The earlier continuous reach and diameter bounds apply to the original spatial seed and its material reparametrization. Artifact 16072010546 has 8417975 bytes, SHA256 c5f7bfaf982f96ea548f93a64a2993d53419aa0aafbc598b3b308e64d66ae697. It contains time coefficients, basis centers, held jets, chart normalizations and all trial summaries.
