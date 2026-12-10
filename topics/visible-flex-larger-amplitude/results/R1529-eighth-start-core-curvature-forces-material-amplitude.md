# R1529 — Curvature of the actual eighth-start core forces sufficient material amplitude

**已证明，限于这一实际核心及其真实闭补全。** Restrict the R1524 quarter-screw family to $1/8\le h\le1$ and retain the original oblique material domain
$$
\ell(q)-.08\le s\le\ell(q)+.08.
$$
The curve, frame, root $c(h)$ and cut $\ell$ are the exact functions of R1524 and R1527. The new time origin has its own diameter and material certificate. This result does not assert that a closed cap or a whole normal tube has been constructed.

The same core has:
$$
\delta_{\rm four\ marks}>.46,\qquad
D_{\rm core,initial}<1.620502,\qquad
\sup_{h,s,q}\|S\|<4.562879.
$$
Any actual $C^2$ embedded closed completion with reach at every time at least $D_0/10$ necessarily has
$$
D_0<2.206493,\qquad
\frac{\delta_{\rm mat}}{D_0}>.20847565>.2.
$$
Here $D_0$ is always that completion's own initial whole diameter. The latter statement uses an actual curvature **lower** witness on the retained initial core, not its curvature upper bound.

## 1. The unchanged exact metric and the new initial geometry

On the ruling and orthonormal $q$ directions put
$$
f=(1+s^2\tau^2)^{1/2},\qquad
m=-\tau/f^2,\qquad n=\kappa/f-s\tau'/f^3.
$$
Direct differentiation of the true immersion
$F_h=\Gamma_h-O_h+sB_h$ gives the shape matrix
$$
S=\begin{pmatrix}0&m\\m&n\end{pmatrix},
\qquad
\|S\|=\frac{|n|}{2}+\sqrt{\frac{n^2}{4}+m^2}.
$$
The material metric remains exactly
$ds^2+(1+s^2\tau^2)dq^2$ on the whole oblique domain, for every new time. The improper quarter motion sends $s$ to $-s$ and preserves this norm. One quarter therefore suffices for the complete curvature enclosure.

At the four labels $(s,q)=(0,q_*+j\pi/2)$, $q_*=39\pi/128$, the cut vanishes. In an orthonormal eigenframe of the improper quarter motion, this orbit has the form
$$
(r,0,z),\ (0,r,-z),\ (-r,0,z),\ (0,-r,-z).
$$
Its centered cross-covariance with another such orbit has singular values
$r_0r_1/2,r_0r_1/2,|z_0z_1|$. Orthogonal Procrustes, including improper motions, bounds the largest marked error below by
$$
\sqrt{(r_0-r_1)^2+(|z_0|-|z_1|)^2}.
$$
Aligning the two orthonormal orbit frames attains this value at all four labels, so it is their exact full-$E(3)$ minimax value. The original directed eighth-start calculation evaluates the actual $h=1/8$ and $h=1$ orbits and proves that this value is greater than $.46$.

Its independent initial rectangle calculation uses $16384$ midpoint substeps per quarter, $128$ angular nodes per quarter, both ruling edges, exact integer point-pair squares and the already proved R1524 flow/position error bounds. The continuous boundary cover adds the full angular speed margin. Straightness of each ruling reduces the rectangle diameter to those edge curves. It gives
$$
D_{\rm rectangle,initial}<1.530627.
$$
The same original calculation encloses the exact cut shift,
$$
\|\ell\|_\infty\le .04493746096747922.
$$
Every point of the oblique core is a translation along its own unit ruling of a rectangular-band point, by at most this amount. Thus its actual initial diameter is less than $1.620502$. This bound still omits both collars and caps.

## 2. A lower witness and an independent upper enclosure

Take the true initial seam point
$$
h=\tfrac18,\qquad q=\frac{319\pi}{1024},\qquad s=\ell(q)+.08.
$$
Its material $s$ lies in the directed interval
$[.078957839384087236974216926101732\pm4.20\cdot10^{-34}]$.
The shape at that point is forced in every $C^2$ completion, also as the limit from the interior of the hard core.

R1524 proves that $c(h)$ is within $1/40$ of the time-linear interpolation of 65 prescribed dyadic guesses, and that the closure-residual derivative with respect to $c$ is greater than $1/25$ throughout this tube. At $h=1/8$, the new enclosed residual at the original dyadic guess bounds its root error by $25$ times the absolute residual, at most $3.793596527\cdot10^{-5}$. Evaluating the displayed shape matrix encloses a witness $C_w>4.5319$. Rather than relying on its coarsely printed interval midpoint, the original kernel outputs the directed quantities
$$
\frac{10}{C_w}
 <2.206492636353,\qquad
