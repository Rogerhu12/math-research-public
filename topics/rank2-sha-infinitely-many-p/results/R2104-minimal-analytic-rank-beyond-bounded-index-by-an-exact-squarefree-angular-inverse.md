# R2104 — Minimal analytic rank beyond bounded index by an exact squarefree angular inverse

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md)。以下保留全部证明正文。

# Minimal analytic rank beyond bounded index by an exact squarefree angular inverse

Use the setting, notations and conventions of [the bounded-index calculation](../notes/2026-12-11-uniform-minimal-analytic-rank-on-every-bounded-index-tame-orbit-at-all-prime-power-conductors.md), in particular $K=\mathbf Q(\sqrt{-3})$, $P=p^k$, $k\ge1$, $L=\log P$, and the self-dual arithmetic character
$$
 \Psi((z))=z\,\epsilon(z)\beta(z),\qquad
 \beta\in\widehat{G}_{p,k},\qquad G_{p,k}=(\mathcal O_K/P)^\times/(\mathbf Z/P)^\times .
$$
Here the old part $\epsilon$ belongs to a fixed finite list, $\Psi((m))=m\chi_K(m)$ for positive rational integers prime to the conductor, and the conductor is the full $\mathfrak f p^k$. The unit compensation is imposed on the product. We use $H(g)$ for height and $h_0$ for $|\ker\beta|$.

**Theorem.** Fix $0<\delta<1/3$. For every sufficiently large $p$ of either splitting type, every such character with $h_0\le P^\delta$ satisfies
$$
 \operatorname{ord}_{s=1} L_K(\Psi,s)=
    \begin{cases}0&\text{for sign }+1,\\1&\text{for sign }-1.\end{cases}       \tag{1}
$$
This includes every possible tame part if $k\ge4$ (take any fixed $1/4<\delta<1/3$). Indeed full conductor then forces order $p^{k-1}$ on the principal units. It gives both signs for each splitting type, including pure wild characters with the compatible old part. At $k=1,2,3$ it allows growing kernels. We allow all fixed old suborbit conditions of the bounded-index calculation.

The main device is a polynomial supported on squarefree products of **sets of primes**, which can cancel every nonconstant short angular coefficient exactly. For a first derivative there will also be single prime powers. We estimate those separately.

## 1. Orbit averages on large and small supports

Use the exponent average of the bounded-index calculation with fixed $D$, writing $\mathbf E$ for this average. The group of directions is free on one oriented ideal over each split prime $\ell\nmid pN\mathfrak f$, and $H(g)^2=\prod\ell^{|g_\ell|}$. Let $z_g$ be any primitive generator for the corresponding integral ideal. There are no ramified directions, since the conductor excludes the ramified prime. We use variables $x_\ell$ of modulus one for the phases of the local coefficients of the various conjugate forms. Specifically, if $\alpha_\ell$ denotes the central coefficient $\Psi(\mathfrak l)/\ell$ for one orientation, define $x_\ell$ at exponent $a$ to be $\Psi_a(\mathfrak l)/\Psi(\mathfrak l)$. For the opposite orientation the coefficient is the conjugate. Denote
$$
         b(g)=\prod_{g_\ell>0}\alpha_\ell^{g_\ell}
                \prod_{g_\ell<0}\bar\alpha_\ell^{-g_\ell},
 \qquad A(g)=\mathbf E x^g,\qquad |b(g)|=1/H(g).
$$
In particular the order bound (5) there gives
$$
       |A(g)|\le C_D/\varphi(t),\qquad t=\operatorname{ord}\beta(z_g),
$$
and we can restrict to $t\mid D\operatorname{rad}(p(p-\chi_K(p)))$. Here one can take any associate since the old-unit factor is fixed. We always sum only over these divisors, whose number and sum of $t/\varphi(t)$ are $P^{o(1)}$. Write $N_t(T)$ for the count up to height $T$ admitting some associate with $\beta(z_g)^t=1$. The primitive-line count (6) there reads
$$
                N_t(T)\ll P^\delta t(1+T^2/P).                         \tag{2}
$$
All $o(1)$ exponents below are uniform in $k$.

Fix $a_0=1/100$, $Z=P^{a_0}$, $Y=\sqrt Z$ and $Q=P^{2/5}$. For some $c_1>0$ we have
$$
 \sum_{Y<H(g)\le Q} C^{\omega(H(g)^2)}\, |A(g)|/H(g)
                                \ll_C P^{-c_1}                        \tag{3}
$$
for every fixed $C\ge1$. In fact at $T=P^\tau$, $a_0/2\le\tau\le2/5$, take $h$ equal to either of the two integers surrounding $1/(2\tau)$. In an orthant of the signed prime coordinates, $h$-fold products of the directions counted by $N_t(T)$ remain primitive and eligible at height $T^h$. With signs fixed, their ordered factors are specified by their ordered rational norms. Thus each product has multiplicity at most $\tau_h(m)$ at norm $m\le T^{2h}$. To restore all signs, independent random choices retain each input with probability at least $2^{-\omega(H(g)^2)}$. These losses and the weight involving $C$ are $P^{o(1)}$ since $h$ is bounded. This gives
$$
           N_t(T)\ \le\ t^{1/h}P^{(\delta+(2h\tau-1)_+)/h+o(1)}.
