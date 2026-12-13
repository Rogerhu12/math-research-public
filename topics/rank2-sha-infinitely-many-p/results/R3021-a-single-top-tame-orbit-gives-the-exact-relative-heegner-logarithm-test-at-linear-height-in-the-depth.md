# R3021 — A single top tame orbit gives the exact relative Heegner logarithm test at linear height in the depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-top-tame-orbit-gives-the-exact-relative-heegner-logarithm-test-at-linear-height-in-the-depth.md)。以下保留全部证明正文。

# A single top tame orbit gives the exact relative Heegner logarithm test at linear height in the depth

Work with $p,\gamma=1+p$ on the strong old split ray, $D=B,C$ the original Artin and Eisenstein tests, $R_b=O[\Gamma_{b-1}]$ over the completed unramified integers, and $s$ the shift by $\gamma$ on wild labels. Put $T_b=s/\gamma-1$ and $n=p^{b-1}$. In the [two-orbit logarithm comparison](../notes/2026-12-13-global-heegner-logarithm-generators-of-the-original-ordinary-division-lattices-using-two-tame-orbits-per-conductor.md) the comparison to the particular formal lattice used a separate primitive projection at each conductor. For the relative test we can retain just the **top** wild level with all its imprimitive characters and make no division or multiplication of global points by any depth-dependent scalar.

For each $D$ let $j_D$ on the fixed ordinary weight-two quotient $A_{D,p}^+$ be the cusp-based map with eigen-differential $\eta_D$. Retain all $m_D$ old markings, with the frame $D_{r,b}$ matching the canonical quotient at each step as in the [individual logarithm trace](../notes/2026-12-13-the-tame-normalized-trace-of-every-individual-deep-ordinary-heegner-logarithm-and-its-exact-linear-growth-rate.md). With $\omega$ Teichmüller, $\kappa_r=c_r\langle d_r\rangle^{1/2}$, use the unscaled logarithms
$$
   L_{D,b}(x)=\sum_r\kappa_r\omega(d_r)
       \sum_{t\in\mu_{p-1}}\omega^{-1}(t)
      \log_{\eta_D}j_D\big(n(d_r^{-1}t x/p^b)D_{r,b}\big).
                                                                         \tag{1}
$$
The additive translation in (1) uses the same old congruent lift. The notation $n(\cdot)$ for this translation is separate from the group order $n$. Write $L_{D,b}=L_{D,b}(1)$. Each $L_{D,b}$ is the logarithm in a **fixed differential** of a single nontorsion algebraic point $\mathscr Q_{D,b}$ on $(A_{D,p}^+)^{m_D}$, with
$$
                  \widehat h(\mathscr Q_{D,b})
                         \ll_{D,p} 1+b\log p .                         \tag{2}
