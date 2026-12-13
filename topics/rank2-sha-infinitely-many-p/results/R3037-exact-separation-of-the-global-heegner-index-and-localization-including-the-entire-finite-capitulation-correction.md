# R3037 — Exact separation of the global Heegner index and localization, including the entire finite capitulation correction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-separation-of-the-global-heegner-index-and-localization-including-the-entire-finite-capitulation-correction.md)。以下保留全部证明正文。

# Exact separation of the global Heegner index and localization, including the entire finite capitulation correction

Use the integral point pair $z_{B,b},z_{C,b}$ over $\mathbf Z_p$ of the [global primitivity theorem](../notes/2026-12-13-no-global-denominators-for-the-normalized-heegner-tensors-and-an-integral-trace-compatible-pair-over-the-original-coefficient-integers.md). Let $\Lambda=\mathbf Z_p[[s-1]]$, $T=s/\gamma-1$ with $\gamma=1+p$, $n_b=p^{b-1}$, $w_b=s^{n_b}-1$, $R_b=\Lambda/(w_b)$. The subscript $b$ on an element or ideal means its image in $R_b$. Put $V=U_A/U_C$ in the $T$-coordinate. Identify the full local group with $R_b$ using the reference generator. Denote by $I_b\subset R_b$ the image of the entire integral Mordell–Weil group $M_b=M_{B,b}$, so that $z_{B,b}$ has coordinate $V_b$. The coordinate is injective by that theorem, and $V_b$ is invertible after inverting $p$.

There is a factorization and an ideal, determined up to units,
$$
          V=g h,\qquad T\mid g,\qquad
          g\in J\subset\Lambda,\qquad C_*=\Lambda/J\text{ finite}.        \tag{1}
$$
For an ideal $U\subset R_b$ of finite index put
$$
           U^\#=\{x\in R_b[1/p]: xU\subset R_b\}.
$$
One has simultaneously
$$
 \begin{aligned}
       \varprojlim_{\rm Tr} M_b&=(g)\subset\Lambda,\\
                   I_b&=g_b(J_b)^\#,\\
       (M_b/R_b z_{B,b})^\vee&\simeq R_b/h_b J_b,\\
       \ker\big(\Sha_b\to\Sha_\infty\big)^\vee
                        &\simeq C_*[w_b].
 \end{aligned}                                                        \tag{2}
$$
Here $\Sha_b$ is the **whole** usual coefficient-primary group of the tame holomorphic character over $K_{b-1}$, and the target is the direct limit under restriction. We let $s$ act on duals by precomposition with $s$, to avoid an inversion on the right sides. In particular, for $b$ sufficiently large the entire capitulation kernel has fixed dual $C_*$. Writing $\ell$ for $\mathbf Z_p$-length one obtains the two exact indices
$$
 \begin{aligned}
 \ell(M_b/R_b z_{B,b})&=\ell(R_b/h_bR_b)+\ell(C_*/w_b C_*),\\
 \ell(R_b/I_b)&=\ell(R_b/g_bR_b)-\ell(C_*/w_b C_*).
 \end{aligned}                                                        \tag{3}
$$
For the residual wild orbit of the target the eventual deficit of the [inert-prime theorem](../notes/2026-12-13-one-inert-rational-prime-preserves-the-entire-residual-wild-orbit-of-each-original-heegner-row-at-all-deep-levels.md) is
$$
                       d_B=\lambda(h)+\dim_{\mathbf F_p} C_*/pC_* .     \tag{4}
$$
There is no such correction for the reference, which has deficit zero. The linear growth rates in (3) are $\lambda(h)$ and $\lambda(g)$, respectively. Their sum is the full unary angular degree.

## The ideal of evaluations on the specified points

Under the reference coordinates, trace induces the ordinary projections $R_b\to R_i$ for $i<b$. Restriction from $i$ up to $b$ sends $x$ to $N_{b/i}\tilde x$, where $\tilde x$ is any lift and $N_{b/i}=w_b/w_i$. This follows from the reference trace identity and restriction of trace being the norm operator. Restriction of the global point lattices is saturated at $p$: the residual points inject into cohomology by Kummer and restriction there is injective by absence of residual invariants over the upper layer, as in the global primitivity theorem. Thus restriction of integral dual functionals from $M_b$ to $M_i$ is surjective.

The coefficient of the identity gives a perfect associative pairing on $R_b$ by multiplication. The integral linear dual of $I_b$ is therefore $I_b^\#$: requiring the identity coefficient of $xI_b$ integral also tests every other coefficient, by group stability. In particular $(I_b^\#)^\#=I_b$. Under this description restriction of functionals is the natural projection of rational group rings, since extracting the identity coefficient after multiplying by $N_{b/i}$ sums just the coefficients projecting to the identity. Multiplying dual coordinates by $V_b$ embeds the dual as the ideal
$$
                     W_b=V_b I_b^\#\subset R_b.
