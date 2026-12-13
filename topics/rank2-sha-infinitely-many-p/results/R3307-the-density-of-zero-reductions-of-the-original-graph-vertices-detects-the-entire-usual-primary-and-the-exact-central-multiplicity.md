# R3307 — The density of zero reductions of the original graph vertices detects the entire usual primary and the exact central multiplicity

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-density-of-zero-reductions-of-the-original-graph-vertices-detects-the-entire-usual-primary-and-the-exact-central-multiplicity.md)。以下保留全部证明正文。

# The density of zero reductions of the original graph vertices detects the entire usual primary and the exact central multiplicity

Let $A=E_{225}$ and fix a sufficiently large strong-ray split study prime $p=\pi\bar\pi$. We give an auxiliary-prime density criterion for the **entire usual** $\Sha(A/\mathbf Q)[p^\infty]$. At each level it uses only the zero reductions of the fixed old toric image $X_b$ on $A$ of a single, unstabilized CM graph vertex. The reference curve and any preselection using rational-point reductions drop out.

Use the open set of oriented degree-one split primes $\mathfrak q=(\lambda)$ from the [fixed-prime full-tower distribution](../notes/2026-12-13-the-exact-distribution-of-the-missing-digits-of-one-original-graph-point-at-a-fixed-split-prime-through-the-entire-wild-tower.md). Thus old markings split, $x=\lambda$, $y=\bar\lambda$ at the connected embedding satisfy $\omega(y)=1$, $\omega(x)$ is primitive, and $a=\log\langle x/y\rangle/\log\gamma$ is a unit, where $\gamma=1+p$. For each fixed $L\ge1$ restrict this set further by
$$
                            y\equiv1\bmod p^L .                           \tag{1}
$$
Let $d_b(L)$ be the relative natural density inside that fixed positive-density set of primes for which
$$
                 \operatorname{red}_{\mathfrak q} X_b=0
                   \quad\text{in } A(\mathbf F_{q^{(p-1)p^{b-1}}})/\pi^b .
                                                                            \tag{2}
$$
Each of these is a finite splitting statistic. Then
$$
 |\Sha(A/\mathbf Q)[p^\infty]|<\infty
 \quad\Longleftrightarrow\quad
       \text{there exists }L\ge1\text{ with }\sup_{b\ge1}p^b d_b(L)<\infty .
                                                                            \tag{3}
$$
More precisely, let $r=\operatorname{ord}_{s=\gamma}h$, the central zero multiplicity of the [global Heegner index factor](../notes/2026-12-13-exact-separation-of-the-global-heegner-index-and-localization-including-the-entire-finite-capitulation-correction.md). For all sufficiently large fixed $L$, as $b$ tends to infinity,
$$
 \begin{array}{c|c}
     r & d_b(L)\\ \hline
     0 & p^{\nu_p-b}\quad (b\ge\nu_p)\\
     1 & \asymp_{p,L} b p^{-b}\\
     r\ge2 & \asymp_{p,L} p^{-b/r} .
 \end{array}                                                              \tag{4}
$$
Here $\nu_p$ in the first line is the exact original strict class content, equal to the usual half-length plus the rational localization index by the [strict content formula](../notes/2026-12-13-the-original-strict-heegner-class-has-exact-content-equal-to-the-usual-half-length-plus-the-rational-localization-index.md). The extra factor $b$ at a simple central zero distinguishes it from finite $\nu_p$ despite the identical exponential rates. The localized usual inverse-weight infinite-layer length at the central prime of the Iwasawa algebra is $2r$ by the [global divisibility criterion](../notes/2026-12-13-a-purely-global-heegner-divisibility-criterion-and-the-two-localization-factors-in-the-original-selmer-module.md).

## A local factor for actual zero readings

Write $\xi=\gamma^w$ with $w=\log\langle x\rangle/\log\langle x/y\rangle$. On the full open set $a$ is a unit and $\omega(y)=1$. Hence
$$
              v_p(\xi-\gamma)=1+v_p(w-1)=v_p(y-1).                      \tag{5}
$$
Indeed $(w-1)a=\log y/\log\gamma$, and $\gamma^u-1$ has valuation $1+v_p(u)$ for $u\in\mathbf Z_p$. The full ray distribution gives Haar measure for $w$. Conditional on (1), the random variable $v_p(\xi-\gamma)$ therefore has the distribution $L+G$, where $\Pr(G=k)=(1-p^{-1})p^{-k}$ for $k\ge0$.

Factor $h=(s-\gamma)^r h_0$ in $\Lambda=\mathbf Z_p[[s-1]]$. Put $j_0=v_p(J|_{s=\gamma})$, where $J$ is the finite-colength ideal in the global orbit ideal $hJ$, and put
$$
                         c=v_p(h_0|_{s=\gamma})+j_0 .
$$
Both integers on the right are finite. Choose $L$ sufficiently large that $v_p(h_0|_{s=t})$ and $v_p(J|_{s=t})$ are constant for $v_p(t-\gamma)\ge L$. This is possible by continuity, by nonvanishing of $h_0$ there after shrinking, and by taking a finite generating set of $J$, which contains a power of $p$. For example it suffices that $L$ exceed both valuations at $\gamma$, since integral series are congruence preserving. In that ball the content of the global specialization is exactly $c+r v_p(t-\gamma)$. At $t=\gamma$ interpret this as infinite for $r>0$.

The fixed-prime distribution gives (2) precisely when the number $C_{\mathfrak q}$ of missing digits is at least $b$, and its excess above the specialized global content has an independent geometric law. Conditional on (1) the resulting distribution is
$$
                     C_{\mathfrak q}\ \sim\ c+rL+rG+G',                 \tag{6}
$$
where $G'$ is an independent copy of $G$. This is an identity of finite Chebotarev probabilities when truncated at any $b$. Thus the probability generating series of the defect is exactly
$$
 \mathbf E[Z^{C_{\mathfrak q}}\mid (1)]
    = Z^{c+rL}\,\frac{1-p^{-1}}{1-Z/p}\,
        \frac{1-p^{-1}}{1-Z^r/p}.                                       \tag{7}
$$
For $r=0$ the last fraction equals one. The series on the left is also determined by the observed densities, since $\Pr(C=k)=d_k(L)-d_{k+1}(L)$ with $d_0(L)=1$.

For $B=b-c-rL\ge0$, at $r=1$ summing the tail in (6) gives the exact formula
$$
                      d_b(L)=p^{-B}\bigl(1+(1-p^{-1})B\bigr).
$$
For $r\ge2$, write $B=rk+t$, $0\le t<r$. Splitting the sum over $G$ at $\lceil B/r\rceil$, the right tail contributes $p^{-\lceil B/r\rceil}$. What remains is
$$
                (1-p^{-1})p^{-B}
                 \sum_{0\le j<\lceil B/r\rceil}p^{(r-1)j}.
$$
These two terms give the stated two-sided estimate. The $r=0$ case of (6) gives the first line of (4), including its constant. In (3), if $r>0$ and a ball is too large for (6), it contains a smaller positive-relative-density ball on which (6) applies. Its contributions already make $p^b d_b(L)$ unbounded. Finally $r=0$ is equivalent to usual finiteness by the global criterion.

One can also read the multiplicity directly on **shells**. For any sufficiently large fixed $D$ impose $v_p(y-1)=D$. Then the smallest defect occurring with positive relative density on that shell is exactly $c+rD$, attained with proportion $1-1/p$. Taking the difference of this number at $D+1$ and $D$ gives $r$ from the actual point orders. Equations (3) and (4) involve densities for one fixed $p$ and do not establish the boundedness in (3) for infinitely many different $p$.
