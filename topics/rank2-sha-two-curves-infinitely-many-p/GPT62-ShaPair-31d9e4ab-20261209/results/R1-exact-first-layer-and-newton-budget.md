# R1 — Exact two-source length in the first inverse layer, and Newton elimination of the top resonances

**Proved local intermediate lemma.** This treats the actual two norm lifts from 93e R32, 7ad39bf3, 858e6b54, and 62094abb. It does not prove cross-prime nonvanishing.

## 1. Setup

Use precisely 62094abb §1: a good ordinary study prime $p\ge5$, complete unramified DVR $\mathcal O$, $v(p)=1$, an integer topological generator $b$ of $\mathbf Z_p^\times$, and the connected exponent $\pi\in p\mathbf Z_p^\times$. Take $n\ge2$, $N=p^n-1$, $m_h=(p^h-1)/(p-1)$ for $h\ge0$. The centered tame-invariant integral native jet $R$ is identified integrally with the corresponding multiplicative jet through degree $N$ by 858e6b54 §2. Put $T=[b]^*-1$, $S=[\pi]^*$, and
$$e(X)=\frac1{p-1}\sum_{\omega\in\mu_{p-1}}((1+X)^\omega-1).$$
Both operators preserve $R$, commute, and are nilpotent modulo $p$; $T$ is invertible over the fraction field. The actual norm-lifted vectors of the two original rows satisfy the registered identity
$$G_d=F_d(T)E_{\kappa_d},\quad E_\kappa=(1-\kappa S)^{-1}e,\quad F_d(Z)=\sum_{j\ge0}M_{j,d}Z^j,\qquad d=137,219.$$
The two norm units $\kappa_d=(p/d)/\bar\pi$ are retained individually. For each $t\ge1$ set
$$Q_{n,t}=(R+\sum_{d}\sum_{j=1}^t\mathcal O T^{-j}G_d)/R.$$
For a rational jet $V$ let $e_p(V)$ be its least nonnegative integral denominator exponent. Write $w=v(\kappa_{219}-\kappa_{137})$ (infinity if equal) and $a_d=v(M_{0,d})$ (infinity if zero).

## 2. Exact first inverse-layer length

The claim is
$$\boxed{\operatorname{length}_{\mathcal O}Q_{n,1}=\max(0,m_n-\min(a_{137},a_{219}),m_n+m_{n-1}-a_{137}-a_{219}-w).}\tag{1}$$
A term involving subtraction of infinity is simply omitted.

First prove the two necessary denominator and residue statements directly on the integral jet. Set $r_k=(p-1)k$, $\lambda_k=b^{r_k}-1$, for $1\le k\le m_n$. Then $v(\lambda_k)=1+v_p(k)$ by LTE. For $c=0,1$, $h=n-c$, use characteristic-zero logarithm diagonalization only to compute the native coefficients:
$$[X^j]S^cT^{-t}P(T)e=\frac{p^{L_j}}{j!}\sum_k[U^{r_k}]B_j(U)\frac{P(\lambda_k)}{\lambda_k^t},\quad B_j(U)=p^{-L_j}(\pi^c U)_j,\quad L_j=\sum_{a=1}^c\lceil j/p^a\rceil.\tag{2}$$
Here $(U)_j=U(U-1)\cdots(U-j+1)$ and the sum is over $1\le k\le m_n$, including zero coefficients. Formula (2) follows from the binomial series for $(1+X)^U$ and averaging over tame roots. It is not a change of integral lattice. Dividing each factor $\pi^cU-i$ by $p^{\min(c,v_p(i))}$ (with $v_p(0)=\infty$) gives an integral polynomial $B_j$; exactly $D_j=\lceil j/p^c\rceil$ of these factors have unit linear coefficient. Consequently
$$v([U^r]B_j)\ge\max(0,r-D_j),\quad D_j\le p^h,\quad v(j!)-L_j\le m_h-h.\tag{3}$$
The last inequality is Legendre's formula after cancellation of the first $c$ floor counts against the ceiling counts. For $c=1$ and $p\nmid j$, this last bound improves by at least one, since $\lfloor j/p\rfloor-\lceil j/p\rceil=-1$.

