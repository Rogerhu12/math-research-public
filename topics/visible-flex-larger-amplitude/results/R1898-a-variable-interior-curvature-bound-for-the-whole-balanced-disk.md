# R1898. A boundary curvature bound controls the entire balanced polar disk

**Proved by a differential inequality and directed enclosures.** For the actual polynomial metric in [R1878](R1878-true-complete-graph-caps-from-the-balanced-latitude-through-the-pole.md), take any of the strictly convex disk realizations there, or a sufficiently regular strictly convex isometric realization of that disk with the same metric. If both principal curvatures in magnitude are at most $2.914$ on the rim $x=3.2$, they are at most $3.014$ on the **whole** disk including the pole. For the developed convex-domain graphs of R1878 or R1886, [R1890](R1890-the-actual-graph-cap-reach-is-its-minimum-principal-radius.md) therefore gives closed-set reach at least $1/3.014>.33134$. The conclusion is conditional on a true rim estimate. Neither a disk approximation nor the curvature of a formal shoulder frame supplies this hypothesis.

## Variable barrier

Choose the sign of the shape form $A$ so its eigenvalues are $\lambda\ge\mu>0$. Put
$$
 s=(3.25-x)_+,\qquad L=3.014-40s^2,\qquad \Omega=-\nabla^2 L .
$$
The following are purely intrinsic inequalities on the given disk. All tensor derivatives are in the material metric.
$$
\begin{aligned}
 &0<K<L^2,\quad \Omega\ge0,\\
 &\mathcal T(y)=\nabla^2K+
 K(3L^2-2L^3y-K+y\,\operatorname{tr}_g\Omega)g
 -y(dL\otimes dK+dK\otimes dL)>0
 \qquad (y=0,1/L).
\end{aligned}                                                    \tag{1}
$$
On the constant part it suffices to test $y=1/L$. At the join the constant extension from the right is a smooth upper test for $L$. Both sides of (1) are checked up to their edges.

Suppose $\lambda-L$ has a positive maximum in the interior. This includes a maximum at the join, using the upper test just given. Since $K<L^2$ the two eigenvalues are distinct there. Choose a normal orthonormal frame principal at that point. Indices after a semicolon denote covariant derivatives. In particular $A_{11;i}=L_i$ and
$$
 A_{22;1}=(K_1-\mu L_1)/\lambda,\qquad A_{12;1}=L_2 .
$$
Commuting the Codazzi derivatives as in R1890 gives $A_{11;22}=A_{22;11}+K(\lambda-\mu)$. The second derivative of the larger eigenvalue in direction $i$ is $A_{11;ii}+2A_{12;i}^2/(\lambda-\mu)$. Applying the determinant product rule to $K_{;11}$ thus yields
$$
\begin{aligned}
 0&\ge\mu(\lambda-L)_{;11}+\lambda(\lambda-L)_{;22}\\
 &=K_{;11}+K(\lambda^2-K)
 -2L_1 K_1/\lambda+2\mu L_1^2/\lambda+2L_2^2\\
 &\quad+2(\mu A_{12;1}^2+\lambda A_{12;2}^2)/(\lambda-\mu)
       +\mu\Omega_{11}+\lambda\Omega_{22}.
\end{aligned}
$$
Use $\mu=K/\lambda$, positivity of $\Omega$, and the tangent inequality $y^{-2}\ge3L^2-2L^3 y$ at $y=1/L$. The right side is at least $\mathcal T(1/\lambda)_{11}$, positive by affine interpolation in (1). This proves the claimed estimate. The differentiations are valid for $C^2$ shape forms in the interior, in particular for the elliptic graphs with the regularity through the pole proved in R1878. A rim maximum is already controlled by hypothesis.

## Exact metric and the two coordinate computations

Use the original aligned endpoint with WORD=0, $b=.004$, and the full interval $1.76\cdot10^{-6}\le d\le6.68\cdot10^{-6}$. All times use that one metric. Write $p=B\phi(\tanh x)$, $B=.5704$, $V=p^2-p'/2$, $G''=VG$, $G(0)=1,G'(0)=0$, $r=1/G$, $u=G'/G$, $h'/h=-2p$, $h(0)=1$. The vertical scale of the endpoint is written $\ell$ to distinguish it from the ceiling $L$. The unboosted average and difference in the moving radial, azimuthal and vertical axes are
$$
 X=(r,0,z),\quad z'=\ell r^2,\qquad
 Y=e(rh\cos2q,-rh\sin2q/2,h(u+p/2)\cos2q/\ell).
$$
The linear alignment of $X+Y,X-Y$ is the one in R1836, written in the common moving axes. Derivatives of the unaligned Cartesian vectors are taken **before** this pointwise basis change. In particular if $(a,b)$ are components of the horizontal part, its angular derivative has components $(a'-b,b'+a)$. The four angular derivatives of $(C,-S/2)$ with $C=\cos 2q,S=\sin 2q$ are $(-3S/2,0),(-3C,-3S/2),(15S/2,-6C),(21C,39S/2)$. Ordinary product derivatives of $u'=V-u^2$, the height and the exponential factors give all meridian jets through order four. On the collar
$$
 \Omega=80(dx^2-s\nabla^2x).
$$
The test for positivity uses the first diagonal entry of $\Omega/80$ and its determinant divided by $s$, with the latter expression continued algebraically to $s=0$.

