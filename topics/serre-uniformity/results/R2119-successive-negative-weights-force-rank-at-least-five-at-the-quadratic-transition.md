# Successive negative weights force sign rank at least five at the quadratic transition

Use $P,V,T$ and $M=\mathbf Q(\sqrt{-3})$ as in [the four-field tail theorem](R2119-a-sixth-of-the-ternary-log-conductor-below-the-four-largest-fields.md). Assume $J$ is not a rational cube. All denominator exponents are allowed. For each actual field $K$ let $P_K$ be its group product of attained levels.

**Theorem (proved).** For absolute $a,b>0$ and all sufficiently large $P$ with $VT\le P^{2+b}$ the actual fields having $P_K\ge P^a$ have sign rank at least **five**. Below we give inequalities on the ordered minimum weights in every rank that take account of **all** the subproducts of signs, including those not themselves realized as signs at a coefficient.

## 1. Successive minima

Work on a sequence with $P\to\infty$, $VT=P^{2+o(1)}$. The reduction of [the bounded rank theorem](R2119-bounded-sign-rank-and-a-common-frobenius-pattern-at-transition.md) allows us to keep just fields of positive limiting weight $w_K=\lim\log_P P_K$, of sum one. The number of fields and all sign relations are fixed after taking subsequences. Their compositum has group $G$ and contains $M$, which is not itself one of the retained fields. Put
$$
       B=\ker(\chi_M:G\to\{\pm1\}),\qquad s=\dim_{\mathbf F_2}B,
       \qquad t=\lim\log_P T>0,\qquad
       W(g)=\sum_{K:\ \chi_K(g)=-1} w_K .
$$
Such limits are taken after extraction. We have $s\ge3$ by the four-field tail theorem. By [the forced sign theorem](R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign.md),
$$
                     W(g)>3t/7 \qquad(g\in G,\ g\ne1).              \tag{1}
$$

Choose a basis $b_1,\ldots,b_s$ of $B$ greedily, each time minimizing $W$ outside the span of the previous elements. Write $m_i=W(b_i)$, so $m_1\le\cdots\le m_s$. We claim
$$
 \begin{aligned}
     \sum_{i=1}^s m_i &>1+3t/7,\\
     \sum_{j=0}^{k-1}2^j m_{s-j}
                &<2^{k-2}+(2^{k-1}-1)t/4\qquad(1\le k\le s).
 \end{aligned}                                                     \tag{2}
$$
For the first inequality let $n_K$ count the $b_i$ negative on $K$. Every $n_K$ is positive since $K\ne M$. A field has even $n_K$ precisely when it is negative on $g=c_\infty b_1\cdots b_s$ for complex conjugation $c_\infty$. This element acts nontrivially on $M$ and
$$
              \sum_i m_i-1=\sum_K (n_K-1)w_K\ge W(g).
$$
Now use (1).

For the second inequality take the last $k$ members of the dual basis and their span, lifting characters to $G$ by requiring value $+1$ on $c_\infty$. This is possible since $G=B\times\langle c_\infty\rangle$. For a nonzero linear combination $\lambda$ with first nonzero dual coordinate at $i$,
$$
            \min_{b\in B,\ \lambda(b)=-1} W(b)=m_i .
$$
Indeed $b_i$ attains that value, and all eligible elements are outside the preceding span. Thus for $d_\lambda=\lim\log_P\operatorname{cond}(\lambda)$ we obtain
$$
                         4m_i<d_\lambda+t
$$
by [the strict character bound](R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field.md), since $m_i>0$.
There are $2^{s-i}$ such combinations for $s-k<i\le s$. Each prime away from six ramifies in zero or exactly $2^{k-1}$ characters of the span, according to whether its quadratic inertia restriction is zero or nonzero on this span. All these primes of ramification divide $V$. The contribution at two and three is bounded in each conductor. Hence the sum of the $d_\lambda$ in the span is at most $2^{k-1}(2-t)$. Summing proves (2).

## 2. Excluding the rank-four group

If $s=3$, then
$$
      1+3t/7<m_1+m_2+m_3\le 2m_2+m_3<1+t/4
$$
by (2) with $k=2$. This is impossible. Hence $s\ge4$, so $G$ has rank at least five. The uniform statement follows by taking diagonal sequences $a,b\downarrow0$ if it fails, using [the same octahedral lower bound as in the forced sign theorem](R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign.md) to obtain the required two-sided asymptotic, and observing that all positive limiting weights eventually exceed $a$.