$$
In the actual wild Galois orbit of (1),
$$
       T_b R_b L_{C,b}/
             \big(T_b^2 R_b L_{C,b}+R_b L_{B,b}\big)
                \simeq O/p^{\min(b,t_p)}O,\qquad
                      t_p=v_p((U_A/U_C)'(0)).                          \tag{3}
$$
In particular $L_{B,b}\notin T_b^2 R_b L_{C,b}$ for some $b$ is equivalent to finiteness of the whole usual primary of the coefficient-225 curve. The paired relative index in (3) does not require identifying either individual orbit lattice with the one from the connected formal group.

## All character orders without a primitive projection

At a character $\chi$ of order $p^{i-1}$, $1\le i\le b$, the transform with weight $\chi(x)^{-1}$ is
$$
 \widehat L_{D,b}(\chi)=
   \alpha_D^{b-i}(\omega\chi^2)(\bar\pi)^{i-1}
        G_{i,\chi}\,
        J_D(\gamma^{-1}\chi(\gamma)-1,\chi(\gamma)-1).                  \tag{4}
$$
Indeed (1) is $\alpha_D^{b-1}$ times the tame normalized trace orbit of the individual logarithm calculation. There, summing over the lifts to the exact conductor cancels all intermediate $U_p$ factors after normalization. The remaining formula at $i$ is (3) of that calculation. The identical Gauss and trace calculation applies to the reference by removing the old cubic factor, as in the two-orbit comparison. Reversing the diamond convention inverts the common diamond in (4). On this ray $\alpha_B=\alpha_C=\bar\pi/\omega(\bar\pi)$ by the [fixed global points calculation](../notes/2026-12-13-single-global-points-with-no-growing-external-denominator-for-the-two-ordinary-division-logarithm-lattices.md). In particular every scalar before $J_D$ is literally identical for the two rows at every conductor, including $i=1$.

To verify the orbit action on numeric logarithms, put $\zeta_i$ equal to the additive root used in (4), $e$ the tame $\omega$-projector, and $W_D(Z)=J_D(\gamma^{-1}(1+Z)-1,Z)$. On the cyclic orbit of $e\zeta_i$ under the cyclotomic action $s$, the transform equals $G_{i,\chi}/(p-1)$ on the exact-order characters of that level and zero on the lower ones. When lifted by repetition to level $b$ the transform gains $p^{b-i}$. The remaining diamond in (4) is a tame scalar times a character evaluation of a single group translate on that layer. Therefore Fourier inversion realizes (1) by summing the orbits of $e\zeta_i$ acted on by these translates, the scalars $(p-1)p^{i-b}\alpha_D^{b-i}\omega(\bar\pi)^{i-1}$ and the unramified operator $W_D(s-1)$. This proves $s L_{D,b}(x)=L_{D,b}(\gamma x)$ with the coefficient ring fixed. It avoids treating each Fourier character value as itself fixed by the cyclotomic Galois action.

The unit reference and nonzero Gauss factors show that $L_{C,b}$ generates a free orbit lattice over $R_b$. By the [two-weight identity](../notes/2026-12-13-the-unit-eisenstein-factor-removes-the-entire-opposite-weight-and-gives-the-same-valuation-for-every-primitive-cm-point-logarithm.md) and [signed physical comparison](../notes/2026-12-13-one-fixed-signed-hermite-sequence-approximates-the-genuine-inverse-heegner-point-quotient-at-arbitrarily-many-primes.md),
$$
           L_{B,b}=\varepsilon_p a\,(U_A/U_C)(T_b)L_{C,b}
$$
with $a$ a fixed algebraic unit at the retained places. This follows first on each character in (4), then on the orbit. The series is integral and vanishes at zero. Since multiplication by $T_b$ is injective in $R_b$ and $R_b/T_bR_b=O/(\gamma^n-1)=O/p^b O$, taking the relative quotient gives (3). The two logarithms are nonzero by the unit reference and actual inverse-weight nonvanishing already at the tame character.

## One point of low height for the relative lattice

For each $r$ sum the $p-1$ actual points in (1) at $x=1$ after applying diamonds for the multipliers $\omega(d_r/t)$. These are available by the full $p$-diamond character on this ordinary quotient as verified in the fixed global points calculation. These sums are the $m_D$ coordinates of $\mathscr Q_{D,b}$. Take the sum of the differentials $\kappa_r\eta_D$ over the coordinates. This gives (1) in the logarithm and proves nontorsion. In particular no powers of $\pi$ are needed among the coefficients of the points, and the frame changes do not change the old underlying curves.

The translated source has degree at most $p^{2b}$ from the fixed CM base at each old marking, by clearing the denominator of its translation matrix. The isogeny height inequality and fixed modular-curve comparison used for the global points therefore give an upper bound $O_{D,p}(1+b\log p)$ for the canonical height of each translated image, also after any of the finitely many diamonds. The number of summands at fixed $p$ is independent of $b$, giving (2) by the triangle inequality for the square root of the height. This improves the dependence on depth for the relative test. The constant is not claimed uniform in $p$. The construction leaves open failure of the indicated containment at infinitely many distinct primes.
