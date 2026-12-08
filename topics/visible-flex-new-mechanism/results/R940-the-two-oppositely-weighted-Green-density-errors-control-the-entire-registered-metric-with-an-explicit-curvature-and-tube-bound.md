# Two area measures control the entire registered conformal error

Let a closed smooth physical sphere have metric $G$, reach at least $r>0$, and a genuine one-to-one conformal registration on the unit round sphere. The candidate material metric is fixed and positive, $g_*=\lambda\,g_{\rm round}=e^eG$. The following argument also applies to $C^2$ immersions with established conformal charts for which the curvature transformation holds weakly and the physical position satisfies the weak Gauss formula. This use of weak identities concerns measuring a given surface. Constructing an exact $C^2$ limit remains a separate problem.

Write $K_0=\|K_*\|_\infty$, $\lambda_l=\min\lambda>0$ and $\lambda_h=\max\lambda$. For $p\ge1$ define unnormalized integrals
$$
N_+=\int(e_+)^p\,dA_*,\qquad N_-=\int(e_-)^p\,dA_G,\qquad e_\pm=\max(\pm e,0).
$$
Thus these can both be measured in physical coordinates with the positive part weighted by $e^e$. Put $B_+=2\lambda_h(r^{-2}+K_0)$, $B_-=2(r^{-2}+K_0)$. For arbitrary $0<a\le 1$ and $0<b\le r/2$ put $C_b=16/[3(1-b/r)^2]$. Then
$$
\begin{split}
\|e_+\|_\infty &\le e^{2a}\left[\left(\frac{N_+}{\lambda_l\pi a^2}\right)^{1/p}+\frac{B_+}2a^2\right],\\
\|e_-\|_\infty &\le e^{2b/r}\left[C_b^{1-1/p}\left(\frac{N_-}{\pi b^2}\right)^{1/p}+\frac{B_-}2 C_b b^2\right].
\end{split}
$$
For a fixed target and uniformly positive physical reach, each right hand side is $O(N_\pm^{1/(p+1)})$ as its integral tends to zero, by taking the radius proportional to $N_\pm^{1/(2p+2)}$. Uniform relative Gram error is at most $\exp(\|e\|_\infty)-1$. The usable input is an upper bound on the continuous integrals for the actual registered surface.

Indeed, on $e>0$ the round-sphere Laplacian satisfies $\Delta_{\rm round}e=2\lambda(e^{-e}K_G-K_*)\ge-B_+$. On $e<0$, $\Delta_G(-e)=2(e^e K_*-K_G)\ge-B_-$. The Gaussian curvature bound follows from the two physical principal curvatures and reach. Taking positive parts preserves the lower Laplacian bounds in distributions by convex truncation.

For the physical inequality let $X_0$ be the center on the surface and $\rho=|X-X_0|$. On $B_b(X_0)$ one has $\Delta_G\rho^2\ge 4-4b/r\ge2$. Hence $f=e_-+(B_-/2)\rho^2$ is nonnegative and subharmonic there. For almost every $t<b$, the divergence theorem applied to $f(X-X_0)^\top$ gives
$$
t\frac d{dt}\int_{B_t}f\,dA_G\ge(2-2t/r)\int_{B_t}f\,dA_G .
$$
The boundary term has $\lvert\nabla_G\rho\rvert\le1$. The remaining gradient term is nonnegative, since it is the integral of $\Delta_G f$ against $(t^2-\rho^2)_+/2$. The inequality extends to continuous weakly subharmonic $f$ by testing with smooth approximations of these cutoffs. The small-ball limit of $t^{-2}\int_{B_t} f$ is $\pi f(X_0)$. Integrating and applying Hölder gives the claimed bound. In detail, the open normal tube of width $b$ on either side over the piece in $B_b$ lies in $B_{2b}$, is injective, and its Jacobian is at least $(1-b/r)^2$. Volume comparison gives $\operatorname{area}_G(B_b)\le C_b\pi b^2$. On the reference unit sphere, $\Delta\rho^2=4-2\rho^2\ge2$ when $a\le1$, and the extrinsic spherical ball has area exactly $\pi a^2$. The same argument gives the first inequality with $dA_{\rm round}\le dA_*/\lambda_l$.

## Direct numerical position of this test

In a true Green coordinate $v$ and harmonic conjugate of period $2\pi$, the round factor relative to the physical metric is $\operatorname{sech}^2(v)|dv|_G^2$. Thus the measured scalar is $e=\log(\operatorname{sech}^2(v)|dv|_G^2)+\log\lambda(v)$. Flat hard-seat registration and smooth polar extension remain conditions on the genuine map. The finite curved-disk calculations truncate a small pole and use quadrature on the rest. They require separate analytic tail and continuum error estimates to turn the displayed values into certificates.

The first complete numerical experiment minimized the physically weighted second and sixth moments on both curved quadratures. It used a single 21-coefficient radial metric throughout the step. With coarse and fine mean area normalization, the second-power norms fell from $.23887670/.23261506$ to $.23883582/.23257607$ and the sixth-power norms from $.76285155/.72399411$ to $.76272357/.72387191$. The sampled absolute log peaks remain $2.12409/2.03942$. The four adjoints matched independent two-sided physical solves to relative error $3.65\cdot10^{-7}$. All $890287$ retained physical stations passed the six geometry tests at $d=9.338115563094814$ with smallest focal determinant $1.95386\cdot10^{-5}$. The current integrals used $dA_G$ on both signs. The curvature test on the frozen candidate must also precede pursuing exact realization. These facts preserve the new physical surface for a better target.

The original accepted body is artifact $16173637426$. The new complete body, both actual material fields and their loads, and the one fixed density are artifact $16176050359$, $103453000$ bytes, SHA-256 `2f02fca68e25abd3ff473bad6c571cc2b32218edb6300203d93c5609937fbbd9`. The solver and differential are pinned by commits `7f510ab2` and `974e3827`. [Actual run 48076803083](https://github.com/Rogerhu12/math-research-public/actions/runs/48076803083)
