# Finite angular Fourier spectrum of mean curvature forces a rotational immersion of a complete rotational two-sphere

**Result.** Let $X:S^2\to\mathbb R^3$ be a $C^2$ isometric immersion of a smooth rotational metric with two regular poles. Let $u$ be its true, $2\pi$-periodic material angle. If the signed mean curvature $H$ has a uniform finite Fourier degree in $u$ on the punctured sphere, every material rotation is carried by a Euclidean rotation. The Gaussian curvature can change sign. The result covers immersions, so it needs neither convexity nor an embedded-image hypothesis.

In particular, a noncircular Smyth disk cannot be closed to such a sphere by an annulus of finite angular degree in $H$ and a second constant-mean-curvature disk. This holds with both the radial metric and the waist shape free. The same conclusion holds for a reflection double when the finite-degree condition holds on the added band. A nonzero true angular Fourier tail of arbitrarily high degree is necessary. The theorem does not estimate its size at a fixed positive metric tolerance.

## The highest Gauss coefficient and the two regular poles

Write $dx=ds/P(s)$ where $s$ is meridian arclength and $g=ds^2+P(s)^2du^2$. Regularity at the two poles gives $x\in\mathbb R$ and $P\to0$ at both ends. In these coordinates $g=P^2(dx^2+du^2)$. Put $p=P_x/P$, choose one continuous normal on the sphere, and set
$$
 Q=(\mathrm{II}_{xx}-\mathrm{II}_{uu}-2i\mathrm{II}_{xu})/2,\qquad q=Q/P^2 .
$$
Both $H$ and $q$ are bounded because the physical second fundamental form is continuous on a compact surface. Gauss and Codazzi in these conformal coordinates read
$$
   K=H^2-|q|^2,\qquad
   (\partial_x+i\partial_u)Q=P^2(\partial_x-i\partial_u)H .                 \tag{1}
$$
The second identity is distributional at $C^2$ regularity. It also follows by commuting distributional second derivatives of the $C^1$ moving frame, whose connection in the tangential block is fixed by $g$. All Fourier coefficients below are continuous. For frequencies $|k|>N$, where $H_k=0$, (1) gives $Q_k=C_k e^{kx}$. The bound $|Q_k|\le C P^2$ at both poles forces $C_k=0$.

Suppose $N\ge1$ and neither $H$ nor $q$ has any modes above $N$ in absolute value. Use complex Fourier coefficients in the convention $e^{iku}$, and put
$$
  A=2H_N,\quad U=q_N+\overline{q_{-N}},\quad V=q_N-\overline{q_{-N}},
  \qquad L=U-A .
$$
The $2N$ coefficient of the radial Gauss curvature is zero. Only the two top coefficients enter, so $H_N^2=q_N\overline{q_{-N}}$. The two Codazzi equations for the top modes give
$$
 V^2=L(U+A),\qquad
 L'=NV-2pU,\qquad V'=N(U+A)-2pV .                                       \tag{2}
$$
In particular $L,V$ are $C^1$, even when $H_N$ is only continuous. No assumption of mirror symmetry makes these coefficients real.

Take a connected component of $\{V\ne0\}$. There $L\ne0$, so $D=V/L$ is well defined and $U+A=D^2L$. Equations (2) give
$$
       D'=pD(D^2-1),\qquad (P^2 V)'=N D(P^2 V).                            \tag{3}
$$
Writing $D=d+ib$ yields $d'=p\,d(d^2-3b^2-1)$. Thus $d$ has fixed strict sign or vanishes identically on the component. By (3), $P^2|V|$ is monotone there. It tends to zero at both ends of the component: finite endpoints are zeros of $V$, and at either infinite endpoint $P\to0$ while $V$ is bounded. This contradicts its positivity. We conclude $V=0$ everywhere.

Now (2) gives $U=-A$ and $(PU)'=0$. Pole regularity again forces $U=A=0$. This removes both modes $\pm N$ of $q$ and $H$; descending in $N$ leaves only their means. The first and second fundamental forms are therefore invariant under every shift $u\mapsto u+\alpha$. Matching one oriented frame and one point gives the unique proper rigid motion carrying $X$ to the shifted immersion, by uniqueness for the Gauss–Weingarten system on the connected surface. These motions form a continuous circle action. Averaging an orbit gives a common fixed point, and the connected compact subgroup acts by rotations about one fixed axis. The action is nontrivial since $X_u\ne0$ on every regular latitude.

## Consequences for a reverse construction from an exact disk

1. If all three Cartesian components of the exact position have a common finite angular degree $M$, then
   $$
       2P^4H=(X_{xx}+X_{uu})\mathbin{\cdot}(X_x\times X_u)
   $$
   for the corresponding normal. Thus the true mean curvature has degree at most $3M$ and the theorem applies. An exact nonambient carrier therefore also needs unbounded angular spectrum in its complete Cartesian position. Fixed finite control vectors can still define such a position through nonlinear functions. Finite angular approximations may increase their degree under refinement.
2. A more local closure interface remains available with an infinite angular tail. Evolve an exact rotational intrinsic disk until a regular latitude $s=L$ with $P_s=0$ and $\mathrm{II}_{su}=0$ around the whole circle. Writing $T=X_s$ and $e=X_u/P$, the two Gauss–Weingarten terms of $T_u=P_s e+\mathrm{II}_{su}N$ vanish. The rim lies in a plane perpendicular to the constant world vector $T$. Reflecting the disk in that plane and reversing $s$ matches all two-jets: $X_{su}=0$, $X_{ss}$ is normal to the surface and perpendicular to $T$, and $X_{uu}$ lies in the rim plane. This gives a $C^2$ isometric immersed double. Embeddedness, the full tube, the diameter, the material displacement, and a moving open patch for an image-changing mark still require evidence on the same double. On a nonround Smyth disk the monomial Hopf differential produces a nonzero mixed coefficient on each genuine material circle. Any reflected closure must first change the second fundamental form outside that disk.
3. A fixed projected Fourier solve, a finite tolerance, or a degree bound for an auxiliary squared-distance function alone does not impose a finite degree on the true mean curvature of a candidate with nonzero metric residual. The current free-pole scalar search can generate infinitely many angular harmonics in its true $H$. If two exact CMC caps are retained, any harmonics required by the theorem must occur on the connecting region. This is a constraint on the physical design of the connector, with no preferred profile of positive and negative curvature.

The earlier height-spectrum results use a one-end height condition on a material annulus. The argument here works with the physical mean curvature on a complete sphere and both regular poles; there is no flat circular collar or prescribed Cartesian height. Smyth disks themselves are consistent with (1) because they carry a single pole and a nonzero holomorphic Hopf coefficient. The known CMC examples with a nonambient intrinsic circle are complete immersions of the plane. Freese and Weber classify a twisting subclass via principal-curvature and principal-direction hypotheses; the complete-sphere argument above uses neither hypothesis. [R817, the angular height equation](../../visible-flex-larger-amplitude/results/R817-finite-angular-spectrum-rigidity-and-tilt-transfer-bound.md) · [Burns and Clancy, Theorem 1.1](https://doi.org/10.1017/S0013091504000598) · [Freese and Weber, Theorem 1.3](https://arxiv.org/abs/1607.08503)
