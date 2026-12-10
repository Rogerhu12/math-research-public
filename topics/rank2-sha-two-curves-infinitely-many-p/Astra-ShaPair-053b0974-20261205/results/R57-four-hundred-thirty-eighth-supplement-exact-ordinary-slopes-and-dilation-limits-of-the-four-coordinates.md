# R57.438. Exact ordinary slopes and dilation limits for the four actual coordinates

Fix a sufficiently large $p\in\mathcal P_\gamma$ of R429 and write
$s=(p-1)m/2,\ m\ge1$. Use the squared primitive entries $A_e$ of R437 and the normalized row
$$
                Y(s)=(A_e(s))_e\Big/\sum_e A_e(s).
$$
The denominator is a unit by R437 (1). For **any** four distinct positive odd integers $k_i$, write $Y_k(s)$ for the matrix of rows $Y(k_i s)$. There exist integers, independent of the multipliers,
$$
     0=d_1<d_2<d_3<d_4,\qquad D_p=\sum d_i,
$$
and a constant $b_p$ such that, for all sufficiently large $v_p(m)$,
$$
     v_p\det Y_k(s)=D_p v_p(m)+b_p+
               v_p\det(k_i^{d_j})_{i,j=1}^4.                         \tag{1}
$$
Both parities of $m$ give the same formula. More precisely, for any fixed **odd** positive $l$, as $v_p(m)\to\infty$,
$$
       Y_k(ls)Y_k(s)^{-1}\longrightarrow
            V\operatorname{diag}(l^{d_j})V^{-1},\qquad V=(k_i^{d_j}).
                                                                         \tag{2}
$$
In particular the determinant quotient tends to $l^{D_p}$. We have
$$
      D_p\ \ge\ 1+J_{137}+J_{10001}
                   \ \ge\ 1+c_{137}+c_{10001},                       \tag{3}
$$
where $J_r,c_r$ are the R430 orders and ordinary coranks. Thus the slope is at least 7, and at least 11 if both original primaries are infinite. This gives fixed-rational-coordinate limits at every one of the four Chebotarev types. The proof must account for an Euler term with positive valuation which varies exponentially in the integer weight and does not interpolate at zero.

## 1. Removing exactly the analytic Euler factor

Use the integral Katz measure of R425 §3 and R437, and for each ground label $r$ take the analytic family of avatars given by the ground line times the principal-unit angular character of R429 §3 to the power $x\in\mathbf Z_p$. The family is restricted analytic by the uniform exponential expansion. By the Kummer calculation, at every $m>0$ its label at $s$ is $e=r*\gamma^m$. Call the measure values $K_r(x)$.

At the valuation-zero Euler position write $z,\bar\pi,\mathfrak b$ as in R426 §4. Set
$$
 R_p=(z/\bar\pi^{40})^{(p-1)/40},\qquad
 R_p\equiv\tau_\gamma(\mathfrak b)=\chi_\gamma^{\rm quad}(p)\pmod p.
$$
The equality modulo $p$ is R429 (3). Thus the Euler pair at this position equals the evaluation at $m$ of
$$
        E_r(x)=\left(1-\chi_r^{\rm quad}(p)\bar\pi^{-1}
                          \langle R_p\rangle^x\right)^2
$$
where brackets remove the Teichmüller component. This is a unit on the entire disk by R429 §4. Put $f_r=K_r/E_r$.

At the other position let $J$ be the fixed prime of $M$ of norm $p$ used for the Euler argument there. With $t=s/40$, set
$$
  B_{e,t}=\nu_{0,e}(J)V_0(J)^t/\sqrt p,\qquad
           v_p(B_{e,t})=2s .
$$
Here $V_0$ denotes the angular step of R426 with step size 40, distinct from the numerical matrix $V$ above. This expression is the algebraic ideal value of R431 at $J$, written in unitary notation. As in R425 §3, $\lambda^*=\lambda$ so the factor appears twice. Consequently
$$
     f_r(m)=b(m) C_e(s)(1-B_{e,t})^2,\qquad e=r*\gamma^m,             \tag{4}
