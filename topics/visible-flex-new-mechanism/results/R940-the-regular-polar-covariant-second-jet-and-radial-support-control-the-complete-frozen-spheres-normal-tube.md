# Principal-curvature and normal-tube test for the literal finite cap

Use the single position, cap reflection, straight waist and frozen material from [the three-Gram certificate](R940-a-literal-closed-finite-Fourier-and-Hermite-polar-sphere-admits-a-whole-domain-three-Gram-certificate-at-the-original-frozen-material.md). The following test applies to that same sphere. Write $s=1-y^4$, $r=\sqrt s$, $d=y^6+m^2s$, $A=e_\theta+H$ with $e_\theta=(\cos\theta,\sin\theta)$, $L=-y^3A+s A_y/2$, $w=m+y^6(7Z+yZ_y)/2$, and $Z=Z_0+sB$. The two physical derivatives in the prescribed orthonormal frame are
$$P=(L,rw)/\sqrt d,\qquad Q=(A_\theta,r y^7B_\theta).$$
Here $A_\theta$ denotes differentiation. Define $a=(w A_\theta-y^7 B_\theta L)^\perp$, where perpendicular rotates a plane vector clockwise, and $b=\det(A_\theta,L)$. Then $\sqrt d\,(Q\times P)=(r a,b)$.

Let $W_{ij}$ be the Euclidean second derivatives with the reference connection subtracted and $T_{ij}=(Q\times P)\cdot W_{ij}$. Changing this connection affects tangent vectors alone. Direct differentiation gives the following polynomial numerators, valid at every open radial point.
$$
\begin{aligned}
4d^2\sqrt d\,T_{11}&=s\,a\cdot(2dL_y-d_yL)+b\{2d(-2y^3w+s w_y)-sw d_y\},\\
2d\,T_{12}&=s\,a\cdot A_{\theta y}+b\{-2y^{10}B_\theta+s(y^7 B_\theta)_y\},\\
d\sqrt d\,T_{22}&=a\cdot\{d(H_{\theta\theta}+H)-s(m^2A+y^3 A_y/2)\}
+b(d y^7 B_{\theta\theta}-y^3 w).
\end{aligned}
$$
There is no division by $s$ at the pole. For example, the angular-angular horizontal derivative before contraction contains $(H_{\theta\theta}+H)/s$. Contracting with the horizontal component of the true area normal removes this division before any enclosure. The bounds pass to the regular pole by continuity. At the waist the actual cap and its extruded cylinder have identical two-jets. The cylinder's principal curvatures equal those of that rim, independent of height.

The checked approximation on each cell is a polynomial $p$ of degree $D=40$ with $|m-p|\le\varepsilon_m$. At its midpoint the true analytic mass is bounded by $M=10^{15}$ on the complex disk of radius $R=1/160$. Write $\delta=1/1024$ and $q=\delta/R$. For the Taylor polynomial $T_D$ the uniform Taylor and derivative remainders are bounded by
$$
T=M q^{D+1}/(1-q),\qquad T'=M q^D[(D+1)-Dq]/[R(1-q)^2].
$$
Markov applied to $T_D-p$ gives $|m'-p'|\le T'+D^2(T+\varepsilon_m)/\delta$. The exact Chebyshev recurrence differentiates $p$. Replace $m,m'$ by $p+u,p'+v$ for arbitrary **constant** errors in their respective intervals. For every such pair each numerator has degree at most 160 in $y$ and 210 in $\theta$. The enclosed constant-error polynomials bound the true varying errors pointwise, since the inequalities hold for every pair. This argument does not differentiate an interval remainder.

Sample each material cell on 385 Chebyshev extrema and 1024 angular points using the same directed arithmetic as in the three-Gram test. For each numerator subtract a constant chosen from that cell's sampled interval centers. Apply the two Bernstein second-derivative sampling bounds to the difference and restore the constant exactly. Divide by the directed lower bounds on the respective positive denominators. If the independent all-material three-Gram enclosure proves $G\succeq(1-\varepsilon)I$, then $|Q\times P|\ge 1-\varepsilon$. Thus either principal curvature has absolute value at most
$$\kappa_*=\frac{\max(\|T_{11}\|_\infty,\|T_{22}\|_\infty)+\|T_{12}\|_\infty}{(1-\varepsilon)^2}.$$
The program uses $\varepsilon=10^{-6}$ conditionally and reports the largest cell bound. Its curvature result must be paired with the complete three-Gram result from the identical coefficient file.