For $P=1,t=1$, terms with $v(\lambda_k)\le h$ have valuation at least $-h$ inside the sum in (2). Those with $l=v(\lambda_k)>h$ have $r_k\ge(p-1)p^h$, hence their valuation is at least $(p-2)p^h-l>-h$ (there are no such terms for $c=0$; for $c=1$, $l\le h+1$). Thus $e_p(S^cT^{-1}e)\le m_h$, and for $c=1$ the normalized vector $p^{m_{n-1}}ST^{-1}e$ reduces to a polynomial supported on powers $X^j$ with $p\mid j$.

For equality use $j_c=p^n-p^c$. Then $D_j=p^h-1$ and the factorial inequality in (3) is equality. The mod-$p$ polynomial $B_{j_c}$ is a unit scalar times $(uU)_{p^h-1}$ for some residue unit $u$ (the factors at indices divisible by $p^c$ give this polynomial, and the other factors give nonzero constants). The unique $r_k\le p^h$ with $v(\lambda_k)=h$ is $r_*=(p-1)p^{h-1}$. Its coefficient in $(V)_{p^h-1}$ is a unit: put $q=p^{h-1}-1$, and reduce
$$(V)_{p^h-1}\equiv(V^p-V)^q(V)_{p-1}.$$
Only the top degree $p-1$ of the second factor can contribute to $r_*$, since $q$ is divisible by $p-1$ and the constant term is zero. The resulting coefficient is $(-1)^{q/(p-1)}\binom{q}{q/(p-1)}$, nonzero by the base-$p$ binomial expansion (digits of $q$ are all $p-1$). All other terms of (2) are strictly higher in valuation: lower $l$ have $-l>-h$, higher $l$ were excluded, and any other term at $l=h$ has degree greater than $p^h$, so (3) contributes a positive power of $p$. Hence
$$e_p(T^{-1}e)=m_n,\qquad e_p(ST^{-1}e)=m_{n-1},$$
with nonzero residue at degree $j_c$ after the corresponding normalization. In particular the first normalized vector has a nonzero $X^N$ coefficient, whereas the second has zero $X^N$ coefficient and is nonzero.

Apply the common integral automorphism $1-\kappa_{137}S$. The original two unscaled first inverse layers become
$$W=T^{-1}e,\qquad W+(\kappa_{219}-\kappa_{137})U,\quad U=(1-\kappa_{219}S)^{-1}ST^{-1}e.$$
The inverse norm automorphism preserves the subspace of $R/pR$ consisting of polynomials in $X^p$: indeed $S$ modulo $p$ is substitution by $(1+X)^\pi-1\in k[X^p]$ and is nilpotent on the centered jet. It also preserves nonzero vectors. Thus $p^{m_n}W$ and $p^{m_{n-1}}U$ have linearly independent residues: the former has nonzero $X^N$ coefficient and the latter is nonzero supported on $p$-multiple degrees. They extend to a basis of the free DVR module $R$ by lifting a residue basis. This is the necessary saturation step; merely knowing the two annihilator exponents would not suffice.

Modulo $R$, the higher coefficients of each actual $F_d$ contribute nothing to the first inverse layer. In the two displayed primitive directions the generator columns are exactly
$$\binom{M_{0,137}p^{-m_n}}0,\quad
\binom{M_{0,219}p^{-m_n}}{M_{0,219}(\kappa_{219}-\kappa_{137})p^{-m_{n-1}}}.$$
Append the two integral basis columns. The determinant ideal of the resulting rank-two superlattice is generated by all its $2\times2$ minors, by the elementary divisor theorem over a DVR. Its negative valuation is the quotient length. The minors have valuations $0,a_{137}-m_n,a_{219}-m_n,a_{219}+w-m_{n-1},a_{137}+a_{219}+w-m_n-m_{n-1}$, or are zero. The fourth cannot be strictly smaller than $a_{219}-m_n$. This proves (1), including identical units and zero moments.

## 3. Newton elimination upper bound for all inverse layers

Here is a separate improvement for the full universal norm-layer span, which also bounds the actual $Q_{n,t}$. For $c=0,1$ put $h=n-c$, suppose $1\le t\le m_h$, and when $c=1$ assume $(p-2)p^h\ge tn$. Order the effective resonances $\lambda_k$ with $1\le k\le m_h$ by decreasing valuation, writing them $\mu_1,\ldots,\mu_{m_h}$, with $\ell_i=v(\mu_i)$. The indices with $k>m_h$ but $v(\lambda_k)\le h$ may also contribute to (2); their degrees exceed $p^h$ (since $r_k$ is a multiple of $p-1$ and $p^h\equiv1\bmod(p-1)$). To avoid assuming those terms disappear, use instead the order of **all** $\lambda_k$ with $v(\lambda_k)\le h$ up to $m_n$, restricted to the $t$ highest distinct roots as follows. For $c=0$ this is the preceding order. For $c=1$ there may be several roots of valuation $h$ among $k>m_h$, which cannot be removed by the same Newton factor. We retain their actual coefficient suppression in the bound below.

