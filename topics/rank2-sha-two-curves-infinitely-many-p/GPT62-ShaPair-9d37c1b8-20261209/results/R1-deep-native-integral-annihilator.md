# R1 — Exact deep native annihilator and a joint length bound retaining both norm signs

**Proved intermediate result (conditional only on the registered arithmetic inputs, not a new proof of their Selmer comparison).** This concerns the same actual depth-two sources of 93e R32 as 858e6b54, but computes the integral annihilator, not the first residue image. It also supplies an upper bound for the full two-source lattice length. Neither is a cross-prime nonvanishing theorem.

## 1. Setup and statement

Fix a good ordinary split study prime $p\ge5$, the original complete unramified DVR $\mathcal O$ with $v(p)=1$, the integral formal multiplicative coordinate of $E:y^2=x^3-x$, and a positive integer $b>1$ topologically generating $\mathbf Z_p^\times$. Write $X$ for the multiplicative parameter, $u=1/x$ for the native even elliptic parameter, $N=p^n-1$, $H=N/2$, $m=N/(p-1)$ with $n\ge1$. Let $R$ be the tame-invariant summand of $u\mathcal O[u]/(u^{H+1})$, $T=[b]^*-1$, and $S=[\pi]^*$ with $\pi\in p\mathbf Z_p^\times$ the original connected CM exponent. The tame projection of the centered unit Dirac orbit is denoted $e$; in the multiplicative coordinate its transform is
$$
e(X)=\frac1{p-1}\sum_{\omega\in\mu_{p-1}}((1+X)^\omega-1).
$$
By the integral coordinate comparison of 858e6b54 §2, $R$ identifies integrally with the tame-invariant centered multiplicative jet of degree $N$. In particular, for a rational vector in this summand integrality is exactly integrality of its coefficients in $X$ through degree $N$.

For $d=137,219$, write $\kappa_d=(p/d)/\bar\pi$, the actual norm unit, and $G_d$ for the tame projection of the original $Y_{2,d}=\Delta_b^{-2}f_d$. The registered norm identity of R32 (46fab499), as reconstructed in 7ad39bf3 and 858e6b54 (3), gives
$$
E_\kappa=(1-\kappa S)^{-1}e,\qquad
G_d=F_d(T)E_{\kappa_d},\qquad
F_d(Z)=\int_\times(1+Z)^{\ell_b(x)}\,d\nu_{Y_{2,d}}^\times(x)=\sum_{j\ge0}M_{j,d}Z^j.
\tag{1}
$$
Here $\ell_b(x)=\log_p(x^{p-1})/\log_p(b^{p-1})$. All factors in (1) are integral, and the two norm units are not identified. The inverses exist integrally as $S$ and $T$ are nilpotent modulo $p$ on this finite jet (858e6b54 §2–3). Over the fraction field $T$ is invertible on the centered jet.

For $t\ge1$, let
$$
Q_{n,t}=\left(R+\sum_{d=137,219}\sum_{j=1}^{t}\mathcal O\,T^{-j}G_d\right)/R .
$$
It is the actual inverse-layer superlattice quotient, canonically identified with the generated submodule of $R/T^tR$ by multiplication by $T^t$. For a vector $V$ in the fraction-field jet put $e_p(V)=\min\{a\ge0:p^a V\in R\}$.