For any compact immersed $C^2$ sphere with outward unit normal $N$, suppose $X\cdot N\ge b_*>0$ and all principal curvatures have absolute value at most $\kappa_*$. For $|t|<\min(b_*,1/\kappa_*)$ the parallel surface $X+tN$ is regular, has the same unit normal and satisfies $(X+tN)\cdot N>0$. Its radial projection is a proper local diffeomorphism from the sphere to the simply connected sphere, hence a diffeomorphism. Write its radial graph as $R(t,u)u$. At fixed direction $u$, normal projection gives $\partial_t R=1/(u\cdot N)>0$, so the graphs at distinct offsets are disjoint. Every spatial point with distance less than this radius has a nearest foot. The segment to that foot is normal, and the one-to-one normal-offset representation makes that foot unique. Therefore the reach is at least $\min(b_*,1/\kappa_*)$. The same test can compare that radius directly with one tenth of the independently verified diameter upper bound.

## Verified bound for the recorded sphere

Using the identical material and coefficients as run 48423446155, run 48423446829 covered 512 of 512 complete spatial cells. The directed mass derivative error was at most $6.761359\times10^{-7}$. The maximum absolute principal curvature over the cap, its reflected copy and the common waist cylinder is at most **4.321849**. The outward unit support exceeds $0.74324693$. Since $4.321849\cdot0.2313824<1$, the complete two-sided reach is at least **0.2313824**. The same object's diameter upper bound $2.16064179$ gives $D/10<0.21606418$. The lower reach margin is therefore above $0.0153182$. Both local focal points and global double feet are covered by this single radial graph argument. The material, arrays, and all-material three-Gram result are pinned in the companion record. [Material definition and three-Gram result](R940-a-literal-closed-finite-Fourier-and-Hermite-polar-sphere-admits-a-whole-domain-three-Gram-certificate-at-the-original-frozen-material.md)

| Material cells (upper end excluded) | Job | Absolute principal curvature upper bound | Artifact | ZIP SHA-256 |
|---|---:|---:|---:|---|
| 0–64 | 148730616930 | 1.0232759104579345 | 16343129550 | 43a987fefe1d46dc0429ec21cf7ecb7b1ad2a300e990ad885ecba53b9351779e |
| 64–128 | 148730617368 | 1.0268445389864125 | 16342922928 | 91ff61a2b1b99c33bde32c861cf90ec3c2a72cfe3d118a30abbad84ab46a84b0 |
| 128–192 | 148730617434 | 2.0651917725975126 | 16344002666 | c31abfaca56730783b852b64cef01fbfa0efcd18ccb1bde3140842bdcbea1a17 |
| 192–256 | 148730617426 | 2.7204529420231176 | 16342783251 | ddab40ae027a3d268baaea6dad64acce7dcd4127868d803d39ce2c5e1ebf3444 |
| 256–320 | 148730617398 | 2.721688870784923 | 16343718670 | 20df90183b2f344c0cfeb80711ed7f62f1496856f52ed804b186197172dd7c95 |
| 320–384 | 148730617474 | 2.4352733625106935 | 16344251178 | 523a17e26172506387cc2a7ee92e185a316af3c38d8762c2a83c2d67b3b466ee |
| 384–448 | 148730617379 | 3.1293436778242927 | 16344141232 | 282ad4ed247b9a3eb0032a11b6a700f0400ee34c59c7b31bce30c2a4fe777519 |
| 448–512 | 148730617562 | 4.321848637841703 | 16341769321 | 51fe55c2cde5a80a692d887e0672707ccc7d5e7cdd6a6f2e1d457ce3122498d3 |
