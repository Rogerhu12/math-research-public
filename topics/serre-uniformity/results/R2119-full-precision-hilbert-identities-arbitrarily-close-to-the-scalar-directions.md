# Full-precision Hilbert identities arbitrarily close to the scalar directions

**Theorem (proved).** Use the assumptions, the integral invariant and the measure of [the full-precision Hilbert measure theorem](R2119-a-full-precision-hilbert-measure-condition-already-at-cartan-depth-one.md). We retain the numbering of its equations. The nonrational direction may now approach the rational axis to any precision.

Let $\alpha\in\mathcal O^\times\setminus\mathbf Z_p$ and put $k=v_p(\alpha-\bar\alpha)\ge0$. Then
$$
        \boxed{\displaystyle
       \int_{\alpha+p^{h+k}\mathcal O}
            \frac{\alpha-\bar\alpha}{\beta-\bar\beta}
                                     \,d\mu_{m,n}(\beta)=0.}        \tag{12}
$$
Here the weight still takes values in $1+p^h\mathbf Z_p$. In particular for every $r\ge h+k$ one has
$$
     \sum_{\substack{\beta\bmod p^r\\\beta\equiv\alpha\bmod p^{h+k}}}
        \frac{\alpha-\bar\alpha}{\beta-\bar\beta}H_r(\beta)
                            =0\pmod {p^{r-k}},                     \tag{13}
$$
including when $h=1$ and $k$ is arbitrarily large.

To prove this, write $\alpha=a_0+p^k\tau$ with $a_0\in\mathbf Z_p$ and $\tau$ of nonrational residue. Use the basis $P_d,\tau P_d$ in (4) and use the global pair of inputs at $P_d,\alpha P_d$. The second label at the representative $(a,b)$ is
$$
                   \beta=a_0+p^k(a+b\tau).
$$
Take $d\ge h+k$. Each $\beta\equiv\alpha\bmod p^{h+k}$ occurs exactly $p^{2k}$ times. For a given label $b$ is determined only modulo $p^{d-k}$, with value $b_0=(\beta-\bar\beta)/(\alpha-\bar\alpha)$ there. Every possible lift has the same inverse modulo $p^{d-k}$. Reciprocity over the full torsion field therefore gives
$$
       p^{2k}\sum_{\substack{\beta\bmod p^d\\
                        \beta\equiv\alpha\bmod p^{h+k}}}
                b_0^{-1}H_d(\beta)=0\pmod {p^{d-k}} .
$$
For fixed $k$ the precision tends to infinity. The sums converge to the integral in (12) by (1), since the weight is constant modulo $p^{d-k}$ on each summation class. The integral multiplied by $p^{2k}$ is consequently zero in $\mathbf Z_p$. This ring has no $p$-torsion, which proves (12). Reducing the resulting equality at the possibly smaller level $r$ gives (13). This limit argument avoids cancellation of a nonunit at an insufficient finite precision.
