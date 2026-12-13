# R2981 — The individual two-variable Artin and Eisenstein periods are translates of the actual physical unary tensor products

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-individual-two-variable-artin-and-eisenstein-periods-are-translates-of-the-actual-physical-unary-tensor-products.md)。以下保留全部证明正文。

# The individual two-variable Artin and Eisenstein periods are translates of the actual physical unary tensor products

Use $A=E_{225}, B=E_{2025}, C=E_{25}$, the same strict old split ray and $X=\gamma^x-1$, $Y=\gamma^y-1$, $\gamma=1+p$, as in the [unit Eisenstein comparison](../notes/2026-12-13-the-unit-eisenstein-factor-removes-the-entire-opposite-weight-and-gives-the-same-valuation-for-every-primitive-cm-point-logarithm.md). Use its actual calibrated periods $J_B,J_C$. Put $U_A,U_C$ equal to the physical unit measures projected to the trivial tame component in the **same degree-360 chart** with the marking of [the signed comparison](../notes/2026-12-13-one-fixed-signed-hermite-sequence-approximates-the-genuine-inverse-heegner-point-quotient-at-arbitrarily-many-primes.md). The $C$ in this formula is the coefficient 25 row. Write $a$ and $\varepsilon_p$ for the fixed algebraic number and the single sign of that comparison.

For each sufficiently large $p$ on this ray there is one $r_p\in\mathbf Z_p$ such that with
$$
          L_p(Z)=(1+Z)^{r_p},\qquad
                   c_p=J_C(0,0)/U_C(0)^2
$$
the separate identities of integral measures are
$$
 \begin{aligned}
 J_C(X,Y)&=c_p L_p(X)L_p(Y)\,U_C(X)U_C(Y),\\
 J_B(X,Y)&=c_p\varepsilon_p a L_p(X)L_p(Y)\,U_A(X)U_C(Y).
 \end{aligned}                                                       \tag{1}
$$
In particular the common indeterminacy in the weight dependence of the two individual periods is a simultaneous translation. Both sides use the same principal-unit convention. The scalar $c_p$ is a unit. The statement about $r_p$ is stronger than separability or comparison of the ratio, since even a common symmetric product of arbitrary one-variable units cancels out of that ratio.

## Equal sums of strictly classical weights

Define
$$
 j(Z)=J_C(Z,0)/J_C(0,0),\qquad
 u(Z)=U_C(Z)/U_C(0),\qquad R(Z)=j(Z)/u(Z).
$$
All three series are integral units with constant term one by the two comparisons above. The first of them determines the full reference by
$J_C(X,Y)=J_C(0,0)j(X)j(Y)$.

Consider the undepleted reference period $V_C(n,0)$ in the algebraic differential for positive $n$ divisible by the classical progression $2E(p-1)$ of the unit Eisenstein comparison. There are complex constants $d_0,d_1\ne0$, independent of $n$, with
$$
 V_C(n,0)^2=d_0 d_1^n\,n!\,L_K(\phi_C^{2n+1},n+1).                  \tag{2}
$$
Here $\phi_C$ denotes the algebraic CM character and conjugating the ideal variable does not affect the value. To spell out the weight dependence, at these strict inequalities $n>0$ the input before deletion is cuspidal. In the reference calculation the second central factor is the fixed nonzero central value for $C$ at weight zero. All old local factors are constant on the progression. The unnormalized Whittaker norm is $n!/(4\pi_{\mathbf R})^{1+n}$, and the source differential conversion and phase in the ordinary square are fixed bases to the power $1+n$. These are the [four classical period calculations](../notes/2026-12-13-the-two-independent-ideal-weights-of-the-genuine-old-artin-period-have-rank-one-and-preserve-the-original-transverse-vanishing-order.md) with the reference as in the mixed comparison. They give (2) without applying a cuspidal formula at the initial Eisenstein weight.