For the inner disk use Cartesian material coordinates $(a,b)=(r\cos q,r\sin q)$ in this paragraph only. Before the alignment,
$$
 Y=e k(a^3,-b^3,(u+p/2)(a^2-b^2)/\ell),\qquad k=h/r^2 .
$$
Set $R=r^2$, $v=(u^2-B^2)/R$, $T=(1-\tanh x)/R$, $p_1=(p-B)/R$, $V_1=(V-B^2)/R$. Dividing the translated input polynomials by $1-\tanh x$ first removes the pole singularity. The identities used for the Taylor coefficients are
$$
\begin{aligned}
 Rv_R&=-V_1,& RT_R&=((1+\tanh x)/(2u)-1)T,\\
 2u u_R&=v-V_1,& k_R&=k(p_1-v/(u+B))/u,\qquad z_R=-\ell/(2u).
\end{aligned}
$$
At a given point use increments in the two fixed directions radial and transverse there, scaled by $r$. The relative squared-radius increment is $2\xi+\xi^2+\eta^2$. Substituting this into the relative radial jets and collecting degrees before scaling back gives no negative powers of $r$. For example, the cubic factors of $Y$ in these two directions are
$$
 (C A^3-S(3A^2D+D^3)/2,\ -C D^3-S(A^3+3AD^2)/2)
$$
in units of $r^3$, where $A=1+\xi,D=\eta$. The vertical quadratic factor is $C(A^2-D^2)-2SAD$. The limit covers the pole by continuity.

For either chart put $N=F_1\times F_2$, $J=|N|^2$. Compute through degree two
$$
 K=\frac{(N\cdot F_{11})(N\cdot F_{22})-(N\cdot F_{12})^2}{J^2},
\quad
 (\nabla^2 K)_{ij}=\partial_{ij}K-(g^{ab}K_a F_b)\cdot F_{ij}.
$$
In differentiating the position Taylor series by the multi-index $(a,b)$, its coefficient at $(i+a,j+b)$ is multiplied by $a!b!\binom{i+a}{a}\binom{j+b}{b}$. Omitting the two factorials would be wrong for the pure second derivatives. Positive diagonal entries and determinant test the symmetric two-by-two tensor in (1).

## Enclosures and reproduction

The scalar interval march for $(G,G',\int r^2)$ is that of R1736 with step $1/640$. On each finite slab of width $\Delta$, the checked bounds $0<u_0\pm2\Delta<1$, $|V|<1$ give the enclosure for $u$ by first exit, tightened by its differential equation. Monotonicity bounds $r$ by the endpoint values, and $k$ follows from $(\log k)'=2(u-p)$. The inner calculation also uses $v_x=2uV_1$ and the checked $2u<1+\tanh x$ for monotone $T$.

On $x\ge16$, $u$ remains in $[.5703,.5705]$ by the inward Riccati inequalities. Hence $RT_R/T\ge\gamma>.75$. Thus $T(R)\le T(R_0)(R/R_0)^\gamma$ for $R\le R_0=r(16)^2$. Integrating $|Rv_R|$ bounds the variation in $v$ by $T(R_0)\sup |(V-B^2)/(1-\tanh x)|/\gamma$. The logarithmic derivative in $R$ bounds $k$ by exponentiation over length $R_0$. This is the entire ray. Reflection supplies the other angular half. All tests use Arb at 128 bits on closed boxes, subdividing angles or radial slabs on failure. The following entries are lower bounds rounded down, with tensor determinants in the actual chart of each row.

| Meridian indices in units of 1/640 | Chart | Accepted boxes | $K$ | $L^2-K$ | $\det \mathcal T(1/L)$ |
|---|---|---:|---:|---:|---:|
| 2048–2080 | $x,q$ | 1599 | 1.365 | 6.79 | 9664 |
| 2080–2176 | $x,q$ | 17024 | 1.225 | 7.54 | .000704 |
| 2176–2432 | $x,q$ | 12049 | .756 | 7.71 | .00157 |
| 2432–3072 | Cartesian | 13093 | .292 | 8.23 | .02936 |
| 3072–4096 | Cartesian | 1176 | .162 | 8.70 | .00591 |
| 4096–pole | Cartesian | 775 | .150 | 8.81 | .02352 |

On the first band the first entry and reduced determinant of $\Omega/80$ exceed $.999$ and $1.148$. Its trace after multiplication by 80 exceeds 489. The determinant at $y=0$ exceeds $.05355$. Both endpoint matrices have strictly positive first entry. The right-hand test at the join is included in the next band.

Use [meridian jets](../scripts/r1898/meridian.py) with SECTION=0,1,2 from run 48757737879 and [Cartesian jets](../scripts/r1898/cartesian.py) with SECTION=3,4,5 from 48757162555. The latter run also tried sections 0–2, which had unresolved boxes and contributed no band there. Each workflow uses WORD=0, PART=waist, and the three pinned dependencies of R1878 on Python 3.12 with python-flint 0.8.0. The initial survey 48755630385 missed the factorials above and is invalid. Survey 48756565195 corrected them and cross-checked $K$ against independent radial second forms at selected points. Neither survey supplies any interval of the proof. [Run and output identities](../notes/r1898-outputs.md) allow comparison with the uncommitted outputs.

The rim bound need only be proved once per actual disk at each time. No additional interior curvature assumption is needed. This still leaves the two shoulders and their joint normal tube with the caps.
