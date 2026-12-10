# R57.393. An exact zero of the linear term on the inert ray and a uniform test at all multiples

Let $p$ be a sufficiently large inert study prime, $N=p+1$, $d=137,219$ paired with $b=1,3$, respectively. Use the genuine $K_{n,d}$, $w_d$ of R289; $K$ here denotes a coefficient, not a variable prime-to-$p$ projection. Write
$$
 c(n)=v_p\binom{Nn}{n},\qquad t=v_p(n),\qquad
 h=\begin{cases}2&w_d=2,\\4&w_d\ne2.\end{cases}
$$
For **all** integers $n\ge1$,
$$
 \begin{split}
   v_p K_{n,d}&\ge h+2t,\\
   p^{-h-2t}K_{n,d}&\equiv
          (-1/s_0)^n\binom{Nn}{n}\,u_d\,(n/p^t)^2\pmod p
          \quad\text{if }w_d=2,                                       \tag{1}
 \end{split}
$$
where $s_0=\tau/(-p)$ as in R289, and $u_d$ is a unit independent of $n$. In particular for $c(n)=0$ the same dyadically signed rational root $R_d(j)$ of R392, at $j=Nn/4$, has
$$
 \begin{cases}
 v_p R_d(j)=1+t,&w_d=2,\\
 v_p R_d(j)\ge2+t,&w_d\ne2.
 \end{cases}                                                           \tag{2}
$$
Here $c(n)=0$ means that adding $n$ to $pn$ in base $p$ has no carry; it includes $n=p^t$ and $n=ap^t,\ 1\le a<p$. Formula (1) does **not** lose $c(n)$ in the lower bound. We will not divide by a possibly very small binomial in estimating its tail.

## 1. The separated pole and coefficient bounds

Use the precise period frame of R287 (2)–(5), R289 (5), with variable $S$:
$$
 K_{n,d}=[S^n]G^{Nn}L\,Y_d(-pS),\quad
 G=D/E=(1-S/s_0)G_0,\quad L=D-NSD'+NSD E'/E.
$$
Here $D,E$ already include the substitution $-pS$, and $D(0)=E(0)=G_0(0)=1$. The coefficients lie over the complete unramified integers. By R289 (2) and the minimum statement there the whole series $Y_d(-pS)$ is divisible by $p^h$, and its constant is zero. It has coefficient at $S^k$ of valuation at least $k$, by integrality before substitution. In the case $h=2$ its quotient by $p^2$ reduces to $t_1 S+t_2 S^2$ with
$$
               -t_1 z+t_2\binom z2=u_d z^2,\qquad u_d\ne0               \tag{3}
$$
in the residue field by R289 (6) and its square argument.

For later use define polynomials in $X$
$$
       P_k(X)=[S^k]G_0^{NX}L\,Y_d(-pS),\qquad P_0=0 .
$$
Then
$$
             v_{\rm G}(P_k)\ge\max(h,3k/4) .                            \tag{4}
$$
Here $v_{\rm G}$ is the minimum valuation of the coefficients in $X$. We give details because convergence merely at integral $X$ is not enough. By the period exponents of R287 (3)–(4), $D-(1-S)$ and $E-1$ have coefficients of degree $i$ of valuation at least $9i/10$, for $p$ large. Indeed any remaining nonconstant term of initial denominator $p^a$, $a=0,1$, has $i\ge(p^2-1)/(p+1)$; for $a\ge2$ one has $i\ge(p^{2a-1}-1)/(p+1)$, hence $a\le i/10$ uniformly. In $D/(1-S/s_0)$, a positive degree $i$ coefficient is obtained by summing the tail in degrees $>i$ with unit multipliers, since $D(s_0)=0$. Thus $G_0-1$ satisfies the same positive degree bound, using the geometric inverse for $E$. In $L$ the linear coefficient is $N-1=p$, and the remaining terms retain a bound $4i/5$: Euler differentiation costs nothing and multiplying by the linear part of $D$ can shift a term by one only in degrees at least $p-1$. In the expansion of $G_0^{NX}$ the coefficient of positive degree $i$ has Gauss valuation at least $9i/10-i/(p-1)$, since the binomial index is at most $i$. Convolution proves (4). It also shows $P_k(X)/p^2\equiv t_k\bmod p$ for $h=2$, interpreting $t_k=0$ for $k>2$.

## 2. A derivative without an analytic continuation in the weight

Put $B_n=(-1/s_0)^n\binom{Nn}n$. For $k\le n$, dividing the $k$-th term of the binomial expansion of $K_{n,d}$ by $B_n$ gives
$$
       (-s_0)^k P_k(n)R_k(n),\qquad
       R_k(n)=\frac{n(n-1)\cdots(n-k+1)}{\prod_{i=1}^k(pn+i)}.            \tag{5}
$$
Define
$$
 \mathfrak l=\sum_{k\ge1}(-s_0)^k\frac{(-1)^{k-1}}k P_k(0).
$$
The sum converges by (4), of valuation at least $h$ (for $k\ge p$ use $3k/4-v_p(k)\ge h$). We claim
$$
                     K_{n,d}=B_n n\mathfrak l+O(p^{h+2t}),                \tag{6}
$$
where $O(p^a)$ means membership in the indicated ideal. For $t=0$ this follows immediately from (4) in the **undivided** binomial expansion. For $t\ge1$, take $k<p^t$, so $k\le n$. We have
$$
 R_k(n)=\frac{(-1)^{k-1}n}k
    \prod_{i<k,\,i>0}(1-n/i)\prod_{i=1}^k(1+pn/i)^{-1}.
