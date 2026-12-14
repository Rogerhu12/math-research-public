# R3915 — A positive common integer for all ordinary central windows with the exact half-factorial cost left after inert division

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-positive-common-integer-for-all-ordinary-central-windows-with-the-exact-half-factorial-cost-left-after-inert-division.md)。以下保留全部证明正文。

# A positive common integer for all ordinary central windows with the exact half-factorial cost left after inert division

Fix $0<\eta<1$. On the original curve and differential take the integral sequence $K_w=cD^wJ_w$ from the [short integral Frobenius sum](../notes/2026-12-14-a-radius-one-sum-of-short-genuine-frobenius-traces-with-the-exact-polynomial-denominator-exponent-of-the-original-central-orders.md). Outside a fixed finite set $S$, enlarged as needed in terms of $\eta$, there are explicit positive integers $N_W,H_W,M_W$ for all sufficiently large integral $W$. Write $\rho=|\Omega|/90$, put $P(x)=\prod_{i=1}^6(x+i)$, and at each split $p\notin S$ put
$$
 a_p=\left\lfloor\frac{(1-\eta)W/(p-1)-7}{4}\right\rfloor,\qquad
 {\cal P}_W=\{p:\ a_p\ge1,\ p\notin S,\ p\text{ split}\},\qquad
 M_W=\prod_{p\in{\cal P}_W}p^{4a_p}.
$$
Then $\gcd(H_W,M_W)=1$ and, for $p\in{\cal P}_W$ and $n_p=(p-1)p^{a_p}$,
$$
 \min(v_pN_W,4a_p)=\min(v_pJ_{n_p},4a_p),\qquad
             |N_W/H_W-\rho^6|\ll e^{-c_\eta W}.                         \tag{1}
$$
All these primes test the same positive integer. The simultaneous main terms are
$$
 \begin{split}
 \log M_W&=\left(\frac{1-\eta}{2}+o(1)\right)W\log W,\\
 \log N_W,\ \log H_W&=\left(1-\frac{\eta}{2}+o(1)\right)W\log W.        \tag{2}
 \end{split}
$$
If the genuine $C_p$ vanishes to order at least four outside $S$, then $M_W\mid N_W$ for every sufficiently large $W$. In that case $g_W=\gcd(N_W,H_W)$ satisfies
$$
                    \log g_W\le(1/2+o(1))W\log W.                       \tag{3}
$$
In particular (2) falls short of a contradiction by a half in the coefficient of $W\log W$, even as $\eta$ tends to zero. The proof gives the full size of the termwise nonnegative coefficient lifts, in addition to an upper bound for the common integer.

## The genuine common factor of each adjacent pair

Use only $w\in6\mathbf Z\cap[\eta W,W]$. Define
$$
 L(w)=\prod_{\ell\notin S,\ \ell\ {\rm inert}}\ell^{\lfloor w/\ell\rfloor}.
$$
At every such $\ell$ the invariant derivation satisfies $D_E^\ell=0$ on the good supersingular special fiber. Its $\ell$th power therefore maps the integral ring away from the old poles into $\ell$ times that ring. Iteration shows that $L(w)$ divides both $K_w$ and $K_{w+6}$. The prime number theorem and the Mertens estimate for the fixed inert progression give
$$
        \log L(w)=\tfrac12w\log w+O(w).
$$
Indeed the sum of $\log\ell/\ell$ in that progression is $\frac12\log w+O(1)$ and the rounding costs $O(w)$. By the dominant old pole on the occupied weights, $K_w$ and $K_{w+6}$ have the same fixed sign $\sigma$ for all large $w$. Set
$$
       A_w=\sigma D^6 P(w)K_w/L(w),\qquad B_w=\sigma K_{w+6}/L(w).
$$
Both are positive integers. Uniformly throughout the window their log sizes are $\frac12w\log w+O(w)$, and $A_w/B_w=\rho^6+O(e^{-c w})$ by the [adjacent-weight period comparison](../notes/2026-12-14-one-adjacent-pair-of-short-integral-frobenius-sums-approximates-a-fixed-elliptic-period-at-infinity-and-the-genuine-central-weight-at-ordinary-primes.md).

## One positive simultaneous pair

