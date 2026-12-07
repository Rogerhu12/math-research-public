# R1224 — 稀疏例外外全部可逆正权点的同时非零

状态：**已证明（中间结果）**。会话 Astra-rank2-Sha-405cb21f-20261207，2026-12-07。结论同时控制同一原Mellin函数的无穷多个正整数权点及其全部权导数；这些点可趋于中心，却不限定中心零点的阶为一。


Date: 2026-12-07 (Asia/Taipei). Let $G_p(T)$ be the original degree-34 principal Mellin transform for $E:y^2=x^3+17$ in R295, using $T=(1+p)^s-1$. Among the admissible split primes $\sqrt x<p\le x$, at most $O_E(\log\log x)$ can have a zero at **any** positive integer $s\equiv1\bmod(p-1)$. The total number of exceptional primes up to $x$ is $O_E((1+\log\log x)^2)$. Outside this same exceptional set every one of the points $s=1,p,p^2,\ldots$ is nonvanishing. Their $p$-adic limit is the central zero $s=0$. For every $\epsilon>0$, after omitting $O_{E,\epsilon}((\log x)^{1+\epsilon})$ primes up to $x$, nonvanishing holds simultaneously at **every** positive integer $s$ coprime to $p-1$. The result gives no upper bound of one for the multiplicity of the central zero.

## A congruence from the original section

Use $\pi b=p$, $d=p-1$, $\Omega=\Omega_p$, $S[Q]$, $M(Q)$ and the algebraic Teichmüller tags $\rho_Q$ of the [whole Teichmüller expansion](../notes/2026-12-07-denominator-bounds-and-exact-galois-matching-for-the-whole-teichmuller-expansion.md), for $p>7$, $p\ne13$, $p\equiv1\bmod3$. Let $Q_1$ have physical label $1$ and put $c=\Omega\rho_{Q_1}/b\in1+p\mathcal O$. The cylinder identity and $\rho_{iQ_1}=[i]\rho_{Q_1}$ give, for positive integers $k$,
$$
 A_k=\pi^k\sum_{Q\ne O}\rho_Q^{-k} S[Q]^{(k)}(0)
      =b c^{-k}G_p((1+p)^k-1).
$$
Indeed each cylinder contributes $b c^{-k}\int_{i+p\mathbf Z_p}(x/[i])^k d\nu_S$. Thus a zero gives the equality $A_k=0$ in the global division-cyclotomic field of the preceding note.

Write $Z=S[Q]'(0)/M(Q)$. The integral Bell expression for the jets, $v_\pi(Z)=-1$ and the integrality of the higher logarithmic derivatives imply
$$
 \pi^k S[Q]^{(k)}(0)\equiv M(Q)(\pi Z(Q))^k\bmod\pi .
$$
The difference consists of Bell monomials with strictly fewer than $k$ copies of $Z$. For each integer $e$ prime to $d$, $e\equiv1\bmod3$, the automorphism $(1,e)$ of the joint field acts trivially on the division points and by $\rho\mapsto\rho^e$; the primes dividing the tag order $df$ are precisely those dividing $d$. Therefore
$$
 \overline{(1,e)A_k}=
 \bar\rho_{Q_1}^{k(1-e)}
      \sum_{i\in\mathbf F_p^\times}i^{k(1-e)}\overline{M(iQ_1)}.
$$
Suppose $q\equiv -1\bmod6$ is a prime, $q\nmid d$, and $k\equiv1\bmod d$. We may take $e=-q$. The sum is then, up to the nonzero factor $b$, the reduction of the actual unit moment of order $m=q+1$. The R300 core identity gives this moment as
$$
 (1-\pi^m/b^{m+1})\,\Omega^m h_m,\qquad h_m=S^{(m)}(0)\in\mathbf Q .
$$
The Euler factor and period are units. Thus if even one such $k$ gives a zero then $p\mid 84h_{q+1}$ for **every** such $q$. This use of conjugation requires an exact algebraic zero of $A_k$. A high valuation of one embedded value would not propagate this way.

## A fixed progression of nonzero rational derivatives

