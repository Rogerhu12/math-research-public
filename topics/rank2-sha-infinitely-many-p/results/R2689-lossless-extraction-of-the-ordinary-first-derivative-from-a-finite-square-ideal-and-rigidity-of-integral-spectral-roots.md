# R2689 — Lossless extraction of the ordinary first derivative from a finite square ideal and rigidity of integral spectral roots

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-lossless-extraction-of-the-ordinary-first-derivative-from-a-finite-square-ideal-and-rigidity-of-integral-spectral-roots.md)。以下保留全部证明正文。

# Lossless extraction of the ordinary first derivative from a finite square ideal and rigidity of integral spectral roots

Use $A:y^2=x^3+225$ and sufficiently large split ordinary $p$. In an ordinary coordinate write $t=v_p U_A'(0)$ and $\lambda$ for the residual degree of the original unary series. Set $b=0$ if the first primitive pure wild layer is nonzero and $b=1$ otherwise. The following uses the actual bound
$$
                              \lambda<p^{b+1}-1.                       \tag{1}
$$
For $b=0$ see [the first wild bound](../notes/2026-12-12-packing-short-eisenstein-rotations-and-a-lossless-quarter-power-bound-for-the-first-wild-layer.md), and for $b=1$ see [the cubed-conductor bound](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md).

Let $a\ge1$, $n\ge a+b$, $G_n=\langle g\rangle$ cyclic of order $p^n$, $R_{n,a}=(\mathbf Z/p^a)[G_n]$, and $I=(g-1)$. Let $J$ be any of the following ideals in $R_{n,a}$.

* Reduce the zero-mass array with primitive Fourier values
$$
                       \alpha^{2(n+2-h)} X_\eta/q,\qquad h=i+1
                                                                     \tag{2}
$$
on characters of order $p^i$, $1\le i\le n$. Here $\alpha$ is the ordinary root of $E_9$, and $X_\eta,q$ are the actual mixed Robert products and the fixed rational scale in [the coefficient-nine square](../notes/2026-12-12-one-bounded-coefficient-nine-table-is-a-rationally-calibrated-square-root-of-the-actual-mixed-robert-spectrum.md). Use its principal ideal. This inverse transform is integral even before reduction.
* For $p\equiv1\bmod360$ take the zeroth Fitting ideal of the dual of the usual $p^a$-Selmer group in layer $F_n$ of [the wild growth theorem](../notes/2026-12-12-the-exact-usual-primary-growth-from-the-second-wild-layer-and-elementary-primitive-norm-kernels.md), with the one-slot rotation action. Either inverse action convention works.

**Theorem.** There exists $Y\in I$ with $(Y^2)=J$. For **every** such $Y$,
$$
                 \min\{a,v_p([g-1]_{\rm lin}Y)\}=\min(a,t),           \tag{3}
$$
where the linear coefficient is computed in $T=g-1$ modulo $T^2$. In particular the following test involves only the ideal, with no chosen square root or trivialization:
$$
           t<a
          \quad\Longleftrightarrow\quad
                \nexists\,Y\in I^2\text{ with }(Y^2)=J.              \tag{4}
$$
One may always use $n=a+1$. Thus a test at modulus $p^a$ detects $t<a$ even in the range $a/2\le t<a$, where the quadratic Taylor coefficient of the square vanishes modulo $p^a$. There is no increase in the coefficient modulus. Some successful test is equivalent to finiteness of the entire usual primary by [the ordinary physical comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md).

## A finite square lemma

Let $\mathcal O$ be a complete unramified discrete valuation ring over $\mathbf Z_p$ with odd $p$. Let $H\in T\mathcal O[[T]]$ have finite residual order $\lambda\ge1$, satisfying (1). Put $\omega_n=(1+T)^{p^n}-1$. Suppose $V\in T\mathcal O[[T]]$ and
$$
                         V^2-H^2\in(p^a,\omega_n).
$$
There is a single sign with $V'(0)\equiv\pm H'(0)\bmod p^a$. In fact this sign works for a range of coefficients as shown by the proof.

For $r=1/\lambda$ write $w_r(\sum f_j T^j)=\min_j(v_p f_j+jr)$. This is a multiplicative valuation on nonzero integral series (scale the variable in a ramified extension and use the Gauss norm), with $w_r(0)=\infty$. We have $w_r(H)=1$. Since $a\le n$ one can replace $\omega_n$ in the ideal by $\omega_n-p^nT$. This new relation starts in degree two. In a representation
$$
              V^2-H^2=p^a E+(\omega_n-p^nT)Q
$$
both terms thus start in degree at least two, since $V,H$ have zero mass. The first term has weight at least $a+2r$. We claim that the second term has weight **strictly greater than $a+r$**. For $2\le j\le p^n$ its relation coefficient has weight at least
$$
                  n-\lfloor\log_p j\rfloor+jr.
$$
If $\lfloor\log_p j\rfloor\le b$, this is at least $a+2r$. Otherwise write $\lfloor\log_p j\rfloor=b+d$, $d\ge1$. By (1),
$$
                      j-1\ \ge\ p^{b+d}-1\ >\ d\lambda
$$
(the geometric sum gives $p^{b+d}-1\ge d(p^{b+1}-1)$). This gives the strict bound also for these terms. Hence $w_r((V-H)(V+H))>a+r$. At least one of $V-H,V+H$ has weight at most $1$, since their difference is $2H$. The other has weight $>a-1+r$. For its $k$-th coefficient the valuation is $>a-1-(k-1)/\lambda$. At $k=1$ integrality of the valuation gives the full $a$ digits. The same argument for zero product uses the exact sign in the integral domain.

