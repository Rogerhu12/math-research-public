# The large primitive denominator tests at arbitrary fixed central depth

Fix $a\ge0$ and an integer $K\ge19$, and retain $U=7S$ and $P_K=\prod_{\ell<K}\ell$ from [R1186](R1186-sieved-primitives-and-the-same-primes-central-denominators.md). The labels are positive sixth weights $m$. On the two branches use $n=m+\varepsilon$, $\varepsilon=\pm1$, with $(n,P_K)=1$, keeping only $n\ge2$. The actual sampled derivative has physical weight
$$
                           W=m n^a.
$$
On the split branch $\varepsilon=+1$ set $b=1$. On the inert branch $\varepsilon=-1$ let $n_-=\prod_{q\mid n,\ q\equiv5\ (6)}q^{v_q(n)}$ and set
$$
             b=n_-^{E_a(n)},\qquad E_a(n)=\frac{n^a-1}{n-1}.
$$
Here $E_0(n)=0$. Define the rational coefficient $c_{m,a,\varepsilon}=h_W(U)/(b\,n^{2a+2})$, assigning value zero at labels excluded by the fixed sieve. For every sufficiently large label on the inert branch $h_W(U)/b$ is an integer. The split branch already has integral numerator.

For each $p>17$ write $\chi_p=(\frac{-3}{p})$. Let $T_p$ stand for the actual ordinary principal Mellin derivative of R295 at split $p$ and the actual inert derivative $J'_p(0)$ of R301/R303 at inert $p$. A prime $p>(N+1)/K$ in one of the reduced denominators with $m\le N$ must have $m=p-\chi_p$, $n=p$, and the physical sample is then exactly $W=(p-\chi_p)p^a$. Its exponent in the cumulative lcm for this depth is exactly
$$
 d_{p,a}=\begin{cases}
 (2a+2-v_p h_{(p-1)p^a}(U))_+,&\chi_p=1,\\
 (2a+2-v_p J_p(p^a))_+,&\chi_p=-1.
 \end{cases}                                                   \tag{1}
$$
A positive exponent implies $T_p\ne0$ and hence finiteness of the usual primary group for that same $p$. Moreover
$$
            T_p\ne0 \quad\Longleftrightarrow\quad
                 \text{$d_{p,a}>0$ for some $a\ge0$}.           \tag{2}
$$
Thus varying the depth retains the full nonzero-derivative criterion, including primes undetected in the first digit. The integral-normalized sieve differs from a linear Euler primitive at $a>0$, since $W$ grows as $n^{a+1}$; no uniform holonomic or Gevrey-order claim at those resampled indices is needed.

## The inert factorial factor and composite labels

At a genuine inert $n=p$ one has $W=(p+1)p^a$ and R301 gives $[z^W]S_1=(34c)^{p^a}J_p(p^a)/(p^a)!$, with $v_p(34c)=-1$. The passage to the physical model and the constant clearing $7$ only introduces units. Legendre's formula, using $s_p(W)=2$, gives
$$
 v_p h_W(U)=v_p(W!)-p^a-v_p((p^a)!)+v_p J_p(p^a)
                       =E_a(p)+v_p J_p(p^a).                  \tag{3}
$$
It follows that the integer numerator at a prime is divided by exactly the required universal baseline, and $J_p(p^a)\in p^{a+1}\mathbf Z_p$. At composite $n$ a different argument pays this baseline without altering the physical sample. For any inert $q\mid n$, $q>17$, the single-coefficient bound in R1152 Section 4 with $v_q(\pi)=q/(q^2-1)$ gives
$$
 v_q h_W(U)\ge v_q(W!)-\frac{qW}{q^2-1}
       \ge\frac{W}{q^2-1}-\frac{s_q(W)}{q-1}
       \ge \frac{W}{q^2}-1-\log_q W.
$$
The actual source has order six, so discarding that favorable fixed shift is allowed; $b=17$ physical homogeneity is a unit. Put $r=n/q\ge K$ and $e=v_q(n)\le1+\log_2 r$. Here $W=n^a(n+1)$. For $a\ge2$, $W/q^2\ge n^{a-1}r^2$ and $eE_a(n)\le e n^{a-1}(1+1/(n-1))$. Since $r^2-e\ge2$ and $e/(n-1)\to0$ uniformly, the difference dominates $1+\log_q W$ for all sufficiently large $n$, uniformly in $q\mid n$ at the fixed $a$. For $a=1$, $E_a(n)=1$ and $\log_q W\le3+2\log_2 r$ since $n=qr$ and $n+1\le qn$. Consequently $r^2-1-\log_q W\ge e$ already for $r\ge19$. The case $a=0$ is immediate. This proves $b\mid h_W(U)$ at all sufficiently large composite labels. No raw valuation estimate is demanded of split factors of $n$ in this inert clearing.

The finitely many possible exceptional composite labels at fixed $a,K$ produce only a fixed lcm factor. If an everywhere integral numerator is preferred, replace $b$ by $\gcd(|h_W(U)|,b)$ at all labels. This agrees for all sufficiently large composite and every genuine prime label by (3). It is a purely rational arithmetic normalization, with the analytic costs just indicated.

## The large primes and both true local criteria

If $q>(N+1)/K$ divides such a reduced denominator and $N$ is large, it divides $n$ by numerator integrality. As $n/q<K$ and $n$ is $P_K$-rough, $n=q$. The congruence $6\mid m$ forces the displayed correct split or inert branch. Equation (3) gives (1) there. For all $p>\max(17,K)$ with $p-\chi_p\le N$, the central label survives the sieve; the prime contributes at least $d_{p,a}$ to the lcm exponent regardless of whether it also occurs at other labels.

At split primes R295 (7), unchanged by the unit seven, is precisely (2). At inert primes the analytic expansion of R301 gives $J_p\in pu\mathbf Z_p\langle u\rangle$, with all quadratic and higher coefficients divisible by $p^2$. Consequently $T_p=0$ implies $v_pJ_p(p^a)\ge2a+2$ for every $a$. If $T_p\ne0$, the linear term dominates the higher terms for all sufficiently large $a$, so $v_pJ_p(p^a)=a+v_p(T_p)$ eventually. This proves (2); R303 gives the assertion about the full usual group. Similarly at split $p$, using unit-period moments and the valuation of $(1+p)^{(p-1)p^a}-1$, if $T_p\ne0$ then $v_p h_W(U)=a+1+v_p(T_p)$ eventually; the nonunit contribution has valuation at least $W$. In particular $d_{p,a}/a\to1$ for a nonzero derivative and is always zero for a zero derivative.

Writing $L_{K,a}(N)$ for the lcm at fixed depth in the two branches, the full finite-place estimate is
$$
 0\le\log L_{K,a}(N)
   -\sum_{\substack{p>\max(K,17)\\p-\chi_p\le N}}d_{p,a}\log p
 \le (2a+2)\sum_{q\le(N+1)/K}
        \lfloor\log_q(N+1)\rfloor\log q+O_{K,a}(\log N).
$$
Indeed the total exponent at each remaining prime is at most $(2a+2)\lfloor\log_q(N+1)\rfloor$ up to the finitely many initial labels. Thus the upper excess is $((2a+2)/K+o_{K,a}(1))N$. This includes every noncentral denominator at that depth. It leaves open a lower estimate on these completely specified rational sequences as $N$ varies.