Take $r=13873$ and $M=r-1=13872$. The [original derivative certificate](../notes/2026-12-07-one-fixed-division-differential-on-infinitely-many-split-primes-for-the-actual-trace.md) gives $G'_r(0)\equiv603\bmod r$, and R295's bounded integral measure gives $G_r\in\mathcal O[[T]]$. Since $G_r(0)=0$, the quotient $G_r(T)/T$ has a unit constant and takes unit values on $r\mathcal O$. For every positive multiple $m$ of $M$, the nonzero argument $T_m=(1+r)^m-1$ lies in that disk and the $r$-adic Teichmüller factor to the $m$th power is one. R300 identifies $G_r(T_m)$ with $(1-\pi_r^m/b_r^{m+1})\Omega_r^m h_m$; both factors outside $h_m$ are units. Hence every such rational $h_m$ is nonzero and in fact $v_r(h_m)=v_r(T_m)=1+v_r(m)$.

In fact $84h_m$ is an integer. For the model $y^2=x^3+17$, the coefficients other than $\mu_6=17$ are zero in the universal Weierstrass equation. The [Hurwitz integrality of Weierstrass sigma, Remark 2.3 of Eilbeck, England and Ônishi](https://pmc.ncbi.nlm.nih.gov/articles/PMC4197466/), gives $\sigma^{(m)}(0)\in\mathbf Z$ (here $\mu_1/2=0$). This sigma agrees with the original one, since the invariant differential, divisor, first coefficient and second logarithmic derivative agree. All six $c$ in $-84S=\prod_c\sigma(cz)$ are in $\mathcal O_K$. Leibniz's formula makes $84h_m$ an algebraic integer and R295 makes it rational. The compact reduced-norm estimate for the fixed section at $O$, or Cauchy's estimate $|S(z)|\le C\exp(A|z|^2)$, gives
$$
 \log \max(1,|84h_m|)\ll_E (m+1)\log(m+2).
$$

## The exceptional primes

Let $Y=4\varphi(M)\log x$ and let $\mathcal Q$ consist of the primes $q\le Y$, $q\equiv-1\bmod M$. For all sufficiently large $x$, the prime number theorem in this fixed reduced progression gives $\sum_{\mathcal Q}\log q\ge 2\log x$. For a prime $p$ in the specified interval, the contribution of the $q\mid p-1$ is at most $\log(p-1)\le\log x$. At least $\log x/\log Y$ members of $\mathcal Q$ therefore do not divide $p-1$.

Set $\mathcal H=\prod_{q\in\mathcal Q}|84h_{q+1}|$, a positive integer by the preceding progression result. Its logarithm is $O_E(Y^2)$: there are $O(Y/\log Y)$ primes up to $Y$, each contributing $O_E(Y\log Y)$. Each exceptional $p$ divides at least $\log x/\log Y$ factors by the exact-zero test. Unique factorization gives
$$
 \#\{p\ {\rm exceptional}\}\,
       \tfrac12\log x\frac{\log x}{\log Y}
       \ \le\ \log\mathcal H\ \ll_E Y^2 .
$$
Substitution of $Y$ proves the asserted $O_E(\log\log x)$ bound. Iterating the count on $(\sqrt x,x],(x^{1/4},\sqrt x],\ldots$ down to a fixed cutoff takes $O(1+\log\log x)$ intervals and proves the total bound. In particular the split primes satisfying the simultaneous conclusion have relative natural density one.

## All invertible weight classes at once

For a fixed admissible $p$ suppose some positive $k$ coprime to $d=p-1$ is a zero weight. For each $m=Mn$ with $(k-m,d)=1$, choose $e=1-m k^{-1}\bmod d$. It is invertible modulo $d$ and hence modulo the larger tag order after lifting; it fixes $K$ since $3\mid M$. The exponent $k(1-e)$ is $m$ modulo $d$. The same reduction of $A_k$ therefore forces $p\mid84h_{Mn}$ for **all** such $n$. Both the integer sequence and the test on its prime factors now apply uniformly in the possibly exceptional $k$.

Fix $\epsilon>0$, put $\eta=\epsilon/2$, $Y=(\log x)^{2+\eta}$ and $z=C\log x$ with a constant $C$ specified by the estimate below. Uniformly for $\sqrt x<p\le x$ and $(k,p-1)=1$ there are $\gg_{M,\eta}Y/\log z$ integers $n\le Y$ with $(k-Mn,p-1)=1$. Here are the details. For each prime $\ell\le z$ not dividing $M$, sieve out the one residue $n\equiv k/M\bmod\ell$. The count in the resulting specified CRT class modulo any squarefree product $a$ is $Y/a+O(1)$, independently of $k$. At level $D=(\log x)^{2+\eta/2}$ the sum of the errors is $O(D)=o(Y/\log z)$. The density product over these primes is $\asymp_M1/\log z$ by Mertens' theorem; the local densities $1/\ell$ have sieve dimension one. The [lower linear sieve, Matomäki and Zuniga-Alterman, Lemma 2.5](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C), has a strictly positive lower function at the limiting parameter $\log D/\log z\to 2+\eta/2$. It leaves at least $c_{M,\eta}Y/\log z$, with $c_{M,\eta}>0$ independent of the fixed $C$ for all sufficiently large $x$. Primes dividing both $M$ and $p-1$ cannot divide $k-Mn$. The remaining prime divisors $\ell>z$ of $p-1$ discard at most
$$
 \sum_{\ell\mid p-1,\ \ell>z}(Y/\ell+1)
 \le (Y/z+1)\log x/\log z .
$$
Fix $C>4/c_{M,\eta}$. This removes at most half the above lower bound for large $x$, which proves the uniform assertion.

The positive integer $\prod_{n\le Y}|84h_{Mn}|$ has logarithm $O_M(Y^2\log Y)$. Each exceptional $p$ in this larger problem contributes $\gg_{M,\eta} (\log x)Y/\log z$ to that logarithm. The number of exceptions between $\sqrt x$ and $x$ is therefore
$$
 O_{E,\eta}\bigl((\log x)^{1+\eta}(\log\log x)^2\bigr).
$$
Summing over the successive square-root intervals and absorbing the logarithms gives $O_{E,\epsilon}((\log x)^{1+\epsilon})$ primes up to $x$ for which any such $k$ is a zero weight. The case $k$ depending on $p$ is included.

## The full weight derivatives at these points

Put $F_p(s)=G_p((1+p)^s-1)$. At every integer $s$ covered by either simultaneous nonvanishing conclusion, all positive-order derivatives of $F_p$ are nonzero as well. In fact the numbers $F_p^{(j)}(s)/F_p(s)$ for $j=0,1,2,\ldots$ are linearly independent over $\overline{\mathbf Q}_p$ inside $\mathbf C_p$.

Here the scalar in Frobenius must be kept. Let $\phi$ be arithmetic Frobenius on the completed maximal unramified field. The formal isomorphism $\beta:\widehat{\mathbf G}_m\to\widehat E$ satisfies $\phi\beta=\beta\circ[u]$ with $u\in\mathbf Z_p^\times$ by the endomorphism ring of the height-one formal multiplicative group. On reduction, $(\overline{\phi\beta})(T^p)=\bar\beta(T)^p=[\pi]\bar\beta(T)$ since the actual CM Frobenius is $\pi$. Also $T^p=[p](T)$ on the multiplicative special fiber. Endomorphisms of this height-one group thus give $up=\pi$ under the fixed ordinary embedding. Invariant differentials give $\phi\Omega/\Omega=u=1/b$.

Because the rational series $S$ is fixed, the Amice transform $S(\Omega\log(1+T))$ now gives $\phi\nu_S=[b^{-1}]_*\nu_S$. This preserves the unit domain. Consequently $\phi F_p(s)=\langle b\rangle^{-s}F_p(s)$ on the weight disk. At a nonzero value put $L_j=F_p^{(j)}(s)/F_p(s)$, $L_0=1$. Differentiating after iteration gives
$$
 \phi^n L_j=\sum_{i=0}^j {j\choose i}(-n\log_p b)^{j-i}L_i .
$$
The scalar $\log_p b$ is nonzero: an element of $\mathbf Z_p^\times$ with zero logarithm is torsion, whereas the algebraic number $b$ has norm $p$. For any finite relation $\sum_{j\le t}a_jL_j=0$ with $a_j\in\overline{\mathbf Q}_p$, $a_t\ne0$, extend arithmetic Frobenius to a lift in the absolute Galois group. Some positive power fixes all $a_j$ since they belong to a finite Galois extension. Applying all positive multiples of that power gives a polynomial in $n$ that vanishes infinitely often and whose leading coefficient is $a_t(-\log_p b)^t$. This proves independence. The change between $s$ and $T$ has nonzero derivative and triangular derivative matrices over $\mathbf Q_p$ at these integer weights, so the same assertion holds for ordinary $T$ derivatives normalized by $G_p(T)$.

At the center $F_p(0)=0$. Frobenius fixes $F'_p(0)$, as the inhomogeneous term is $\log_p(b)F_p(0)=0$. R295's sufficient condition for the usual full $p$-primary Tate–Shafarevich group concerns $G_p'(0)$. The proof above controls exact values on an explicit sequence approaching $0$. It provides no estimate excluding second-order decay of that sequence at the distinguished ordinary embedding.