$$
For $j\le 1/(2\tau)\le j+1$, the two exponents to compare with $\tau$ are $\delta/j$ and $2\tau-(1-\delta)/(j+1)$. Their minimum minus $\tau$ is at most
$$
       \tfrac12\big(\delta/j-(1-\delta)/(j+1)\big)<0
$$
since $\delta<1/3\le j/(2j+1)$. This also holds at interval endpoints using the indicated $j,j+1$. The gap is uniform because $1\le j\le100$. Sum with the weight $1/\varphi(t)$ over $t$ and then in dyadic shells to obtain (3).

We also need the much shorter estimate
$$
     \sum_{\ell^{m/2}\le Y,\ m\ge1}
             (\log\ell)\ell^{-m/2}|A(\mathfrak l^m)|=o(L),             \tag{4}
$$
where $\mathfrak l^m$ means its direction. It holds in both orientations. To prove it write $u=\log T\le L/200$ for the upper endpoint of a dyadic interval of heights. At any fixed exponent $m$ the count for $t$ up to $T$ is at most
$$
           C h\, t^{1/h}\exp(\delta L/h),
                \qquad h=\lfloor L/(2u)\rfloor .
$$
Indeed the multiplicity of a product of $h$ such directions is at most $h!$, and $T^{2h}\le P$ in (2). No orientation loss is needed when estimating one of the two fixed orientations. There are $O(1+u)$ possible $m$. For $u\le\sqrt L$ we have
$$
              \sum_t t^{1/h}/\varphi(t)\ll_D (\log L)^{C_0}.
$$
This follows by separating primes up to $L^2$ and above $L^2$: on the first range $\ell^{1/h}$ is bounded and Mertens' bound applies, while the latter range has $O(L)$ primes each giving an Euler factor $1+O(L^{-2+o(1)})$. For $u\ge\sqrt L$ the same sum is at most $\exp(O(L^{1/10}))$, using $1/h\le1/99$ and even summing $O(\ell^{-1+1/99})$ over all integers up to $L^2$.

For $T\le L^{4/5}$ use $|A|\le1$ and the trivial $O(T^2)$ count, giving a total $O(L^{4/5}\log L)$. For $T>L^{4/5}$ and $u\le\sqrt L$ use $\delta L/h\le .70u$. The bound on a shell, including the logarithm and the possible $m$, is
$$
          \ll L(1+u)^2(\log L)^{C_0} e^{-.30u}.
$$
The dyadic sum is $o(L)$. The same argument above $\sqrt L$ still works with the larger divisor sum, since $\delta L/h\le .70u$ throughout. One may truncate the last shell at $Y$ in each range. This proves (4).

## 2. The inverse polynomial and cutoff

Use the finite angular polynomial
$$
  U_\ell(x)=\frac{2/\ell-\alpha_\ell x_\ell-
                   \bar\alpha_\ell x_\ell^{-1}}{1-1/\ell},\qquad
  M(x)=\sum_{\substack{d\le Z^2\ {\rm squarefree}\\
                \ell\mid d\ \Rightarrow\ \ell\le Y^2\ {\rm eligible}}}
                              \prod_{\ell\mid d} U_\ell(x)
                    =\sum_v m(v)x^v .                                \tag{5}
$$
Only eligible split primes are used. The support satisfies $H(v)\le Z$. By multiplying the sums of the three absolute coefficients,
$$
  \sum_v|m(v)|\le\sum_{d\le Z^2} C^{\omega(d)}d^{-1/2}
                       \le ZP^{o(1)} .
$$
For each $u$ there is also a relative bound
$$
     \sum_v |m(v)b(v^{-1}u)|\ \ll\
         (\log P)^C C^{\omega(H(u)^2)} / H(u).                        \tag{6}
$$
Indeed remove the squarefree-product cutoff after taking absolute values inside each term of (5). Outside the support of $u$ the local relative mass, including the option of omitting the prime, is $1+O(1/\ell)$, and on the support it is $O(1)$ because the change to $b$ from one exponent step costs at most $\sqrt\ell$.

As in (12)–(13) of the bounded-index calculation write $\mathcal L$ for $L_K(\Psi_a,1)/2$ or $L'_K(\Psi_a,1)/(2L)$ according to the common sign. Then
$$
         \mathbf E M\mathcal L
          =\sum_{u} A(u)\sum_v m(v)b(v^{-1}u)
                 S(cH(v^{-1}u)^2/P),\qquad c=2\pi/\sqrt{3N\mathfrak f}.      \tag{7}
