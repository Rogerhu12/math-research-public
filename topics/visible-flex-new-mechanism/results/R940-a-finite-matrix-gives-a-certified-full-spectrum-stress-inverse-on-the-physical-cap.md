# A finite matrix bounds the full spherical stress inverse on the physical cap

**Proved for one completed cap at a time.** The [spherical stress equations](./R940-the-exact-nonlinear-spherical-stress-equations-on-the-full-moving-physical-cap.md) admit an $L^2$ converse with a finite calculation of its constant even at large angular distortion. The calculation uses a bound on the distortion and finitely many integrals, followed by a matrix norm test that must eventually succeed. It still needs the full stress norm, or an additional estimate of its tail. A version uniform on compact families keeps a measurable residual on a smaller disk.

## Quantities and the finite test

Use normalized area on the round unit sphere $(S^2,\sigma)$ and the real orthonormal harmonics $Y_i$ including the constant. In the setting of the linked equations take a smooth diffeomorphism $F$ with $A=F^*\sigma$, and a positive metric $h=(1+a)A$ on the sphere equal to $\sigma$ on a nonempty open disk. Fix any smaller round disk $U$ with closure inside it. Set
$$
 q=\tfrac12\operatorname{tr}_\sigma A,\qquad T=A/q-\sigma,\qquad b=qa.
$$
On $U$, $A=\lambda\sigma$, $q=\lambda$ and $b=r:=1-\lambda$. No centering of $F$ is needed here. Write $Z_i$ for the divergence-free spherical tensors of the linked proof, $\circ$ for the trace-free part and
$$
 m_i=\int Z_i:(h-A),\qquad B_i=Y_i+2 Z_i^\circ:T \quad (\ell_i\ne 1).
$$
Then $\langle b,B_i\rangle=2m_i$. The actual angular quadratic term is included in $m_i$. Let $M_*=(\sum_{\ell_i\ne1}|m_i|^2)^{1/2}$.

Choose $L\ge1$ so that, with $\mu=(L+1)(L+2)$,
$$
 C^2=\frac{\mu}{2(\mu-2)}\ \|T\|_{\infty,\mathrm{HS}}^2<1.
 \tag{1}
$$
Such an $L$ exists. The eigenvalues of $T$ are opposite and strictly between $-1$ and $1$ by positive definiteness, with a strict uniform margin on the sphere.

For $R\ge L$ form the column of functions $B$ consisting of the $B_i$ through degree $R$ with degree one omitted, followed by these disk tests of all degrees through $R$:
$$
 \psi_j=\mathbf1_U\left(Y_j-r\frac{\int_U rY_j}{\int_U r^2}\right).
 \tag{2}
$$
If $r$ vanishes on $U$, use $\psi_j=\mathbf1_U Y_j$. Thus $\langle b,\psi_j\rangle=0$ exactly. Let $Y$ be the column of all harmonics through degree $L$, **including** degree one. For a real matrix $D$ with as many rows as $Y$ and columns as $B$, let $D_m$ denote its columns acting on the first block of $B$. Set
$$
 d=\lambda_{\max}\int(Y-DB)(Y-DB)^T,\qquad K=\|D_m\|_{\rm op}.
$$
The test is simply
$$
                         d+C^2<1. \tag{3}
$$
For any such choice
$$
 \boxed{\displaystyle
 \|b\|_2\le
 \frac{2\sqrt{1+K^2}}{1-\sqrt{d+C^2}}\ M_* .}
 \tag{4}
$$
One can then bound $\|a\|_2$ by division by $\min q$. For a sharper version the right multiplier in (4) can be replaced by
$$
 \frac{2\left(V+\sqrt{V^2+(1+K^2)(1-d-C^2)}\right)}{1-d-C^2},
 \qquad V=K\sqrt d+C .
$$
Upper bounds on $d,C,K$ suffice. For example, after selecting $D$ numerically one may fix it to rational entries and check (3) by positive definiteness of $(1-C^2)I-\int(Y-DB)(Y-DB)^T$ with outward bounds. There is no need for a certified rank decision on the Gram matrix of $B$.

## Estimate

Write $P$ for harmonic projection through $L$. The remainder rows $Y-DB$ as a map from scalar $L^2$ to the finite coefficient space have norm $\sqrt d$. Consequently
$$
 \|Pb\|_2\le 2K M_*+\sqrt d\,\|b\|_2.