$$
It lies in $R_b$ because $V_b\in I_b$, and contains $V_bR_b$. Its projections onto $W_i$ are surjective. Thus $W=\varprojlim W_b$ is an ideal of $\Lambda$ containing $V$, projecting onto each $W_b$ exactly. Equivalently its coefficients are obtained by evaluating compatible functionals on the full orbit of the global Heegner vector. This embedding rules out any invisible torsion summand in the point dual.

Take $h$ a greatest common divisor of the elements of $W$ in the regular factorial ring $\Lambda$. Then $J=W/h$ has no height-one divisor, hence finite colength, and $g=V/h$ belongs to $J$. Both factors have content zero since $V$ does, and both specialize to non-zero-divisors at every layer. The double-dual calculation gives $I_b=g_b J_b^\#$ as claimed, and dualizing the inclusion of the orbit gives $R_b/h_bJ_b$.

To identify the trace limit, suppose $x\in\Lambda$ has $x_b\in I_b$ for all $b$. For each $j\in J$ this gives $xj\in g\Lambda+w_b\Lambda$ for all $b$, whence $xj\in g\Lambda$ by separatedness, since $w_b$ tends to zero in the maximal-ideal topology. No prime divisor of $g$ divides all of $J$, so $g\mid x$. Conversely $g_b R_b\subset I_b$ for every $b$. This proves the first assertion of (2). The [linear local divisibility law for every global point](../notes/2026-12-13-the-entire-inverse-weight-kernel-in-usual-sha-and-a-linear-local-divisibility-law-for-every-global-point.md) forces all these trace-compatible coordinates to vanish at $s=\gamma$. Applying it to $g$ gives $T\mid g$.

## The whole capitulation kernel

Put $P_b=M_b\otimes\mathbf Q_p/\mathbf Z_p$ and take $P_\infty$ to be their increasing union. By the [exact Selmer control for this character](../notes/2026-12-13-the-entire-infinite-layer-usual-sha-at-inverse-weight-has-the-original-excess-corank-and-bounded-capitulation.md) the full discrete Selmer group at level $b$ is the $w_b$-kernel at infinity. Passing to the point quotient gives
$$
                \ker(\Sha_b\to\Sha_\infty)=P_\infty[w_b]/P_b .
$$
The dual of $P_\infty$ identifies with $W=hJ$ by the preceding construction. The dual of $P_b$ is $W_b=h_b J_b$. Therefore the dual of the kernel is the kernel of $J/w_b J\to J_b$, after canceling $h$ and $h_b$. The exact sequence of multiplication by $w_b$ on $0\to J\to\Lambda\to C_*\to0$ gives exactly $C_*[w_b]$. Since $C_*$ is finite, all sufficiently large $w_b$ annihilate it.

## Integral and residual indices

The inclusion $h_bJ_b\subset h_bR_b$ has quotient $R_b/J_b=C_*/w_b C_*$. This proves the first line of (3); subtract it from the total length $\ell(R_b/V_bR_b)$ to prove the second. For either $f=g,h$, the first term $\ell(R_b/f_bR_b)$ grows by exactly $\lambda(f)$ per step for sufficiently large $b$. Indeed in $\Lambda/(f)$ free of rank $\lambda(f)$ the element $s-1$ reduces to a nilpotent of index at most that rank. For $\varphi(p^{b-1})>\lambda(f)$ the Eisenstein polynomial $\Phi_{p^{b-1}}(1+(s-1))$ is $p$ times a unit there, so replacing $w_{b-1}$ by $w_b$ has the asserted cost. A unit factor has zero cost at every level.

For the residual statement, the codimension of the orbit in $M_b/p$ equals the minimal number of $\mathbf Z_p$ generators of its finite quotient, unchanged under duality. With $Y=s-1$, write $\bar J=(Y^c)$ in $\Lambda/p\Lambda$; then $c=\dim C_*/pC_*$. Reducing the explicit quotient in (2) gives
$$
                 \mathbf F_p[Y]/(Y^{\min(n_b,\lambda(h)+c)}).
$$
This proves (4), in fact with the truncation at every layer. The [integral change of generators](../notes/2026-12-13-no-global-denominators-for-the-normalized-heegner-tensors-and-an-integral-trace-compatible-pair-over-the-original-coefficient-integers.md) preserves this orbit calculation for the original normalized tensors. Since $g\in J$ one has $c\le\lambda(g)$. Thus the global residual deficit can reach the full local one only if $c=\lambda(g)$.

In particular the original finiteness test splits into two simultaneous conditions $T\nmid h$ and $T^2\nmid g$. The first concerns the index of the designated global point in the trace module. The second concerns localization of a generator of that entire module. The finite capitulation correction influences the residual dimension and the finite indices but cannot supply either height-one factor. Their simultaneous nonvanishing at infinitely many study primes remains open.
