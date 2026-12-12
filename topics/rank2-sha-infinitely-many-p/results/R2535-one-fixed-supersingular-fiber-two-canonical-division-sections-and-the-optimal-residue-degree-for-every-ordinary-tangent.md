# R2535 — One fixed supersingular fiber, two canonical division sections and the optimal residue degree for every ordinary tangent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-supersingular-fiber-two-canonical-division-sections-and-the-optimal-residue-degree-for-every-ordinary-tangent.md)。以下保留全部证明正文。

# One fixed supersingular fiber, two canonical division sections and the optimal residue degree for every ordinary tangent

Take the fixed field $F$ and the same original CM point maps to $E_1:y^2=x^3+1$ as in the [two-residue-map reading](../notes/2026-12-12-two-residue-maps-at-one-fixed-good-prime-read-every-original-ordinary-derivative-and-its-mixed-height.md). Fix one good rational prime $q>3$ inert in $K=\mathbf Q(\sqrt{-3})$, away from the original level, and one place of $F$ above it with residual field $k_0=\mathbf F_{q^{2f}}$; its residue degree is even since $K\subset F$. Put $m=(-q)^f$. Let $L$ be the compositum over $F$ of the fields of the complete primitive marked quasi-canonical CM orbits of every depth at all sufficiently large strong ordinary study primes $r$. Then two fixed prolongations $i,j$ of the chosen $q$-place have the following properties.

* All original CM orbits in the fixed fine modular curve reduce to its fixed finite set $X(k_0)$, and all their actual elliptic images reduce in $E_1(k_0)=E_1[|m-1|]$.
* On the entire group $E_1(L)$ each of $i,j$ supplies canonical compatible division sections for every integer prime to $q(m-1)$. Their difference is one homomorphism into the corresponding product of Tate modules. Applied to the true angular point sums, its $\alpha$-coordinate reads $D_r=I_C'(0)/I_V(0)$ for every sufficiently large strong $r=\alpha\rho$, at every precision.
* At precision $r^N$ the common residue field required for the full geometric angular and mixed-height readings has **exact degree**
$$
                          [k_N:k_0]=\operatorname{ord}_{r^N}(m)
                                           \ \mid\ (r-1)r^{N-1}.         \tag{1}
$$
The angular reference alone forces this lower bound. The same fixed two relative Frobenii multiply the angular translations by the single integer $m-1$, with no nilpotent correction, and the mixed torus translations by $m^2-1$.

## The genuine orbits and two unique global sections

The trace of $E_1$ at $q$ is zero: cubing permutes $\mathbf F_q$, so the affine point count is $q$, and adding the origin gives $q+1$. The characteristic polynomial of $q$-Frobenius is $Z^2+q$, hence its square is the actual endomorphism $[-q]$. Arithmetic Frobenius $g$ at the chosen place therefore acts by the rational integer $m$ on the complete prime-to-$q$ elliptic torsion, via good reduction. At every strong $r$, the two CM characters at $g$ both equal $m$. Their ratio $\vartheta$ is one. By the [field of the complete marked orbit](../notes/2026-12-11-the-original-ordinary-tangent-in-the-fixed-companion-tate-line-of-a-global-system-of-quasi-canonical-points.md), which is cut out by $\vartheta\bmod r^a$ at conductor $r^a$, the original place splits completely in every orbit field over $F$. These fields are unramified there and the same is true in finite subfields of their compositum. This gives the first assertion, on the actual marked points before any sums or projections; the formula for $E_1(k_0)$ follows from Frobenius $[m]$.

Choose the product $h\in G_{F^{\mathrm{ab}}}$ of the pure study-prime components of the local readers, using $T_{r,q}=(1,1+rq)$ for the mixed toric probe. The proof of the two-residue-map result uses $q$ for this probe to make all the divisions unramified at its place; the local construction and convergence of the product do not need $q$ to split in $F$. Use $j=i\circ h$, $g_i=g$, $g_j=h^{-1}gh$. Both residue maps agree on $F^{\mathrm{ab}}$. In particular $h$ fixes every point of $E_1(L)$ and the prime-to-$q$ elliptic torsion. The two Frobenii fix the points of $E_1(L)$ and both act by $m$ on this torsion.