$$
The trace-free Hessians are orthogonal by the integrated Bochner formula. More explicitly, with $\mu_i=\ell_i(\ell_i+1)$ and $\ell_i\ge2$,
$$
 \|Z_i^\circ\|_2^2=\frac{\mu_i}{8(\mu_i-2)}.
$$
Apply Bessel's inequality to $bT$ against these orthogonal tensors above $L$. Their contribution to the tail of the coefficients of $b$ has norm at most $C\|b\|_2$, so
$$
 \|(1-P)b\|_2\le 2M_*+C\|b\|_2 .
$$
Taking the Euclidean norm of the two bounds gives (4). Squaring the two bounds before isolating $\|b\|_2$ gives the sharper factor. This computation does not assume that the index sets in the two estimates for $M_*$ are disjoint.

## Why a finite matrix must pass

The following argument uses the [open round disk kernel calculation](./R940-an-open-round-disk-removes-the-entire-nonlinear-angular-stress-kernel-at-arbitrary-distortion.md). Here it is applied to an arbitrary scalar function in the annihilator of the rows. Suppose $v\in L^2$ is orthogonal to every $B_i$ and $\psi_j$. The restrictions of the harmonics are dense on $U$ by zero extension, so $v|_U$ is a scalar multiple of $r$ when $r\ne0$ in $L^2(U)$, and zero otherwise. Also $v(\sigma+T)$ is orthogonal to every $Z_i$. Since
$$
 2(\mu_i-2) Z_i=-\operatorname{cof}(\nabla^2Y_i+Y_i\sigma),
$$
and the expression on the right vanishes in degree one, $v$ satisfies the adjoint equation
$$
 \int v\operatorname{cof}(\sigma+T):(\nabla^2f+f\sigma)=0
$$
for all smooth $f$ by harmonic expansion and linearity of the cofactor in dimension two. This is uniformly elliptic with smooth coefficients, so $v$ is smooth. On $U$ the equation is $\Delta v+2v=0$. If $v$ is a nonzero multiple of $1-\lambda$ there, it forces $\Delta\lambda=2(1-\lambda)$, while curvature one of $\lambda\sigma$ gives $\Delta\log\lambda=2(1-\lambda)$. The round disk calculation forces $\lambda=1$, a contradiction. Thus $v$ vanishes on $U$ and hence on the sphere by elliptic unique continuation.

The complete row span is therefore dense in $L^2$. Each of the finitely many entries of $Y$ can be approximated in $L^2$ by a finite linear combination of the rows. Choosing the sum of the squared errors below $1-C^2$ suffices for (3), since it bounds the largest eigenvalue by the trace. Taking the largest required degree gives a finite $R$. No particular condition number or useful size of $R$ has been assumed.

## Uniform version with the actual disk residual

On a compact continuous family with the same smaller disk $U$ and uniformly positive continuous $A$, replace (2) by $\psi_j=\mathbf1_UY_j$ throughout. The annihilator argument is simpler now because the restrictions imply $v|_U=0$. The same strict test therefore terminates on each member. The entries and the distortion bound vary continuously, so for each member its successful $D$ works with a strict margin on a neighborhood. A finite subcover suffices for a uniform estimate. If $D_U$ denotes the disk columns of $D$, the resulting bound on each neighborhood is
$$
 \|b\|_2\le
 \frac{2\sqrt{1+K^2}\,M_*+
 \|D_U\|_{\rm op}\,\|1-\lambda\|_{L^2(U)}}{1-\sqrt{d+C^2}}.
$$
Indeed the disk moment vector has norm at most $\|\mathbf1_U(1-\lambda)\|_2$ by Bessel's inequality, and the extra term enters only in the low modes. One may also retain just the norm of the measured finite disk moment vector. This version avoids assuming continuity of the normalized rank-one projection in (2) when $\lambda\to1$. It does not yield a uniform linear bound solely in terms of $M_*$ at such a transition.

For the moving physical cap one must still produce $F$, control the load tail and the passage to uniform error, and verify any finite-error seam repair, the tube and the displacement conditions. The matrix test concerns the inverse constant for a given angular development.