On the other hand write $u_{C,n}$ for the full Néron derivative of the actual degree-360 row. The [absolute Hermite scale](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) gives
$$
 u_{C,n}^2=d_2 d_3^n\,n!\, L_K(\phi_C^{2n+1},n+1)
$$
with fixed nonzero constants. If $n_1+n_2=n_3+n_4$ in the positive progression, it follows that
$$
 \big(V_C(n_1,0)V_C(n_2,0)u_{C,n_3}u_{C,n_4}\big)^2
   =\big(V_C(n_3,0)V_C(n_4,0)u_{C,n_1}u_{C,n_2}\big)^2 .             \tag{3}
$$
Only algebraic quantities in their fixed differentials occur in (3). No individual complex period base has to be sent to a $p$-adic field.

In the chosen completion replace the $V_C(n,0)$ by their Igusa conversions $v^{1+n} V_C(n,0)$ and the $u_{C,n}$ by $\Omega_{1,p}^n u_{C,n}$. Both sides acquire identical powers. At $X_n=\gamma^n-1$ the actual $J_C(X_n,0)$ multiplies the converted first quantity by
$$
             (1-1/\bar\pi)(1-\pi^n/\bar\pi^{1+n}).
$$
The constant factor cancels from (3) and the second factor is one modulo $p^n$. Both factors are units here. At the same $X_n$ the actual $U_C(X_n)$ differs from the converted derivative by a multiple of $p^n$ by deletion of nonunits. These converted values are integral since the actual periods are integral and the full unary measure is integral. Consequently
$$
    R(X_{n_1})^2 R(X_{n_2})^2
     \equiv R(X_{n_3})^2 R(X_{n_4})^2
                  \pmod {p^{\min_i n_i}}.                              \tag{4}
$$
The reference values used for division are units everywhere on these weights.

For any $x,y$ in the open subgroup $2E(p-1)\mathbf Z_p$ choose unbounded positive representatives $n_1,n_2$ tending to $x,y$ and a positive $n_4$ tending to zero $p$-adically and to infinity at the real place. Use multiples of the progression throughout, taking $n_1,n_2>2n_4$ and $n_3=n_1+n_2-n_4$. Taking the limit in (4) and applying analytic uniqueness in each variable gives
$$
                R(X)^2R(Y)^2=R(X+Y+XY)^2 .
$$
The series form a domain and the constant term fixes the positive sign.

## A single integral translation

Let $r=R'(0)$. Formal differentiation at $Y=0$ gives $(1+X)R'(X)=rR(X)$, so $R(X)=(1+X)^r$ in characteristic zero. The exponent actually belongs to $\mathbf Z_p$ even with the unramified coefficients of our measures. Indeed $r$ is integral. If $r$ is not in $\mathbf Z_p$, let $l\ge0$ be the largest integer such that $r$ is congruent to a rational integer modulo $p^l$. This is finite by compactness. Among $i=0,\ldots,p^{l+1}-1$ the number of differences $r-i$ divisible by $p^j$ is $p^{l+1-j}$ for $1\le j\le l$ and zero for higher $j$. The valuation group is integral, passing if necessary to a completed unramified field containing the old coefficients. Thus the numerator of $\binom r{p^{l+1}}$ has valuation exactly one less than its denominator, contradicting the integrality of $R$. This proves the assertion with $r_p=r$.

Substitute in the symmetric two-period identity to obtain the first formula in (1). The second follows from $J_B/J_C=\varepsilon_p a\,U_A(X)/U_C(X)$ by the signed comparison. In particular setting $Y=X$ gives **the individual diagonal measures** as a translated convolution square and a translated mixed convolution. Passing to the rational-index measures of the fixed modular forms only adds the common old width translation, by the original two-weight construction. The identities hold on the entire disk, including finite characters and inverse weights. They leave the nonvanishing of the first derivative of $U_A$ at infinitely many distinct study primes open.