For each active $p$ write $a=a_p$, $T=p^a$, $r=\lceil\eta W/(p-1)\rceil$, $b=r+4a+5$ and $B=b+4a$. Use the consecutive labels $j=r,\ldots,b$, with weights $w_j=j(p-1)$. All lie in the specified window by the slack of seven in the definition of $a$. After omitting a fixed initial interval of primes one has $w_j\ge4a$. Let $A_j(T)$ be the integer Lagrange coefficient for evaluation at $T$ from these nodes. Write
$$
 m_{w,p}=\begin{cases}
 L(w) A_j(T)\big(\pi^{B-j}+\bar\pi^{B-j}\big),&w=w_j,\quad r\le j\le b,\\
 0,&\text{otherwise},
 \end{cases}
$$
with the true Frobenius pair for $p$. Let $u_w$ be the least nonnegative integer congruent to $m_{w,p}$ modulo $p^{4a_p}$ at every active $p$. Define
$$
                    N_W=\sum_w u_wA_w,\qquad H_W=\sum_w u_w B_w.       \tag{4}
$$
Only coefficients multiplying the individual actual integer pairs have been lifted. At the mark where $\pi$ has positive valuation the first trace term vanishes to the full precision. The unit-marked moment calculation in the adjacent-weight comparison gives
$$
 N_W\equiv \sigma D^6\bar\pi^{B-T}P(n_p)K_{n_p},\qquad
 H_W\equiv \sigma\bar\pi^{B-T}K_{n_p+6}\pmod{p^{4a}} .
$$
Indeed the integral unit variable $Z=(Dvx)^{p-1}/\bar\pi$ lies in $1+p\mathcal O_p$. The node evaluations reproduce the first $4a$ terms in $(Z-1)$, including the degree-six factor $P(j(p-1))$, by polynomial interpolation through degree $4a+5$. The genuine Euler errors are integral multiples of $p^{4a}$. Also $K_{n_p+6}$ is a unit by the sixth moment, while $P(n_p)$ is a unit. This gives (1) locally. The complex assertion follows by taking a positive weighted average of the true adjacent ratios whenever any $u_w$ is nonzero.

## Sharp size of the termwise construction

Summing $4a_p\log p$ gives the first line of (2) by the split Mertens estimate. The rounding and the constant cutoff at the upper end cost $O_\eta(W)$. Since $u_w<M_W$ and there are at most $W$ weights, the bound on $A_w,B_w$ gives the upper half of the second line.

Every $u_w>0$ is divisible by $\prod_{p\in{\cal P}_W,\ p-1\nmid w}p^{4a_p}$. Uniformly for $w\le W$,
$$
                 \sum_{p-1\mid w}\frac{\log p}{p-1}=o(\log W).
$$
For $p\le W^\epsilon$ use the unrestricted Mertens bound $\epsilon\log W+O(1)$. Above this cutoff there are at most $\tau(w)=W^{o(1)}$ summands, each $O(W^{-\epsilon}\log W)$. Take $\epsilon$ arbitrarily small. It follows that $\log u_w\ge\log M_W-o(W\log W)$ for every positive coefficient, including any nonnegative lift with the required termwise residues.

Fix one split $p_0\notin S$. Its top weight $w_*=b(p_0-1)$ is $W+O_{\eta,p_0}(1)$. Its stipulated coefficient is a unit times $A_b(T)=\binom{T-r}{b-r}$ in the marked field (the inert factor is a unit). Here $r,b=O_{\eta,p_0}(a)$ and $T=p_0^a$ eventually exceeds $b$. In the binomial product the factors $T-i$, $r\le i<b$, have exactly the valuations of $i$, since $i<T$. Thus $v_{p_0}A_b(T)=v_{p_0}\binom{b-1}{b-r}=O_{\eta,p_0}(\log(2a))$ by the carry bound. The residue is nonzero modulo $p_0^{4a}$. The resulting positive term of (4) proves positivity and the matching lower bound for both coordinates.

Under the stated hypothesis the original positive-weight interpolation gives $v_pJ_{n_p}\ge4(1+a_p)$. Hence $M_W\mid N_W$ while $g_W$ is prime to $M_W$. This proves (3) using (2). Conversely a strict excess over the coefficient $1/2$ in (3) along an unbounded sequence forces some active failures of the prescribed divisibility. Omitting any fixed set of exceptional primes in advance gives the same estimates. The argument supplies no lower bound of that strength for the actual exterior gcd.