$$
The product after the prefactor is 1 modulo $p^{t-\lfloor\log_p k\rfloor}$. Also $P_k(n)-P_k(0)$ costs at least $t+\max(h,3k/4)$ in valuation. Thus each difference after extracting the linear term has valuation at least
$$
              2t+\max(h,3k/4)-2\lfloor\log_p k\rfloor\ \ge\ 2t+h .
$$
For $k\ge p$ this last inequality even holds with a strict gain, uniformly for large $p$. Now for $k\ge p^t$ go back to the undivided term, whose binomial is an integer. Its valuation is at least $3k/4>h+2t$; the omitted tail of $B_n n\mathfrak l$ also has this strict bound by $3k/4+t-v_p(k)>h+2t$. These estimates follow for example for $p\ge31$ by grouping $p^a\le k<p^{a+1}$, $a\ge t$. This proves (6) even for arbitrarily long carries.

For $n=p^t$ the reference coefficient $K_{n,b}$ is a unit: modulo $p$ it equals $B_n Y_b(0)$ by R289 (5), and $B_n$ is a unit by the digit criterion. Both $K_{n,d}/K_{n,b}$ and its comparison with $L_d(j)/L_b(j)$ retain their full primitive finite factors. Specifically R289 (3) gives
$$
                K_{n,d}/K_{n,b}=\gamma_{db,p} R_d(Nn/4)^2,              \tag{7}
$$
where $\gamma_{db,p}$ is a unit. Thus $v_p K_{n,d}$ is even at these indices. If $\mathfrak l\ne0$, (6) would give the finite valuation $t+v_p\mathfrak l$ for every sufficiently large consecutive $t$, an impossibility. This proves the exact identity $\mathfrak l=0$, hence the first assertion of (1). The argument used a derivative estimate at 0 only, not a Tate-algebra interpolation of (5), whose individual denominators may vanish elsewhere.

## 3. Uniform sharpness on the good branch

Assume $h=2$. For $t=0$, reduce the undivided sum modulo $p^3$. Only $k=1,2$ can contribute, and (5) for these indices has unit denominators, with $R_k(n)\equiv\binom nk\bmod p$. The term for $k=2>n$, if present in the notation, is zero. Since $s_0\equiv1$, (3) proves the second assertion of (1).

For $t\ge1$ subtract the exact zero $B_n n\mathfrak l$. The error bounds of §2 have strict gain for $k\ge p$. For $3\le k<p$, use $P_k\equiv0\bmod p^3$ in the same argument. For $k=1,2$ use (5) as an integral formal series in $n$ at 0. The linear terms are exactly those subtracted; the terms of degree at least three contribute $O(p^{2+3t})$. The quadratic coefficient in their sum, divided by $p^2$, reduces to the coefficient of $z^2$ in (3), because the denominator factors $pn+i$ are constant modulo $p$, $P_k/p^2$ reduces to $t_k$, and $s_0$ reduces to 1. This proves (1).

For $c(n)=0$ the same unit reference calculation works at this $n$. Taking valuations in (7) proves (2). When $w_d=2$ the entire usual group at $p$ is zero by R287; the converse is not asserted.

## 4. An integer statement also at carry indices

At $s=Nn$, R391 gives the **fixed** integers $I_a(s)$. For $a=d,b$ the precise conversion of valuations is
$$
 v_p I_a(s)=2v_p(n!)+c(n)+v_p K_{n,a}.                                  \tag{8}
$$
To verify it, take R286 (6) and R289's paragraph preceding (3). The disk coefficient before the change of variable is $L_a(j)/\Omega_a$ times the smoothing, marking and conductor factors $(c_a^2-c_a)\zeta_{a,p}^{-2s-1}f_a^{s+1}/\bar f_a^s$, all study units. The weight variable in the common frame adds $(\beta_1\Omega'_1/\Omega_1)^s$. The second de Rham differential in R286 is $v\,dv/(2Y)$, whose real period at the square lattice is $-\pi/\Omega$: integrate $\wp=-\zeta'$, then use the Gaussian rotation of quasi-periods and Legendre's relation. Thus the varying transcendental powers are exactly $\pi^s/\Omega^{2s+1}$ up to sign, fixed algebraic units and powers of $\beta_1=-3/4$. This is an algebraic comparison **before** taking valuations. The extra factor $(-pX)^n$ in $K_{n,a}$ contributes $n$, since $X=\kappa^N$ is a unit. Consequently the difference of the valuations is $v_p((Nn)!)-n=2v_p(n!)+c(n)$, as claimed.

For every large inert $p$ define the integer common cost $e_p(s)=2v_p(n!)+c(n)$ if $p+1\mid s,\ n=s/(p+1)$, and zero otherwise. Fix a cutoff large enough for the preceding results. Divide each $I_a(s)$ by the finite product of $p^{e_p(s)}$ over inert primes above that cutoff. This gives integers $I_a^\circ(s)$ for all four labels, since $K_{n,a}$ is integral. For $p+1\mid s$,
$$
 v_p I_d^\circ(s)\ge h+2v_p(n).
$$
In particular failure of G1 forces valuation at least $4+2v_p(n)$ in **both** original rows at every such pair of prime and weight beyond a fixed cutoff, with no restriction on carries. At no-carry indices the exact leading alternative in (1) survives. An upper bound contradicting the simultaneous divisibility for unboundedly many study primes is still missing.
