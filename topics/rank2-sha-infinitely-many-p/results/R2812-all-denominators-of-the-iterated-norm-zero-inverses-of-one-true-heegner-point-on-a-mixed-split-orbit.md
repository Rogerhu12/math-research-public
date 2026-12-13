# R2812 — All denominators of the iterated norm-zero inverses of one true Heegner point on a mixed split orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-all-denominators-of-the-iterated-norm-zero-inverses-of-one-true-heegner-point-on-a-mixed-split-orbit.md)。以下保留全部证明正文。

# All denominators of the iterated norm-zero inverses of one true Heegner point on a mixed split orbit

Keep $K=\mathbf Q(\sqrt{-3})$, the curves $A,B,C$ of coefficients $225,2025,25$, and the two true $B$-valued points of the [split point comparison](../notes/2026-12-12-a-fixed-scalar-and-one-translate-identify-the-bounded-cubic-brandt-table-with-the-two-actual-heegner-traces-on-every-prime-order-orbit.md). Let $s$ be a good split conductor and $G_m=\langle\sigma\rangle$ any cyclic split angular quotient of order $m$ coprime to six, with field $L_m$ over $K$. Quotient the two old point sums by summing their labels over the kernel, obtaining $U_m,U'_m$. The complete norm of $U_m$ vanishes in the torsion-free point group. All point lattices below are taken modulo torsion; the fixed old point-map denominators can be cleared once. For $k\ge1$ let $Y_{m,k}$ be the unique point in the rational point space satisfying
$$
             (\sigma-1)^kY_{m,k}=U_m,\qquad N_m Y_{m,k}=0,
                    \qquad N_m=\sum_{g\in G_m}g .
$$
Indeed $\sigma-1$ is invertible on the rational norm-zero space. This defines one sequence independent of any study prime. Denote by $b_p(k)$ the $p$-valuation of its denominator in the actual point lattice.

Call $p$ eligible if it is outside the fixed old exceptions, $p^a\parallel m$ with $a\ge1$, and $A,B,C$ are all nonanomalous modulo $p$ at $s$. No condition is imposed on the other factors of $m$. Let $T_{p^a}$ be the actual bounded cubic Brandt table projected to that cyclic quotient, and write $X=\sigma-1$ using the projected generator. Write $O$ for either completed CM coefficient ring at $p$. Use
$$
 \Phi_j(X)=\Phi_{p^j}(1+X),\qquad P_a(X)=\prod_{j=1}^a\Phi_j(X),\qquad
                         S_a=O[X]/P_a(X).
$$

**Theorem.** At every eligible $p$ and for every $k\ge1$ one has the exact equality
$$
           b_p(k)=\min\{b\ge0:p^b T_{p^a}/X^{k+1}\in S_a\}.              \tag{1}
$$
The division takes place in $S_a[1/p]$. If $T_{p^a}$ vanishes on every nontrivial factor, $b_p(k)=0$ for all $k$. Otherwise let $j$ be the *least* index with $T_{p^a}(\zeta_{p^j})\ne0$, where evaluation means sending the generator to $\zeta_{p^j}$. Set $e_j=\varphi(p^j)$ and $w_j=v_{\zeta_{p^j}-1}(T_{p^a}(\zeta_{p^j}))$, with $v_{\zeta_{p^j}-1}(p)=e_j$. Then for all sufficiently large $k$
$$
      b_p(k)= a-j+
             \left\lceil\frac{k+p^{j-1}-w_j}{e_j}\right\rceil .           \tag{2}
$$
For $a=1$, if the primitive value is nonzero this holds at every $k$ after truncating at zero:
$$
               b_p(k)=\max\left(0,\left\lceil
                               \frac{k+1-w_1}{p-1}\right\rceil\right).
                                                                            \tag{3}
$$
Thus the denominator sequence in a single mixed point field recovers its first live $p$-power order and the exact valuation on that order. For $a=1$, the first nonintegral inverse occurs at $k=w_1$. The denominator of the first inverse, globally projected to all eligible degree primes, is exactly the order of the single previously constructed multiplicative residue $M(s)$ projected to those same factors.

## Integral descent to the correct coordinate