$$
Here $S(t)$ is the sum of $\chi_K(m)W_\pm(tm^2)/m$ over positive $m$ prime to $pN\mathfrak f$, with $W_+(x)=e^{-x}$ and $W_-(x)=L^{-1}\int_1^\infty e^{-rx}\,dr/r$. For $Y<H(u)\le Q$ the total in (7) is $o(1)$ by (3), (6) and boundedness of $S$. Above $Q$, fix $v$ and work with $g=v^{-1}u$, so $H(g)>Q/Z$. Eligibility of $u$ for $t$ puts the residues of primitive generators of $g$ in at most $6P^\delta t$ classes: the rational factors removed from a product are units modulo $P$, and one may take all associates. Thus (2) applies to the translate. With $|S(cT^2/P)|\ll e^{-cT^2/(2P)}$ this range costs at most
$$
              P^{\delta+o(1)} Z\big(Z/Q+P^{-1/2}\big)=o(1).           \tag{8}
$$

Write $s_0=\sum\chi_K(m)/m$ and $s_1=\sum\chi_K(m)(\log m)/m$ with these same exclusions. They are uniformly bounded by the partial sums estimate there, and $s_0$ is bounded below by a fixed positive constant. For $H\le YZ$ we have
$$
 S(cH^2/P)=
   \begin{cases}
     s_0+O(P^{-1/5})&(+),\\
     s_0+L^{-1}\big((- \gamma_{\rm E}-\log c)s_0-2s_1
                            -2s_0\log H\big)+O(P^{-1/5})&(-).
   \end{cases}                                                       \tag{9}
$$
Indeed sum to $m\le P^{1/4}$ and use $e^{-x}=1+O(x)$ or $\int_1^\infty e^{-rx}\,dr/r=-\gamma_{\rm E}-\log x+O(x)$ at these arguments. The discarded tails, including those of the two unsmoothed sums with their respective multipliers, are $O(P^{-1/4})$ by partial summation. Inserting (9) for $H(u)\le Y$ costs $o(1)$ by (6) and the $O(Y^2)$ direction count.

## 3. Exact short coefficient calculation

For each eligible prime form the absolutely converging Laurent series for real $s$ near zero
$$
 B_{\ell,s}(x)=1+\sum_{j\ge1}\ell^{-js}
                \big(\alpha_\ell^j x_\ell^j+\bar\alpha_\ell^j x_\ell^{-j}\big).
$$
For a fixed short $u$ write $C_s(u)$ for the convolution of $M$ with the coefficients $b(g)H(g)^{-2s}$, taken at $u$. Only the finite set of primes $\ell\le Y^2$ is needed since $H(u)\le Y$. At each such prime we have
$$
        (1+U_\ell)B_{\ell,0}=1 .
$$
In computing **both** $C_0(u)$ and $C'_0(u)$ we may replace $M$ by the entire product of $1+U_\ell$ over the eligible primes up to $Y^2$. Indeed the constant coefficient of $U_\ell B_{\ell,0}$ is zero. In the expansion in subsets a contributing subset can therefore contain only primes supporting $u$ and at most one further prime where a derivative was taken. Its squarefree product is at most $H(u)^2 Y^2\le Z^2$. This is why (5) has two different cutoffs.

In particular $C_0(u)=1_{u=1}$. Differentiating the full local products gives
$$
 C'_0(u)=
   \begin{cases}
     \sum_{\ell\le Y^2\ {\rm eligible}}
                    2\log\ell/(\ell-1)&u=1,\\
     -(\log\ell)b(u)&u=\mathfrak l^{\pm m},\quad m\ge1,\\
     0&\text{otherwise}.
   \end{cases}                                                       \tag{10}
$$
For instance at exponent $m>0$, after factoring out $b(u)\log\ell$, the numerator of the differentiated product is $-m(1+\ell^{-1})+(m-1)+(m+1)/\ell$ with denominator $1-\ell^{-1}$. The constant term has the two positive neighboring contributions. Equations (4) and (7)–(10) now imply
$$
   \mathbf E M\mathcal L =
   \begin{cases}
         s_0+o(1)&(+),\\
         s_0\left(1+\dfrac1L
           \displaystyle\sum_{\ell\le Y^2\ {\rm eligible}}
                        \dfrac{2\log\ell}{\ell-1}\right)+o(1)&(-).
   \end{cases}                                                       \tag{11}
$$
In particular at least one conjugate has the claimed minimal analytic rank. The polynomial need not be positive. The algebraicity and Gross–Zagier argument of Section 4 of the bounded-index calculation transfers nonvanishing to every member of the original coefficient orbit, proving (1).

At the endpoint $\delta=1/3$ the product bound used in (3) loses its power saving at $T=P^{1/3}$. At $\delta=1/2$ even the large-height estimate (8) would need a change. The conclusion concerns the actual finite characters in the theorem. It does not control the missing augmentation order of the original Selmer problem.