\frac{.46\,C_w}{10}
 >.2084756572509.
$$
These are respectively an upper bound on the reciprocal and a lower bound on the positive scaled witness.

Independently, the program covers the entire first quarter by 768 closed angular intervals and each moving ruling by eight closed intervals. At fixed $q$, $\kappa$ is affine in $h$ apart from $c(h)$. The extrema of the 57 affine endpoint expressions, enlarged by the same $1/40$ root tube, enclose $\kappa$ at every $h\in[1/8,1]$. Interval evaluation of $f,n,m$ and the exact eigenvalue formula gives
$$
\sup\|S\|
 \le4.562878566703794874054035204480734
 <4.562879,
\qquad
n>.12840713
$$
in this ruling frame. The statement about $n$ does not identify it with a differently tilted collar frame's normal-curvature component.

For a proposed closed diameter $D_0\le2.19159$, the upper bound pays the pointwise core focal condition
$\|S\|D_0<10$. This is only a sufficient **local core curvature** test. It proves neither global normal-ball separation nor any cap condition.

## 3. The actual closed-body implication

For any $C^2$ embedded closed surface with reach at least $D_0/10$, both principal curvatures everywhere have absolute value at most $10/D_0$. The true initial witness belongs to this same completed surface, so
$$
D_0\le10/C_w<2.206493.
$$
The whole material minimax displacement dominates that of its four retained labels. Using the directed scaled witness without mixing independently rounded endpoints,
$$
\frac{\delta_{\rm mat}}{D_0}
 >\frac{.46\,C_w}{10}>.20847565.
$$
No bound on the final diameter, and no diameter of an unrelated open band or receiver, enters this implication.

R1524's two isolated Gaussian-curvature minima remain inside this core throughout the restricted interval, because $|\ell|<.08$. Their strictly affine mean-curvature difference again gives R1453's consequence: for an actual continuous closed completion, at most countably many times can be congruent to its new initial image. The four-mark inequality has strict margin at $h=1$, so it persists at nearby times. One may therefore select a nearby time with both the required material inequality and genuine image change. This remains conditional on an actual embedded completion.

A changed cut may inherit a particular witness only after verifying that the same actual point remains in its material domain. For example the cuts shifted by $\delta\cos2(q-q_*)$, $\delta=.035$ or $.05$, retain the four labels because $\delta<.08$, and retain the displayed seam witness because at its $q$ the cosine is positive and $\delta\cos2(q-q_*)<.16$. This transfers those specific lower witnesses. It does not transfer the full-core upper curvature or diameter estimates to the enlarged or shifted domain.

## 4. Complete sources and original executions

The retained packages and administrative restorer are in
[the source directory](../scripts/r1529/README.md). The restorer assembles the literal two directed certificate entry points and their R1524 dependency; publication does not execute them.

| Original calculation | Source blob and bytes | Run / job |
|---|---|---|
| New initial orbit, rectangle and cut shift | 5540163c4bd3af79d42ad8c06460b4aba4cce0c0; 7614 bytes | 48424841727 / 148735544285 |
| Lower focal witness and uniform oblique-core curvature | a62250c952ebc4316b803f7e66b2f28aa8dd2022; 5078 bytes | 48429857798 / 148753228932 |
| Already proved whole root and flow error | 3cfc8486532e14e269a2ab4260d34d2a52c8ef6a; 9551 bytes | R1524 original execution |

The first original rule read was 2026-12-09T22:52:57.463265414Z at
a7fe52225eb6d0c116b947080abb626f7a9dc736; the second was
2026-12-09T23:22:47.361551054Z at
bb105c3172d8c2afb6776a19ab2c7456f2707ce3. All three README differences were empty at both reads.

The first scalar output is 597 bytes, SHA-256
e7f9dba37c71e89950789e27da6fe4cb6cefa94b19b75ba5f0864d270c4c07e6,
in artifact16342724183 (497-byte ZIP, SHA-256
654758c555d9af27565baad07e12d001ad747622cf53703266dc30344da4d03c).
The second output is retained in artifact16347277064 (561-byte ZIP,
SHA-256 105d9db2511a3568f717945560a02d9efa80461809c5f50c44e8f1f8a23f571b).
Full original parameters, failed cap budgets and other outputs stay in the third and fourth ledgers.

The remaining task is to construct the complete common-metric caps, their actual spatial joins and a full closed-surface normal tube, then refine that same physical movie. This proposition pays a useful implication on any such completion; it is not README completion.