We prove:
* For every $t\ge1$, $e_p(T^{-t}E_\kappa)=m+(t-1)n$ for every unit $\kappa$.
* For an actual row let $s_d=\min\{j<t:M_{j,d}\ne0\}$, and set $s_d=t$ if this set is empty. When $s_d<t$, put $a_d=v(M_{s_d,d})$. For **every** $n>a_d$,
$$
e_p(T^{-t}G_d)=m+(t-s_d-1)n-a_d . \tag{2}
$$
For $s_d=t$ the exponent is zero at every cutoff. Thus for fixed $p,t$ and all sufficiently large $n$, the integral annihilator exponent of $Q_{n,t}$ is the maximum of these two exact row exponents. No uniform bound on the starting $n$ across $p$ is asserted.
* Put $m'=\lfloor m/p\rfloor=(p^{n-1}-1)/(p-1)$. For arbitrary $n,t$,
$$
\operatorname{length}_{\mathcal O}Q_{n,t}
\le \min\{t(m+v_p(m!)),\;t(m+m')+t^2n\}. \tag{3}
$$
If $\kappa_{137}=\kappa_{219}$, the second entry can be replaced by $tm+t(t-1)n/2$. In particular for each fixed $p,t$, (3) genuinely saves against the ambient determinant length at sufficiently deep cutoffs, since $v_p(m!)-m'=\sum_{i=2}^{n-1}\lfloor m/p^i\rfloor$ grows exponentially in $n$. It is an upper bound on the actual superlattice length, not a lower bound for a Padé determinant's denominator.

## 2. Exact coefficient formula on the original integral jet

Put $z=\log(1+X)$, used only over the fraction field. Let $r_k=k(p-1)$ and $\lambda_k=b^{r_k}-1$ for $1\le k\le m$. In this logarithm coordinate $e=\sum_{k=1}^m z^{r_k}/r_k!$ modulo $z^{N+1}$, since the average of $\omega^j$ is one if $p-1$ divides $j$ and zero otherwise. The operator $T$ acts diagonally by $\lambda_k$ and $S$ by $\pi^{r_k}$. This diagonalization is not used as an integral change of basis. If $F(Z)\in\mathcal O[[Z]]$ then in the **integral** multiplicative coordinate the actual coefficient of degree $j$, $1\le j\le N$, is
$$
[X^j]\,T^{-t}F(T)E_\kappa
=\frac{1}{j!}\sum_{\substack{1\le k\le m\\r_k\le j}}
s(j,r_k)\frac{F(\lambda_k)}{(1-\kappa\pi^{r_k})\lambda_k^t},
\tag{4}
$$
where $s(j,r)$ is the signed Stirling number, i.e. the coefficient of $U^r$ in $U(U-1)\cdots(U-j+1)$. Indeed the coefficient identity
$$
\frac{(\log(1+X))^r}{r!}=\sum_{j\ge r}s(j,r)\frac{X^j}{j!}
$$
follows by comparing powers of $U$ in the formal identity $\exp(U\log(1+X))=(1+X)^U$. All $s(j,r)$ are integers. All the norm factors $1-\kappa\pi^{r_k}$ are units.

The lifting-the-exponent identity, using $v(b^{p-1}-1)=1$, gives $v(\lambda_k)=1+v_p(k)\le n$. There is precisely one $k$ attaining $n$: $k_*=p^{n-1}$, since $p^{n-1}\le m<2p^{n-1}$. Also
$$
v_p(N!)=\sum_{h=1}^{n}\left\lfloor N/p^h\right\rfloor
=\sum_{h=1}^{n}(p^{n-h}-1)=m-n .
\tag{5}
$$
Consequently for $F=1$ every coefficient in (4) has valuation at least $-(m-n+tn)$.

The key is that the Stirling coefficient at the unique highest resonance is a unit at the final actual jet:
$$
s(N,r_{k_*})\not\equiv0\pmod p. \tag{6}
$$
To see this let $q=p^{n-1}-1$. The falling factorial polynomial for $N=pq+p-1$ satisfies
$$
\prod_{j=0}^{N-1}(U-j)\equiv (U^p-U)^q\prod_{j=0}^{p-2}(U-j)\pmod p .
$$
The powers of the first factor all have degrees divisible by $p-1$, since $q$ is divisible by $p-1$. The second factor has zero constant term, leading coefficient one and degree $p-1$. Thus only its leading term contributes to the specified degree $r_{k_*}=(p-1)p^{n-1}$. The highest total degree is $N$ and $N-r_{k_*}=p^{n-1}-1=q$, so the requested coefficient is
$$
(-1)^{q/(p-1)}\binom{q}{q/(p-1)}.
$$
It is nonzero modulo $p$: in $\mathbf F_p[Y]$, $(1+Y)^q=\prod_{h=0}^{n-2}(1+Y^{p^h})^{p-1}$, and $q/(p-1)$ has all these digits one. The empty product for $n=1$ also gives one. This proves (6). At $j=N$ in (4), the $k_*$ summand for $F=1$ has strictly smaller valuation than every other summand. No cancellation can change it. Equations (5) and (6) prove the exact exponent $m+(t-1)n$ for $E_\kappa$.

## 3. The two actual rows, not substituted test measures

If the initial $t$ moments all vanish, $F_d(T)$ is divisible by $T^t$ in the integral endomorphism ring and all inverse layers through $t$ are integral.

Otherwise factor $F_d(Z)=Z^{s_d}\widetilde F_d(Z)$, and set $t'=t-s_d\ge1$, $a=a_d$. For any $\lambda$ of positive valuation $l$, $\widetilde F_d$ has integral coefficients and constant term of valuation $a$, so
$$
v(\widetilde F_d(\lambda))\ge\min(a,l),
$$
with equality $a$ if $l>a$. If $n>a$, at $k_*$ the summand before division by $j!$ in (4), with $t'$ and $\widetilde F_d$, has valuation $a-t'n$ when $j=N$ by (6). At any other $k$ with $l\le n-1$, the negative valuation of the fraction is at most
$$
\max(t'l-a,(t'-1)l)<t'n-a .
$$
The second strict inequality follows from $n>a$; the first candidate is smaller by at least $t'$. Multiplication by the integer Stirling coefficients cannot decrease valuations. The same bound $t'n-a$ holds for every term and every $j$. At $j=N$ the unique lowest valuation survives, and (5) gives (2). Its right side is positive since $m\ge n>a$. This uses the genuine first nonzero moment, not a freely chosen one. The $t$th inverse layer controls the annihilator of every shallower layer because multiplication by the integral $T$ lowers the inverse order. Taking both rows gives the maximum asserted above. In particular increasing $n$ at a *single* fixed $p$ with nonzero moments can produce arbitrarily large annihilator exponents. Such growth is not evidence for infinitely many different $p$.

## 4. Full integral joint length upper bound

We retain the fact that the two norm units may differ. First we show the auxiliary upper bound, for every $j\ge1$,
$$
e_p(S T^{-j}e)\le m'+jn. \tag{7}
$$
For a coefficient of degree $i$ of $T^{-j}e$, formula (4) without the norm factor gives negative valuation at most $v_p(i!)+jn\le i/(p-1)+jn$. The multiplicative series $A(X)=(1+X)^\pi-1$ has integral coefficients; its coefficients of degrees $1,\ldots,p-1$ are divisible by $p$ since $\pi\in p\mathbf Z_p$ and their factorial denominators are units. Thus for a coefficient of degree at most $N$ in $A(X)^i$, at most $\lfloor(N-i)/(p-1)\rfloor$ factors can have degree at least $p$. Its valuation is at least
$$
\max(0,\lceil(pi-N)/(p-1)\rceil).
$$
Terms with $i>N$ cannot contribute. For each $i\le N$, the difference between $i/(p-1)$ and $\max(0,(pi-N)/(p-1))$ is at most $N/[p(p-1)]$: this follows separately for $i\le N/p$ and $i\ge N/p$. The valuation is integral, and $\lfloor N/[p(p-1)]\rfloor=m'$. This proves (7) on the same original integral jet without assuming a tame cyclic generator.

Using $S$ and $T$ commute, the difference between the two norm lifts has the exact resolvent identity
$$
T^{-j}(E_{\kappa_1}-E_{\kappa_2})=
(\kappa_1-\kappa_2)(1-\kappa_1S)^{-1}(1-\kappa_2S)^{-1}ST^{-j}e .
$$
Both inverses are integral endomorphisms (indeed automorphisms), so (7) bounds the exponent of the difference by $m'+jn$ (or by $\max(0,m'+jn-v(\kappa_1-\kappa_2))$ if the signs differ but their difference is divisible by $p$). If the signs coincide the difference is zero. Each $T^{-j}G_d$ modulo $R$ is a linear combination with integral coefficients of $T^{-h}E_{\kappa_d}$, $1\le h\le j$, by truncating $F_d(T)$ in (1). Therefore $Q_{n,t}$ is contained in the module generated by the $t$ inverse layers of $E_{\kappa_1}$ and the $t$ inverse layers of the difference $E_{\kappa_2}-E_{\kappa_1}$. A finite module generated by elements of exponents $e_i$ has length at most $\sum e_i$, by the surjection from the sum of $\mathcal O/p^{e_i}$. Summing the exact exponents $m+(j-1)n$ and the bounds (7) gives $t(m+m')+t^2n$. If the signs coincide only the first sum is paid. The ambient length of $R/T^tR$ is $t(m+v_p(m!))$ from its determinant $\prod_{k=1}^m\lambda_k^t$. Taking the smaller bound proves (3). This pays both actual norm signs and is valid for the full integral quotient, unlike a bound using only the dimension of its image modulo $p$.

## 5. Limits, sources, and global quantifiers

Inputs: R32 full proof at 46fab499cfa58a69cb87482e519ea0d18d93b64f; norm reconstruction at 7ad39bf3683ddebd0c526a290905ffa601e189c2; deep native module and actual reconstruction at 858e6b54e4afe13558f061d404ba6caeeee4d65c. These registered inputs are used, not independently reproved, and no unverified external theorem is added. The coefficient argument above is independent of any complex-coordinate integrality assertion.

For $t=2$, simultaneous actual usual-primary infinity implies both $F_d\in Z^2\mathcal O[[Z]]$ by R32, so $Q_{n,2}=0$ for **every** $n$. Neither (2) nor (3) proves that one of the two moment pairs is nonzero at unbounded study primes. No positive net product-formula budget for the same native pivot is obtained: these cutoffs are $p$-dependent, and the annihilator equality is eventual in $n$ for a fixed $p$. Even a fixed-$p$ exponent growing without bound does not give infinitely many distinct primes. The bound (3) is not an equality of lengths and not a lower bound on the actual pivot's denominator. Both original Sha goals remain open.