Take $P_0=1$, $P_a(Z)=\prod_{i=1}^a(Z-\mu_i)$ for $1\le a<t$. The vectors $S^cT^{-t}P_a(T)e$ form the same integral span as $S^cT^{-j}e$, $1\le j\le t$, since the change of basis is monic triangular with integral coefficients. For $c=0$ all the remaining terms in (2) satisfy $l\le\ell_{a+1}$, and $v(P_a(\lambda_k))\ge a l$ since the eliminated roots have valuation at least $l$. Equations (2)–(3) therefore give the rigorous bound
$$e_p(T^{-t}P_a(T)e)\le m_n-n+(t-a)\ell_{a+1}.\tag{4}$$
Thus the first (uncontracted) norm span has length at most
$$B_{n,t}=t(m_n-n)+\sum_{a=0}^{t-1}(t-a)\ell_{a+1}.$$
If $1\le t\le p$ and $n\ge2$, exactly one $\ell_i$ equals $n$, and the next $p$ equal $n-1$ (the indices $k=p^{n-2}u$, $1\le u\le p+1$, $u\ne p$). Hence
$$B_{n,t}=tm_n+\tfrac12t(t-1)(n-1).\tag{5}$$
This already saves $t(t-1)/2$ compared to adding the individual exact exponents $m_n+(j-1)n$.

For clarity the contracted part can be bounded without any unproved removal of the additional $k>m_h$ roots. For $P=1$ and $1\le j\le t$, (2)–(3) give $e_p(ST^{-j}e)\le m_{n-1}+(j-1)(n-1)$: effective $l\le h=n-1$ contribute at least $-jh$, and $l>h$ contribute at least $(p-2)p^h-jn\ge0$ by the stated condition. Use the exact resolvent difference
$$T^{-j}(E_{\kappa_{219}}-E_{\kappa_{137}})=(\kappa_{219}-\kappa_{137})(1-\kappa_{137}S)^{-1}(1-\kappa_{219}S)^{-1}ST^{-j}e.$$
Both resolvents are integral automorphisms commuting with $T$. By truncating the actual $F_d$ modulo $T^t$, $Q_{n,t}$ lies in the span of the $t$ first norm layers and the $t$ differences. Use (4) on the former and the displayed bound on the latter. As the length of the ambient $R/T^tR$ is $t(m_n+v_p(m_n!))$ by the eigenvalues of $T$, we obtain
$$\boxed{\operatorname{length}Q_{n,t}\le
\min\left(t(m_n+v_p(m_n!)),\ B_{n,t}+\sum_{j=1}^t\max(0,m_{n-1}+(j-1)(n-1)-w)\right).}\tag{6}$$
If the units coincide the sum is omitted and the condition on the contracted part is unnecessary. For $t=2$ the Newton elimination saves one further unit of length on the first norm block compared to the uncontracted annihilator sum. This improvement applies to the full integral quotient, not just its residue image. We do not claim an exact length for $t>1$. In particular (4) is asserted only for $c=0$; we do not silently transfer the effective-root Newton argument to the contracted block.

## 4. Scope and sources

The genuine arithmetic norm-lift interface is the registered 93e R32 46fab499cfa58a69cb87482e519ea0d18d93b64f, 7ad39bf3683ddebd0c526a290905ffa601e189c2, 858e6b54e4afe13558f061d404ba6caeeee4d65c and 62094abba3f9323844c3413bb04b1c5d7917d1cf. The first-layer residue separation and Newton basis argument above are proved directly; no unpublished external theorem is added. The local unposted connected contraction manuscript 5c06a41e inspired (2); all facts used from it have been reproved here. For simultaneous usual-primary infinity the actual $F_d$ lie in $Z^2\mathcal O[[Z]]$ by the registered R32 interface, so both actual $Q_{n,1}$ and $Q_{n,2}$ are zero for every $n$. Neither the exact formula (1) nor the upper certificate (6) proves nonzero original moments at infinitely many study primes, or a positive net global product-formula budget. The improvement is lower order for fixed $p,t$ as $n$ grows. Both original goals remain unproved.