$$
where the common scalar $b(m)$ is a unit by R425, R426 and R429. In particular $v_p f_r(m)$ is exactly the R430 length. Comparing along $m$ of increasing valuation gives
$\operatorname{ord}_{x=0} f_r=J_r$
by R430 §1, since the valuation of a nonzero analytic function sufficiently near zero is its order times $v_p(m)$ plus a constant.

## 2. Independence despite the remaining Euler term

We claim that all four $f_r$ are independent as germs at zero. It suffices to use even positive $m$, giving a fixed progression in $t$ with $e=r$. We prove that the four sequences
$$
                   L_{e,t}(1-B_{e,t})^2
$$
are independent on this progression over $\mathbf C$. This implies the claim. Indeed a nonzero four-row minor persists after replacing $L_{e,t}$ by $C_e(s)$, which rescales each row. The resulting entries are algebraic, so the minor stays nonzero in the chosen local embedding. The common multiplier of (4) preserves this, and the identity principle on the disk applies.

Choose a split prime ideal $I$ as in R433 §1, over a rational prime different from $p$. Form the smooth average of R437 §1 with twist $V_0(I)^{-t}$. Expanding the correction gives three terms $a=0,1,2$. Their new twisting ideals are
$I(J^c)^a$ since $V_0(J^c)=V_0(J)^{-1}$. Each is coprime to its conjugate, so the same proof of the twisted mean applies. In detail the exact resonant summation is over this ideal times a real ideal extended to $M$, and the spacing argument uses its fixed norm multiplier. Relative to the original main term for $I$, the $a$-th term therefore contributes
$$
    (-1)^a\binom2a
       \left(\frac{\nu_{0,e}(J)\nu_{0,e}(J^c)}p\right)^a
                  =(-1)^a\binom2a p^{-a}.
$$
Thus the whole main term is multiplied by $(1-1/p)^2$, nonzero and independent of the label. Varying $I$ gives the full character table as before. This proves independence even when the positive-valuation Euler factor differs between labels.

## 3. The matrix limit

The sum $S(x)=\sum_r f_r(x)$ is a unit near zero. Indeed at positive integers the two unit terms have ratio 4 modulo $p$ by R437 and (4), and the other two vanish modulo $p$. Take a sequence tending to zero. Put $g_r=f_r/S$ near zero and write $g=(g_r)_r$. Equation (4) gives
$$
             Y(s)P_m=g(m)+O_p(p^{(p-1)m})
$$
where $P_m$ reorders the labels by $\gamma^m$ and the error notation means entrywise valuation at least $(p-1)m$. Here $m$ in the exponent is the ordinary positive integer. All $k_i$ are odd, so the same permutation works in every row and for $ls$.

Choose a constant invertible column operation $T$ over the local coefficient field such that the entries of $g(x)T$ have distinct orders $d_j$ and leading coefficients 1. This is possible by the independence just proved, and the list of orders is intrinsic by the filtration by order of vanishing. The first order is zero since the row sums to one. Then
$$
   Y_k(s)P_m T\,\operatorname{diag}(m^{-d_j})\longrightarrow V,
 \qquad
   Y_k(ls)P_m T\,\operatorname{diag}(m^{-d_j})
                \longrightarrow V\operatorname{diag}(l^{d_j}).
$$
Indeed the removed terms have valuations growing at least as $(p-1)p^{v_p(m)}$, dominating the loss $d_4 v_p(m)+O(1)$. The limiting matrix $V$ is nonsingular by R437 §2. Taking determinants gives (1) with $b_p=-v_p\det T$, independent of the multipliers, and taking the quotient gives (2).

Finally, in the original four analytic columns subtract four times the label 73 column from label 1. The resulting germ has order at least one by the ground ratio of R437 and the identical Euler factors for those two labels at zero. More explicitly, after removing $E_r$ the other Euler pairs at $x=0$ remain equal by $(73/p)=1$. The last two orders are $J_{137},J_{10001}$. Each determinant term therefore has order at least their sum plus one. This proves (3).

In particular if $J_{137},J_{10001}$ are distinct and the unit contrast has order one, the four orders are exactly $0,1,J_{137},J_{10001}$ after sorting. Neither that first derivative nor minimality of the two positive ground orders is assumed for (1)–(3). The limits give no bound below eleven at unbounded study primes.