For every $P\in E_1(L)$ and every positive $n$ prime to $q(m-1)$, let $s_{i,n}(P)$ be the unique $g_i$-fixed point of its global division torsor $[n]^{-1}P$ in $E_1(\overline F)$. Indeed translating any lift by $t\in E_1[n]$ changes its Frobenius difference by $(m-1)t$, an automorphism of $E_1[n]$. Good reduction and the étaleness of prime-to-$q$ division above the integral point over its unramified orbit field imply that inertia fixes the entire torsor. Thus the choice only requires the place $i$. Define $s_{j,n}$ using $g_j$. Uniqueness proves additivity and gives $[d]s_{i,nd}=s_{i,n}$, and similarly for $j$. The root at its own place reduces to the unique $k_0$-rational division of the reduced point; this is just $[n^{-1}\bmod |m-1|]\bar P$ in $E_1(k_0)$.

Since $s_{j,n}=h^{-1}s_{i,n}$, the difference $s_{i,n}(P)-s_{j,n}(P)$ equals $\kappa_P(h)\bmod n$: on this torsor $h$ is a translation, fixing all $n$-torsion. Taking all prime-power depths therefore gives a single homomorphism
$$
       E_1(L)\ \longrightarrow\ \prod_{\ell\nmid q(m-1)}T_\ell E_1
$$
associated to the two places. One can equivalently use $[\alpha^N]$ on its split CM component by the same unique-root argument, or apply $[\rho^N]$ to the difference for $n=r^N$. This is a map on the fixed actual Mordell–Weil group over the entire orbit compositum.

For the original numerator or reference let $d_N$ be this $\alpha$-division difference followed by reduction at $i$ on torsion. Extend linearly with coefficients reduced modulo $\alpha^N$ on the original orbit points. Use the stabilized $Y_{S,N+1}$, inverse principal labels $a_\delta^{-1}$ and $\ell(a)=\log(a^{r-1})/\log(1+r)$ of the two-residue-map result. Then in $E_1[\alpha^N]$ the sums
$$
 \sum_\delta a_\delta^{-1}d_N(\delta Y_{V,N+1}),\qquad
 -\sum_\delta\ell(a_\delta)a_\delta^{-1}d_N(\delta Y_{C,N+1})
$$
are a generator and its $[D_r]$-multiple respectively. In particular this signed comparison uses the canonical divisions for the two specified places on one fixed group. Only the embedded CM operands and the angular coefficient weights change with $r,N$.

## The least residue field and the mixed point

Every $\alpha^N$-division of any $k_0$-rational elliptic orbit point is the sum of its rational canonical division and an $\alpha^N$-torsion point. Frobenius on all such torsion is $m$. Consequently the field in (1) suffices for all individual divisions and for all their weighted differences. Conversely the reference difference has exact order $r^N$ in this line. Its Frobenius orbit has length exactly $\operatorname{ord}_{r^N}(m)$. Thus even the displayed pair of outputs requires an extension of that degree over $k_0$.

Take now the fixed semiabelian $J$ and point $\Gamma$ giving $s_r=L(\log_r\Gamma)/\log_r(1+r)$, and keep the explicit probe $T_{r,q}$. Both reduce at the chosen $q$-place. On $J[\rho^N]$ the two diagonal blocks of Frobenius are $m^2$ on the toric line and $m$ on both elliptic Tate lines. The latter conclusion uses the fixed old isomorphism or prime-to-$r$ isogeny to $E_1$ over $F$. Outside the fixed divisors of $q(m^2-1)$, the gap $m^2-m$ is a unit, so this triangular operator splits integrally into its two scalar eigenspaces: subtract the off-diagonal block divided by the gap by a change of splitting. Neither eigenvalue is one modulo $r$. It follows both that every $\rho^N$-division torsor of either reduced point has a unique $k_0$-rational root and that all its other roots are rational over the field in (1). The relative division difference for $\Gamma$ is $[s_{r,q}]$ times the one for $T_{r,q}$, which has exact order $r^N$, with
$$
       s_r=\frac{\log_r(1+rq)}{\log_r(1+r)}s_{r,q}.
$$
This is the same local reading on $h$ as before, whose torus target is rational over the common field. Thus adding the mixed-height scale has no further residue-degree cost.

Finally for the relative element $g_jg_i^{-1}$ the angular action of $g_i$ on the full first-order coefficient is $\Psi_\rho(g_i)(1-\ell(\vartheta(g_i))\epsilon)=m$. Conjugation multiplies the translation on $h$ by $m-1$ for both original sections. The toric multiplier is $q^{2f}-1=m^2-1$ for both mixed readings. Both integers are independent of the study prime. The finiteness of the set $X(k_0)$ of underlying reductions does not determine the difference of the two global division sections on a point: each reduces canonically at its own absolute place, and comparing them uses their common algebraic division torsor. The required infinitude of nonzero values of $D_r$ remains open.
