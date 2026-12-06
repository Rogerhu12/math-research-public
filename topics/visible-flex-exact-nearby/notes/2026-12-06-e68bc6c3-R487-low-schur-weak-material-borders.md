# The weak physical metric columns and material gauges of the final R487 border

Use the complete physical two-cut annulus of the final degree-96 field with SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`. Test in material $H^1$ with normalized physical angle measure and ordinary conformal time. Both real metric columns of the frozen-KW annular residual admit a weak formula involving only the logarithmic radius change and its **first** meridional derivative. This keeps the true phase metric variable in the same bordered problem as the amplitude, KW and scalar. The top-frequency projection of either column and the gauge rows can be priced in these same norms.

Write $P=v_\tau/w$, $A=v_\theta/w$, $\gamma=\delta\log w$, $C=\gamma'$, $\delta k=-C'$, and $\delta W=2\gamma(P^2+A^2)$ at fixed physical scalar. Use the sign convention $E=-w^2FW^{-3/2}+\lambda_{\rm KW} b_{\rm KW}$, where $F=\det B-KW$ and $b_{\rm KW}=-w^2\sqrt W\,\zeta_*/(4v^2)$ is the frozen finite harmonic weight. For any real or complex test $z$ take the usual complex conjugate in the second slot. With that notation suppressed, the exact weak physical metric column is
$$
 \int C W^{-1/2} z_\tau
 +\int w^2W^{-3/2}\left[2\gamma(\det B+B_{ss}+B_{\theta\theta})
          +(K+3F/(2W))\delta W+{C\over w}(P B_{\theta\theta}-A B_{s\theta})\right]z
 +\lambda_{\rm KW}\int b_{\rm KW}(2\gamma+\delta W/(2W))z .
$$
Indeed
$$
 \delta\det B=-2\gamma(2\det B+B_{ss}+B_{\theta\theta})+
 (C/w)[P(B_{ss}-B_{\theta\theta})+2A B_{s\theta}],
 \qquad \delta K=(\delta k-2\gamma k)/w^2 .
$$
In the derivative of $E$ the curvature-derivative contribution is $-C'W^{-1/2}z$. Both physical slope columns vanish on both end cuts. Integrating by parts and using $W_\tau=-2w(PB_{ss}+A B_{s\theta})$ gives the displayed expression. The full off-shell $F$ term remains. For the physical amplitude take $(\gamma,C)=(\int c_1,c_1)$; for the true compact phase take $(\gamma,C)=(h,h')$. Its support is contained in $(4.76498,6.19975)$, strictly between the two true roots, so the compact control does not move either root at the final parameters. The amplitude may do so. The genuine northern cap amplitude column must be added separately; the compact phase profile changes neither cap. The displayed KW term differentiates a **fixed** weight at the actual nonzero trial multiplier. If a varying full Green weight is used at a nonzero multiplier, its additional variation is $-\lambda_{\rm KW}w^2\sqrt W\,\delta\zeta/(4v^2)$. At an exact solution with zero auxiliary multiplier that additional variation vanishes.

**Full angular costs.** The [complete final continuous transfer](2026-12-06-e68bc6c3-R487-low-schur-bidirectional-operator-receipt.json) and the [residual Fourier envelope](2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json) give on physical $|\Im(3\theta)|\le.017$ the prices $\Re W>.56890833$, $|W|<7.000362$, $|P|<1.510108$, $|A|<.511009$, $|F|<2.7927\,10^{-8}$. Use $|k|<9.543$, $w<1.722$ and $|b_{\rm KW}|<42.218$, together with the actual modulus bounds for all three $B$ entries. The bound $w^2|\det B|\le |k|\,|W|+w^2|F|$ avoids a separate product of the Hessian estimates. The amplitude has $|\gamma|<1.235$, $|C|<13.261$ and the compact control has $|\gamma|\le1$, $|C|<5$. For the two columns respectively the radial-test-derivative coefficient is bounded by $17.582,6.630$, and the zeroth-order coefficient by $1427.391,880.740$ on the whole complex cylinder.

Let $Q_n$ project to physical indices $|j|>n$ with physical frequency $3j$. A coefficient bounded by $B$ on both strip boundaries has $\|Q_n b\|_{L^2_\theta}\le\sqrt2B e^{-.017(n+1)}$ by translating the positive and negative Fourier tails separately. For the zeroth-order term the high test additionally saves $1/[3(n+1)]$. The clock length is below $12$. One extra physical angular derivative costs at most $1+3(n+1)$ times the same exponential bound because $(1+3j)e^{-.017j}$ decreases after $n=2048$. Thus

| Annular column | $H^1$ dual bound | Tail $|j|>2048$ | Tail with one angular derivative |
| --- | ---: | ---: | ---: |
| Physical amplitude | $<4945.01$ | $<6.503\,10^{-14}$ | $<3.998\,10^{-10}$ |
| Actual compact phase metric | $<3051.06$ | $<2.473\,10^{-14}$ | $<1.520\,10^{-10}$ |

**The two original gauges.** For material data $z=\sum_{j\ge0} z_j(\tau)\cos(3j\theta)$ and binary64 warp $a=.43$, the center gauge is $z_0(0)-z_0(T)$. It annihilates every positive frequency. The amplitude row is the first nonconstant Möbius coefficient on the preserved material anchor $t_a=5.244888502563817$. On the Möbius circle $e^{3i\theta}=(e^{iy}+a)/(1+a e^{iy})$. The linear Taylor coefficient of its $j$th power at $e^{iy}=0$ gives the **exact** expression
$$
 \Gamma_a(z)=(1-a^2)\sum_{j\ge1}j a^{j-1}z_j(t_a).
$$
The original 848-node anchor is index 414. Refinements retain this time by looking up the old anchor in their new time lists. Both distances from the anchor to a polar cut exceed one.

At fixed $z_j(t_a)$ the least value of $\int|z'_j|^2+p_j^2|z_j|^2$ is $p_j[\tanh(p_jt_a)+\tanh(p_j(T-t_a))]|z_j(t_a)|^2$ with $p_j=\sqrt{1+9j^2}$. This follows from the two free-endpoint hyperbolic-cosine minimizers. The mean-square norm of a nonconstant cosine is $1/2$. Both hyperbolic tangents for $j\ge1$ exceed $.995$. For $Q_n$ the squared dual norm of the material anchor is therefore bounded by $(1-a^2)^2\sum_{j>n}j a^{2j-2}/2.985$. For a one-derivative test loss insert $1+9j^2$ in this sum. At $n=46$ the two bounds on the **norms** are $4.953\,10^{-17}$ and $7.018\,10^{-15}$; at $n=24$ they are $4.191\,10^{-9}$ and $3.175\,10^{-7}$. Choosing every meridional partition to contain the anchor and both endpoints annihilates both gauges on the entire zero-nodal subspace, for every Fourier index. The gauge rows then need no correction from eliminating that subspace. A global constant scalar variation also vanishes in both gauges. Its nonzero phase response is the [actual constant phase pivot](2026-12-06-e68bc6c3-R487-low-schur-first-order-optical-return.md).

[Directed budget](2026-12-06-e68bc6c3-R487-low-schur-weak-material-borders.mjs) · [Short receipt](2026-12-06-e68bc6c3-R487-low-schur-weak-material-borders-receipt.json) · [R487 physical clocks](2026-12-06-e68bc6c3-R487-46-scalar-material-time.json) · [Exact gauge definitions](2026-12-06-e68bc6c3-R487-scalar-bvp-kernel.mjs) · [Full annular meridional Schur](../results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md)
