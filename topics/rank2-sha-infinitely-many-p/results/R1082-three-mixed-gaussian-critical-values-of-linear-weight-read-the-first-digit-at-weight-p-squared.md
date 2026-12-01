# Three mixed Gaussian critical values of linear weight read the first digit at weight $p^2$

**已证明。** 原权 $p^2$ 完整临界值除以 $p^2$ 的首位只需原三条权随 $p$ 线性增长的高斯临界值。极项 $B_p$ 的两处分母均保留。局部坐标变换中未知的纯 $p$ 次系数由原函数的两个已证普遍整除消去。这将算术点二阶首位接回实际的完整 $2,137$ 周期。

Use the fixed notation of [the two mixed comparisons](R1082-two-further-mixed-critical-values-from-the-full-supersingular-coleman-series.md). For $p\equiv3\bmod4$ sufficiently large put $q=p^2$, $N=q-1$, $B_p=[z^p]\zeta(z)$, $h_j=[z^{j-1}]b_0$, $K=b_1-\zeta b_0$, and $K_2=b_2-2\zeta b_1+\zeta^2 b_0$. With $dZ=dz$ and $Z=at^{-p}+O(t)$ in the same physical frame, let $A=a^{1/p}$. Then in the residue field
$$
 2\,\overline{h_q/p^2}^{\,1/p}
 = A^2\,\overline{\,[z^{3p-1}]K_2
                +2B_p[z^{2p-1}]K+B_p^2h_p\,}.                   \tag{1}
$$
By [the quadratic leading-digit identity](R1082-the-value-of-weight-p-squared-and-the-leading-digit-of-the-true-arithmetic-point-second-derivative.md), $h_q/p^2$ here may equally be replaced by $C_2/p^2$ for the exact characteristic-zero second coefficient. The three summands on the right are integral. The linked mixed-critical formulae evaluate them using $L(\bar\psi^{3p+2},3p)$, $L(\bar\psi^{2p+1},2p)$ and $L(\bar\psi^p,p)$ respectively, with their original smoothing, periods and gamma factors.

For the extra precision, let $H=(w-Z)^{1/p}$ as in that comparison. In any nonlinear mixed term of the reduced strict Lubin–Tate addition law $F(x,y)$ both exponents are divisible by $p$: the invariant differential reduces to $dw$, so both partial derivatives of $F$ equal one. The total degree has form $1+kN$ by the full $\mu_N$-action. Thus $k\equiv1\bmod p$. After the initial degree $q$ the next possible total degree is at least $1+(p+1)N$. Taking the $p$th root, the nonlinear degrees are $p$, then at least $q+p-1$. In particular there is none strictly between $p$ and $3p+1$.

The truncated logarithm coordinate $z$ agrees with $w$ through the degrees needed when comparing the addition formulae, as the first nonidentity term has degree $q$. The Laurent series $\zeta_\circ=\zeta-B_pz^p$ is integral through degree $3p+1$. Indeed $\zeta'=-x$, the underlying parameters are integral to the needed precision $<q$, and $\zeta$ has only exponents $3\bmod4$. Among the positive multiples of $p$ up to $3p+1$, only $p$ is of that congruence class. As in the proof in the linked comparison, subtract the exact chord difference from the addition formulae for $H$ and $-A\zeta_\circ$ before reducing. Through degree $3p$ their difference has no possible nonlinear addition term except in degree $p$. At degree $p$ the addition difference of a one-variable monomial itself vanishes. All additive monomials between degrees $2$ and $3p$ in this range are multiples of $z^p$, since a monomial with identically zero addition difference has degree a power of $p$. The constant, linear coefficient and principal part are already fixed by the comparison through degrees below $p$. It follows that
$$
 H=-A\overline{\zeta_\circ}+b z^p+O(z^{3p+1})
$$
for the same residue scalar $b$. The change of coordinates in a simple pole costs at most two degrees at the upper endpoint, and $q-2>3p+1$.

Apply a single absolute Cartier operation to $w^2\eta$. Its degree $3p-1$ coefficient in $w$ equals $a_{3q-2}^{1/p}$ exactly. Using $w=Z+H^p$ and the full marked identities $C(Z\eta)=A b_1dz$, $C(Z^2\eta)=(A^2 b_2+\lambda)dz$, we find
$$
 a_{3q-2}^{1/p}
 =[z^{3p-1}]\{A^2 b_2+\lambda+2AH b_1+H^2b_0\}.
$$
The constant differential disappears at this index. The error from the truncation of $H$ makes no contribution since $b_1=O(z)$ and $b_0=O(z^2)$. The terms involving $b$ are
$$
 2Ab\,\overline{[z^{2p-1}]K+B_ph_p}+ b^2\bar h_p .
$$
They vanish by [the actual finite row](R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md), the original inclusion $h_p\in p^2\mathcal O$, and $v_p(B_p)=-1$. The remaining integral expression is reduction of the right side of (1), since
$$
 [z^{3p-1}](b_2-2\zeta_\circ b_1+\zeta_\circ^2b_0)
       =[z^{3p-1}]K_2+2 B_p[z^{2p-1}]K+B_p^2h_p .
$$
In particular the first summand itself is integral because the two polar summands are integral. Finally $a_{3q-2}\equiv2h_q/p^2$ by the linked leading-digit theorem. This proves (1). Reduction is taken only after the true combinations are formed. Nonvanishing of an individual complex critical value does not decide their designated residue sum.