Now suppose just that the two squares generate the same ideal in $\mathcal O[[T]]/(p^a,\omega_n)$. This quotient is local, so the generators differ by a unit: for a nonzero generator use the two mutual multiples and the fact that one minus an element of the maximal ideal is invertible. If both vanish choose the unit one. Lift the unit to a series and take its square root after at most an unramified quadratic extension (or an unramified residue extension adjoining the square root of its residue). Hensel lifting is valid since two is a unit. Absorb this factor into $H$ before applying the lemma. Its residual order is unchanged, and its linear coefficient changes only by a scalar unit. The conclusion about truncated valuations therefore holds for equality of ideals. Zero-augmentation roots in the finite ring always have lifts of mass exactly zero. Also $I/I^2\simeq\mathcal O/p^a$, since $p^n$ is zero there. This proves (3)–(4) for a square ideal with the indicated lift.

## The two genuine square ideals

Put $H_n=\alpha T_n-\mathcal V T_{n-1}$ as in [the entire physical correlation](../notes/2026-12-12-a-single-rational-scale-for-the-entire-physical-cross-correlation-and-its-exact-opposite-content.md), with $\mathcal V$ summing all lifts. Its stabilized measure is $\mathscr T$, with $H_n=\alpha^{n+2}\mathscr T|_n$. At a character of order $p^i$ this is $\alpha^{n+2-h}T_i(\eta)$ by primitive evaluation. Thus the array in (2) is exactly $H_n^2$, integral over $\mathcal O_K$, and has an actual root of mass zero. At the marked completion a lift is $\alpha^{n+2}\mathscr T$, of residual order $\lambda$ and first coefficient valuation $t$ by the physical comparison.

In the second case let $M$ be the minimal alternating matrix over $\Lambda=\mathbf Z_p[[T]]$ and $X=\operatorname{coker}M$ from [the integral axis comparison](../notes/2026-12-12-successive-exact-minima-of-divided-inert-katz-degrees-recover-the-original-residual-anticyclotomic-module.md). The cited wild growth theorem (5) identifies the dual at the permutation level with $X/\omega_n X$. There is no $p$-torsion in $A(F_n)$, by the residual absence of invariants in that theorem. The $p^a$-Selmer group therefore equals the $p^a$-torsion of the discrete $p^\infty$-Selmer group: use the global Kummer sequence and the inverse image of the local point condition under the coefficient inclusion, equivalently the kernel of the map to local Weil–Châtelet groups. Thus the desired Fitting ideal is generated by $\det M$ on reduction, and the Pfaffian gives a root in $I$ since the base points have rank two. The integral determinant comparison for the empty tame support and [the ordinary convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) imply that $(\operatorname{Pf}M)^2$ and $U_A^2$ differ by a unit after unramified extension and compatible generator choice. This gives residual order $\lambda$ and first coefficient valuation $t$ for the Pfaffian (take a square root of the unit as above). Inverting the variable or an invertible generator change preserves both. The finite lemma applies.

## Rigidity of exact integral spectral roots

There is a stronger global uniqueness for (2). Over $\mathcal O_K[G_n]$ the only integral square roots of (2) are $\pm H_n$, allowing them to coincide at zero. In particular let $B$ denote the integral array specified by (2). The arithmetic of its centered square primitive is
$$
 \exists\,W\in\mathcal O_K[G_n],\quad
       \operatorname{aug}W=0,\qquad (g-1)^2 W^2=B
                      \quad\Longleftrightarrow\quad n\le t .         \tag{5}
$$
When it exists such a $W$ is unique up to sign.

Indeed, work first over $\mathbf Z_p$ in the marked slot. A square root $D$ of $H_n^2$ has mass zero, and at every active primitive layer it is either $H_n$ or $-H_n$, with one sign throughout that orbit by cyclotomic irreducibility. These layers form a final interval, starting at $1$ or $2$. On every such orbit of order $p^j$, (1) with the sharper degree bounds above gives
$$
                 v_p(H_n(\eta))=\lambda/\varphi(p^j)<1.
$$
This uses the bounded series lift with residual order $\lambda<\varphi(p^j)$, so the first residual term strictly dominates at the primitive argument. Project both roots to level $j$ and subtract with the sign chosen at that level. The difference vanishes on the primitive orbit of level $j$, hence is a multiple of $\Phi_{p^j}(g)$ in the integral cyclic group ring, by monic division. Projection to level $j-1$ therefore makes it a multiple of $p$. If $j-1$ is active, a sign change would make the difference at such a character twice a value of valuation less than one. This is impossible. Inactive orbits have both values zero. Character inversion now proves the assertion, which descends from the marked slot by injectivity.

For (5), an integral solution would give the integral root $(g-1)W$. The unique centered solution to $(g-1)W=H_n$ over $K$ is integral if and only if the linear moment of $H_n$ is a multiple of $p^n$ in $\mathcal O_K$: subtract the mean from any integral first primitive and use its augmentation modulo $p^n$. At $(\pi)$ this truncated moment has valuation $\min(n,t)$ by stabilization. At $(\bar\pi)$ it always vanishes modulo the required power, by (1) and (3) of the physical correlation calculation. No other primes divide the order. This proves (5). In particular independent sign choices on the different primitive spectra cannot remove the obstruction. The outstanding question is to force failure of (5), or equivalently a successful test (4) at some precision, for infinitely many distinct study primes.