Let $n=p^a$ and $H=\ker(G_m\to G_n)$, of order $m/n$ prime to $p$. Write $e_H=N_H/|H|$. On $(1-e_H)$ of the $p$-completed point module, $\sigma-1$ is invertible. Indeed modulo $p$ and over a splitting residue field, the $H$-character part of $\sigma$ there is a nontrivial root of unity of order prime to $p$, while its $p$-part is unipotent. The resulting assertion in the coefficient group ring gives invertibility on the whole summand, irrespective of any rank, index or primary group on the mixed characters. On $e_H$ the norm $N_H$ identifies the lattice integrally with the $p$-completed lattice over $L_n$, its inverse being restriction divided by $|H|$. Taking torsion-free quotients causes no problem, either by averaging at the prime-to-$p$ degree or by the uniform six-torsion bound. The definition of the point sums gives $N_H U_m=U_n$ **exactly** in the rational point space. Consequently only $Y_{n,k}$ contributes to $b_p(k)$ and contributes its full denominator.

On the cyclic $n$-coordinate the exchanged point $U'_n$ is an integral free basis over $(\mathcal O_K\otimes\mathbf Z_p)[G_n]$. Write $U_n=\Theta_n U'_n$. By [the single-sign integral table identity](../notes/2026-12-12-one-sign-on-all-regular-split-supports-and-the-exact-first-coefficient-of-the-bounded-cubic-table-in-the-true-heegner-point-quotient.md), $\Theta_n$ is associated to $T_{p^a}$ in $R_a=O[G_n]$. In fact their ratio as an operator is the fixed scalar, a translate, and $T_{C,n}$, whose augmentation $(a_s(C)-2)T_{C,\varnothing}$ is a $p$-unit. The norm-zero part of $R_a$ is its augmentation ideal $XR_a$. In its primitive rational algebra this lattice is $XS_a$: multiplication by $X$ identifies $S_a$ with $XR_a$ because the annihilator of $X$ in $R_a$ is generated by $P_a$. It follows that $X^{-k}\Theta_n$ is $p^b$-integral exactly under (1). At a split $p$ the two components give the same answer. The reflection of the table exchanges the two by coefficient conjugation and label inversion up to a sign and a translate; inversion sends $X$ to a unit times $X$. All these operations preserve the lattice test. Changing the generator preserves every denominator as well: the ratio $(\sigma^u-1)/(\sigma-1)$ for $(u,m)=1$ acts integrally on the norm-zero augmentation ideal with determinant one, by permutation of the nontrivial roots in the product of its eigenvalues. Its inverse is integral there, or directly use $\sigma=(\sigma^u)^{u'}$ to compare the two difference images on any integral norm-zero point lattice.

## The contribution of the nonmaximal order

Put $O_j=O[\zeta_{p^j}]$. Evaluation embeds $S_a$ as an order of finite index in $\prod_{j=1}^a O_j$. The lattice of elements supported just on the $j$-th factor is exactly the ideal in $O_j$ generated by
$$
                      \prod_{i\ne j}\Phi_i(\zeta_{p^j}-1).
$$
Indeed a representative in $O[X]$ vanishing at the other roots is divisible by each corresponding monic polynomial over the fraction field; monic division gives divisibility by their product in $O[X]$. Evaluation of the remaining factor is onto $O_j$. For $i>j$ its contribution is $p$. For $i<j$, in the uniformizer of $O_j$ the valuation of $\Phi_i(\zeta_{p^j}-1)$ is $p^i-p^{i-1}$ by the quotient of the two consecutive root differences. The resulting one-factor ideal has exponent
$$
                        c_j=(a-j)e_j+p^{j-1}-1 .                         \tag{4}
$$
Now the $i$-th evaluation in (1) has valuation $b e_i+w_i-(k+1)$ if live, and is zero otherwise. Let $b$ be the least integer bringing the first live factor into its one-factor ideal. This gives the right side of (2) by (4). For that $b$, and also for $b-1$, every higher live factor has valuation tending to $+\infty$ with $k$, since $e_i>e_j$. Thus for all sufficiently large $k$ those higher entries individually belong to their one-factor ideals in both tests. Subtract them. Membership of the remaining single entry holds for $b$ and fails for $b-1$ exactly by (4), proving (2). For $a=1$ the order is the full $O_1$ and the same test proves (3) without a threshold. If desired the slope $1/e_j$ gives $j$ and, after it is known, the offsets over one whole period of length $e_j$ uniquely recover $w_j$.

## The first inverse and the multiplicative order on this same orbit

For a cyclic group of order $l$ define $D_l=\sum_{i=0}^{l-1}i\sigma^i$. Since $XD_l=l-N_l$, one has $Y_{m,1}=D_m U_m/m$. For $n=p^a\parallel m$ group the indices modulo $n$:
$$
                    D_m U_m\equiv D_n N_H U_m=D_n U_n\pmod n .
$$
This congruence holds in the actual $p$-completed point lattice. Because $\Theta_n$ has zero augmentation, modulo $n$ one has $D_n\Theta_n=-[X]\Theta_n\,N_n$. The ambiguity in the linear coefficient is a multiple of $n$. The actual exchanged norm is $N_nU'_n=(a_s(A)-\delta_s-\bar\delta_s)Q$ for $Q=(-9,36)$ and $\delta_s=\psi_A(\mathfrak s)/\psi_C(\mathfrak s)$. Consequently $D_mU_m\bmod n$ belongs to a single fixed old CM point line. Its coordinate in that line can be written directly using the fixed table residue.

Indeed let $\epsilon_B$ be the fixed table reflection sign and set $\omega=\sqrt{-3}/2$ if $\epsilon_B=1$, $\omega=1/2$ otherwise. For the integer extraction functional $\ell$ defining [the single multiplicative residue](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md), $b=[X]T_{p^a}$ has $b=\omega\ell(b)$, by $-\bar b=\epsilon_B b$. The integer $\ell(b)$ is the discrete logarithm of the projection of $M(s)$ with respect to $\sigma$, modulo $n$. Let $d$ be the fixed scalar and $e_p\in\{\pm1\}$ the sign independent of $s,a$ in the cited integral identity. Its first coefficient gives the signed equality
$$
 (a_s(C)-2)D_m U_m
    = e_p (a_s(A)-\delta_s-\bar\delta_s)
       \log_\sigma(M(s))\,Q_0\pmod {p^a},\qquad
               Q_0=-\frac{\omega}{dT_{C,\varnothing}}Q .                 \tag{5}
$$
The two displayed Euler multipliers are $p$-units by simultaneous regularity. The chosen $Q_0$ is primitive on its $\mathbf Z_p$-line inside the genuine full point lattice: its fixed scalar is a unit and $Q$ is a unit multiple of the norm of the free generator over $L_n$, hence primitive; restriction to $L_m$ remains saturated because its relative degree is prime to $p$. Formula (5) gives
$$
                 p^{b_p(1)}=\operatorname{ord}(\operatorname{pr}_{p^a}M(s)).
                                                                            \tag{6}
$$
All these assertions apply simultaneously in the same $m$-coordinate, including when some other degree primes are anomalous. In particular on the product of its eligible prime-power factors (5) is one signed old-point congruence: take the reductions of the single profinite sign tuple $(e_p)_p$ at those factors. This refines the earlier [union of denominator supports](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md) to the order, generator coordinate, and true point residue at each individual conductor.

Finally the [short split family](../notes/2026-12-12-the-unsquared-selmer-pfaffian-in-the-actual-two-source-heegner-point-lattice-at-short-split-conductors.md) has arbitrarily large $p>s^{0.67}$, with many $s$ for each retained $p$. Here $p\parallel s-1$, the primitive valuation satisfies $1\le w_1\le (p-1)/2$, and the exact length of the primitive usual primary on the indicated CM component in the unsquared comparison is $2w_1$. Thus on each such mixed orbit containing the degree-$p$ quotient the first failure of integral iterated inversion occurs precisely at this half-length, and by $k=(p-1)/2$ its denominator has acquired exactly one factor of $p$. This yields unbounded prime support of the denominators when the inverse depth is allowed to move. For the original infinitude problem the relevant depth is the single fixed value $k=1$ in (6); the moving-depth conclusion leaves that issue open.
