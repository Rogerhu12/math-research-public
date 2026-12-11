# R1840 — The inert Euler ratio of the original Hermite integers and its primitive radial residues

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-inert-euler-ratio-of-the-original-hermite-integers-and-its-primitive-radial-residues.md)。以下保留全部证明正文。

# The inert Euler ratio of the original Hermite integers and its primitive radial residues

Let $h_{2k}$ be the derivatives of the original degree-90 section. Keep the finite set $S$ of excluded primes and the normalized integers $v_{2k}=h_{2k}/D(2k)$ of the factorial content lattice. At an inert prime $p$ put $r=p+1$. In the [signed return](../notes/2026-12-10-the-common-gauss-factor-and-the-even-time-projection-in-the-full-inert-heat-return.md) the genuine inverse Gauss roots are $1$ if $r\mid2k$, and $-p$ otherwise. The latter is also the value of the CM character of the curve of coefficient one on $(p)$. At $p^{-2}$ the ratio of the Gauss polynomial with inverse root $1$ to the background polynomial with inverse root $-p$ is
$$
                     \frac{1-p^{-2}}{1+p^{-1}}=1-p^{-1}.
$$
Consider the rational weight and integer-lattice entries
$$
 B(k)=\prod_{\substack{p\notin S\ {\rm inert}\\p+1\mid 2k}}
           (1-1/p)^{2(1+v_p k)},\qquad W_k=v_{2k}B(k).             \tag{1}
$$
At a retained inert $p$ every $W_k$ is integral exactly when the usual $p$-primary group of $E_{225}$ is infinite. If it is finite the denominators there are unbounded. All retained split primes have integral entries.

Indeed, on the native ray $2k=rm$ the content-stripped coefficient has the valuation of the true normalized moment $M_0(m)$: in the signed heat formula the factorial and $\gamma^m$ removed by $D(2k)$ have residual valuation zero. With vanishing first derivative this restricted series belongs to $p^2m^2\mathcal O\langle m\rangle$. Here the original moment coefficient estimate in R1614 at Taylor degree $l\ge2$ gives valuation at least $l-\lfloor (p+1)l/(5(p-1))\rfloor\ge2$; the constant and linear terms vanish. The factors with $q\ne p$ in (1) are $p$-integral. Conversely at $2k=(p+1)p^j$ a nonzero first derivative gives $v_p(v_{2k})=j+O_p(1)$. For another $q$ in (1), if $p\mid q-1$ then $p\nmid q+1$, whence $q+1\mid p+1$ and $q\le p$, contradicting $p\mid q-1$. Thus the residual valuation after (1) is $-j+O_p(1)$.

We give the complex boundary values for these same ratios. Let $\tau>0$ be the Gaussian type of the marked degree-90 section in its additive coordinate and put
$$
 A_k=\frac{h_{2k}^2}{(2k)!(2\tau)^{2k}},\qquad
       m_C=\lim_{X\to\infty}X^{-1}\sum_{k\le X}A_k>0 .
$$
The [angular second-moment formula](../notes/2026-12-10-the-second-moment-in-every-fixed-angular-progression-and-a-common-denominator-of-the-original-cm-inverse-jet.md) gives equidistribution of $A_k$ on $3\widehat{\mathbf Z}$ with mass $m_C$. The [finite Fock Gram bound](../notes/2026-12-10-finite-fock-gram-bounds-on-simultaneously-growing-native-progressions-of-the-original-theta-moments.md), with a single vector, gives $O(X/B)$ for its sum in a class of modulus $B\le\exp(c\sqrt{\log X})$: apply that bound at $n=2k$ using the common modulus with 6 and shrink $c$ if necessary. Use normalized Haar measure on $3\widehat{\mathbf Z}$. For $t>0$ define
$$
          G_t(T)=\sum_{k\ge1} A_k B(k)^t T^k .
$$
For every finite additive character $\omega$ one has
$$
   \lim_{y\uparrow1}(1-y) G_t(\omega(1)y)
          =m_C\int_{3\widehat{\mathbf Z}} B(x)^t\omega(x)\,dx.     \tag{2}
$$
In particular the trivial value is positive. At every primitive $p^j$-th root for each retained inert $p$ the limit is a strictly negative real number. Its precise decay as $j\to\infty$ at fixed $p$ is
$$
        -m_C K_{p,t}\frac{p(1-\eta)}{p-\eta}
                    \left(\frac{\eta}{p}\right)^j+O_{p,t}(p^{-2j}),
      \qquad \eta=(1-1/p)^{2t},\qquad K_{p,t}>0.                   \tag{3}
$$
Consequently $G_t$ has the unit circle as a natural boundary, already using just one retained inert prime.

