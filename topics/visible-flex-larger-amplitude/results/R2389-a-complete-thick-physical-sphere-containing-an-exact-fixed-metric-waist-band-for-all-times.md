# R2389. A complete thick physical sphere containing an exact fixed-metric waist band for all times

**Computer-assisted existence theorem.** A complete material movie $\widetilde Y_t$ has $\widetilde Y_0=F_0$ exactly, uses the frozen R2151 metric $g_*=F_0^*e$ and preserves the complete time interval. It is exactly $g_*$-isometric on a common positive-width band around the entire waist. On the whole sphere its relative spectral Gram error is below $6.1\cdot10^{-8}$. The movie is continuous in spatial $C^2$, consists of $C^2$ embeddings, has reach at least $.3308$, and retains material displacement above $.2D_0$ and genuine terminal image change.

**Preparing the outer surface.** Use the R2377 data $d=\beta_t-\gamma_t$ in the waist plane and $b=A_0-A_t$. On the upper shoulder put
$$
 P_t=F_t+\chi(x/L)d(q)+x\chi(x/L)b(q)e_3,\qquad L=1.3,
$$
and extend by the waist reflection and by the original physical position for $x\ge L$. Here $\chi=1-10s^3+15s^4-6s^5$ on $0\le s\le1$ and is zero thereafter. Its endpoint derivatives give $C^2$ compatibility at the reflection and the outer edge. The waist position, angular derivative and transverse derivative are exactly $\beta_t,\beta_t',A_0e_3$. At $t=0$ both increments vanish everywhere.

The following estimates hold over all material points and times in each slab. The support column lower-bounds $n_P\cdot WP-.3308\,n_P\cdot Wn_P$. Entries are rounded outward.

| Time | $\sup|P-F|$ | Relative Gram error | Maximum absolute principal curvature | Support surplus |
|---|---:|---:|---:|---:|
| $[0,1/4]$ | $9.961\,10^{-10}$ | $5.948\,10^{-8}$ | $3.022907$ | $.11475994$ |
| $[1/4,3/4]$ | $2.370\,10^{-9}$ | $5.622\,10^{-8}$ | $3.022905$ | $.11475994$ |
| $[3/4,1]$ | $1.368\,10^{-9}$ | $3.732\,10^{-8}$ | $3.022903$ | $.11475994$ |

**Enclosure.** The speed word $S_t=s_t^2$ and the exact cleared numerator for $b$ use the Arb contraction of [R2377](R2377-a-common-exact-isometric-collar-on-the-entire-physical-waist-for-the-full-fixed-motion.md). Bound the finite angular coefficients of $b,b',b''$ after division by the positive clock denominator. Put $\lambda=s_0/s_t-1=(S_0-S_t)/(s_t(s_t+s_0))$. Bound $\lambda,\partial_q\lambda$ over a $384$ by $192$ partition of the cosine-angle and longitude parameters using cell-center first derivatives and coefficient bounds for the quadratic remainder. From $d'=\lambda\gamma_t'$ and $d''=\lambda'\gamma_t'+\lambda\gamma_t''$ bound both derivatives. Integrate $|d'|$ over at most two reflection quadrants starting at the common basepoint. Across all times the bounds for $|d|,|d'|,|d''|$ are $2.245\cdot10^{-9},9.215\cdot10^{-10},3.920\cdot10^{-8}$.

Apply the product rule with $|\chi'|\le1.875$, $|\chi''|\le6$. For $V=P-F$ this gives operator bounds $E$ for $dV$ and $H$ for the coordinate Hessian as a vector-valued quadratic form. The original shoulder second-jet bound $Q$ on $x\le L$ comes from the positive controls of R2245 and signed increments of R2237. Write $a=.22777$ for the singular-value lower bound of R2159 and $\delta=E/a$. As $|n_P\cdot dF(v)|\le E|v|$, the oriented normal difference is at most $\delta(1+2\delta^2)$. The Gram increase is at most $2\sqrt{1+7.400849\cdot10^{-9}}\delta+\delta^2$. The new curvature upper bound is
$$
 \frac{3.0229+(H+\delta(1+2\delta^2)Q)/a^2}{(1-\delta)^2}.
$$
Subtract $|V|+|n_P-n_F|(|F|+2\cdot.3308)$ from the original support surplus. Outside the correction use the original estimates.

**Inserting the two-sided collar.** Let $Y$ be the full-time exact collar of R2377 and set $\Delta=Y-P$. Their complete first jets agree on the whole waist, uniformly in time. Hence $|\Delta|\le Cx^2$ and $|d\Delta|\le C|x|$. With a smooth cutoff $\theta$ equal to zero for arguments at most zero and one for arguments at least one, use
$$
 P+\theta(\log(\alpha/|x|)/M)\Delta.
$$
This equals $Y$ for $|x|\le\alpha e^{-M}$ and $P$ for $|x|\ge\alpha$. On the transition the cutoff terms contribute at most $C/M$ to the second derivative and $C\alpha/M$ to the first derivative. The second derivative is the convex combination of the actual second jets up to $O(1/M)$. Their first jets differ by $O(\alpha)$, so in a common tangent frame their second forms obey the same convex-combination bound up to $O(\alpha+1/M)$. All constants are uniform by spatial $C^2$ continuity over the compact time interval. Choose large finite $M$ and small positive $\alpha$ to preserve curvature below $3.02295$, support surplus above $.114$, and Gram error below $6.1\cdot10^{-8}$. The extra position change is $O(\alpha^2)$. At $t=0$ the collar already agrees with $F_0$.

Since $.3308\cdot3.02295<1$, the weighted-support tube argument of [R2155](R2155-the-full-time-tangent-rank-and-focal-test-on-the-fine-physical-sphere.md) applies to the complete sphere. The positive material and image margins of R2151 and $D_0<3.30655$ of R2194 survive by the position bound and reduction of $\alpha$ as needed. The global error estimate leaves the fixed-input refinement target open.

[Immutable solver](https://github.com/Rogerhu12/math-research-public/blob/26c11e4e3384ef42538cdbb4d5aaafbe816ee839/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) · [Public run 48919646798](https://github.com/Rogerhu12/math-research-public/actions/runs/48919646798). In time order the JSON SHA-256 digests are
~~~text
9898f315e9e8d9d884a2a5045b61d537f35c529ac4094a9da6f6931479b4cf1e
b1f4bd7ab7bc67cbab6ea053d993c90e324081c3674e27223c184cc9e026f188
28eac99e1a5a5aa415a11a1f430e7560c5da00ac8926964131ba0b971d0f6256
~~~
