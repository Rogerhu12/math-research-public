# R29 supplement — Canonical mixed heights on the four original toric points

**Status: proved, intermediate result.** This is an exact, order-preserving height reading of the original coordinates. It supplies no independent low-degree nonvanishing.

In each R14/R17 row $d=137,219$, use its actual split auxiliary norm and its odd-primary cyclic ratio group $P_d$. The two norms may coincide. Write $Y_{F,d},Y_{G,d}$ for the numerator and reference after the full kernel trace and R5 transport to $E_{5d}$. Modulo torsion they satisfy $Y_{F,d}=J_dY_{G,d}$, $J_d\in\mathbf Q(i)[P_d]$, integral at both split study places by R17.

For the fixed original complex embedding use the principal polarization and the canonical real Néron–Tate pairing. Set

$$
 h(U,V)=\langle U,V\rangle-i\langle U,[i]V\rangle,\qquad
 H_{X,Y,d}=\sum_{g\in P_d}h(Y_{X,d},gY_{Y,d})[g]^{-1}.
$$

Then $h$ is Hermitian, linear in the second entry, positive definite on the real Mordell–Weil span with its complex structure, and invariant under Galois over $\mathbf Q(i)$. For $B=\sum b_g[g]$, let $B^*=\sum\bar b_g[g]^{-1}$. Reindexing in the actual groups gives

$$
 H_{G,F,d}=J_d H_{G,G,d},\quad
 H_{F,G,d}=J_d^* H_{G,G,d},\quad
 H_{F,F,d}=J_d^*J_d H_{G,G,d}. \tag{1}
$$

Indeed replacing $gk$ by $u$ in the second argument changes $[g]^{-1}$ into $[u]^{-1}[k]$; use $k^{-1}g$ and conjugate the scalar for the first argument.

Every finite character value of $H_{G,G,d}$ is strictly positive. It equals $|P_d|h(e_\gamma Y_{G,d},e_\gamma Y_{G,d})$, for $e_\gamma=|P_d|^{-1}\sum_g\gamma(g)^{-1}[g]$ used only over $\mathbf C$. Each projected point is nonzero since the reference orbit is a true free basis. Thus the canonical complex quotient exists and equals

$$
 \frac{H_{F,G,137}\boxtimes H_{G,F,219}}
 {H_{G,G,137}\boxtimes H_{G,G,219}}
 =J_{137}^*\boxtimes J_{219}. \tag{2}
$$

Formula (2) uses the operator coordinates of $Y_F=JY_G$. The actual R14 toric resolvents instead carry $J_d^\#$, since their coefficients are $\log(\sigma^jY_x)$ at $[\sigma^j]$. Applying group inversion to both variables of (2) gives $(J_{137}^\#)^*\boxtimes J_{219}^\#$, the conjugated first and direct second reading in that Fourier convention. Integrality follows by identifying the complex height quotient with the already-defined operators and applying R17. No real height is reduced and no $p$-adic regulator is inverted. Replacing both mixed numerator heights by diagonal numerator heights instead gives $(J_{137}^*J_{137})\boxtimes(J_{219}^*J_{219})$, doubling each augmentation order. Ordinary cross-heights between the two different rows over their old common isomorphism field vanish: their quadratic twist characters differ by $\chi_{30003}$, and an old Galois element fixing the odd-primary ratio fields negates just one entry. Formula (2) uses within-row mixed heights.

On the strong R16 family $\bar J_d\in I_d^2$ unconditionally, and badness of the original usual primary gives $\bar J_d\in I_d^3$. Both hold at both study places; conjugate inversion preserves the bounds. Thus (2) lies after reduction in $I_{137}^2 I_{219}^2$, and under simultaneous badness in $I_{137}^3 I_{219}^3$. For one common auxiliary group, the half-sum/half-difference change of the two labels is an automorphism of $P^2$. Its graded linear term is invertible for odd $p$, so a nonzero quartic leading form would survive this relabelling.

For each row, the diagonal-height ratio in (1) evaluated at the inverse character is $|J_d^\#(\gamma)|^2$. R29 identifies it with

$$
 \frac{1}{b|c_d|^2}
 \frac{L_I(1/2,\rho\chi_d\gamma)}
 {L_I(1/2,\rho\chi_b\gamma)}.
$$

The denominator is nonzero by R29. The trivial character gives zero. This equality uses the same four points and their two actual principal polarizations. The height identifications supply no independent nonvanishing of a low augmentation coefficient.

## Sources

- [R67 common-conductor-800 supplement](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md).
- [R14](R14-paired-split-auxiliaries-and-linear-heegner-elements.md).
- [R17 true reference basis](R17-supplement-the-actual-reference-orbit-is-an-integral-basis.md) and [usual companion control](R17-supplement-usual-selmer-control-and-zero-companion-sha-in-the-actual-ray.md).
- [R29, undepleted Robert square and primitive central ratio](R29-the-undepleted-central-robert-grid-and-the-true-point-coordinate.md).