For (2) first truncate the primes and the exponents in $-\log B$. For Haar measure its mean is finite by summing $(1+1/(q-1))\gcd(3,(q+1)/2)/((q+1)/2)$ against $-2\log(1-1/q)$. Thus $B>0$ almost everywhere. For the actual Fock mass we record the tail estimate. Put $H=\exp(c_0\sqrt{\log X})$ within the progression range and $P=H^{1/10}$. The contribution from primes $q>P$ to $-\log B(k)$ tends to zero uniformly for $k\le X$. Indeed it is at most a constant times
$$
 \sum_{\substack{m\mid2k\\m>P}}\frac1m+\frac{\log X}{P\log P}.
$$
For $\varepsilon=1/\log\log(2X)$ the divisor sum is at most $P^{-\varepsilon}\prod_{\ell\mid2k}(1-\ell^{-1+\varepsilon})^{-1}$. The product over primes $\ell\le\log(2X)$ is at most a fixed power of $\log\log(2X)$ by the harmonic prime sum; at most $\log(2X)/\log\log(2X)$ larger prime factors each have $\ell^{-1+\varepsilon}\le e/\log(2X)$. This proves the uniform assertion. For $q\le P$, write $1+v_qk=\sum_{a\ge0}1_{q^a\mid k}$. For $(q+1)q^a/2\le H$ the progression estimate bounds each normalized sum by $O(1/((q+1)q^a))$. After multiplication by $O(1/q)$, the part with $q>Y$ is $O(\sum_{q>Y}q^{-2})$. In the remainder $q^a\ge H/P$ up to an absolute factor. All these indices are divisible by $q^{e_q}$ for an exponent with $H/(2P^2)\le q^{e_q}\le H/P$ (take the largest power at most $H/(2P)$). Their normalized Fock mass is therefore $O(P^2/H)$ by the same progression bound. Even after allowing $\log X$ exponents and summing with weights $O(1/q)$ this tends to zero. This also proves convergence of the weighted logarithmic means. Since $|e^{-tu}-e^{-tv}|\le t|u-v|$ for $u,v\ge0$, finite progression equidistribution gives the same assertion for $B^t$ and its product with a character. Abel summation gives (2).

For (3), condition on $v_p(x)=s$. In the independent coordinates away from $p$, set $I_p=1_{(p+1)/2\mid x}$. In the product of the factors with $q\ne p$ allow all the $p$-divisibility conditions on $(q+1)/2$ to hold, and call this limiting product $V_\infty$. This product is positive almost everywhere: if $(q+1)/2=p^a m$ with $(m,p)=1$, the remaining divisibility condition has probability at most $3/m$, while $v_q x$ is independent of it with mean $1/(q-1)$. The sum of the expected absolute logarithms is bounded by a constant times $\sum_{a\ge0}p^{-a}\sum_{m\ge1}m^{-2}$. The same sum with $a>s$ is $O_{p,t}(p^{-s})$. It bounds in $L^1$ the difference of the actual product with the limiting one, by the same exponential Lipschitz inequality. Thus the conditional means are
$$
 M_s=K'_0+K_{p,t}\eta^{s+1}+O_{p,t}(p^{-s}),\qquad
 K_{p,t}=\mathbb E[I_p V_\infty]>0,\quad K'_0=\mathbb E[(1-I_p)V_\infty].
$$
Here $V_\infty$ includes exponent $t$. Every factor is nonincreasing in $s$ at fixed outside coordinates. The $p$-factor decreases strictly wherever $I_p=1$ and the outside product is positive, so $M_{s+1}<M_s$ at every $s$. The average of a primitive additive character of conductor $p^j$ is zero on $v_p(x)<j-1$, equals $-1/(p-1)$ on the shell $v_p(x)=j-1$, and equals one on $v_p(x)\ge j$. Its integral is therefore
$$
 p^{-j}\left((1-1/p)\sum_{a\ge0}p^{-a}M_{j+a}-M_{j-1}\right).
$$
This proves strict negativity and, on summing the geometric series, (3). For all retained primes and fixed $t$ with $\eta>p^{-1}$ the displayed main term dominates the error; strict negativity itself holds for every $p,t$ above.

There is also a linear form with an exact prime-power formula. Replace $B^t$ by $\log B$ on the right of (2), and use $A_k\log B(k)$ on the left. Write $d_q=(q+1)/6$ for the retained inert primes. The result, divided by $m_C$, is
$$
  \frac{2\log(1-1/p)}{d_p}\frac{p^{1-j}}{p-1}
   +2\!\!\sum_{\substack{q\ne p\ {\rm retained\ inert}\\p^j\mid d_q}}
       \frac{\log(1-1/q)}{d_q}\frac{q}{q-1}.                      \tag{4}
$$
Indeed a divisibility indicator for $d_q q^a\mid x/3$ has normalized character integral $1/(d_q q^a)$ if $p^j$ divides that modulus, and zero otherwise. The second sum has size $O_p(p^{-2j})$ by writing $d_q=p^j m$. The complex angular residues thus recover the logarithm of the marked local Euler ratio at each retained $p$. The local equivalence in (1) still requires the native derivative of the curve.