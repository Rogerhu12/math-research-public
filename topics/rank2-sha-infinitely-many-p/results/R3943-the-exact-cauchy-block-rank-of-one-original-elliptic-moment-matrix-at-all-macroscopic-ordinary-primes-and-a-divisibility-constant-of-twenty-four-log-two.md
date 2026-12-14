# R3943 — The exact Cauchy block rank of one original elliptic moment matrix at all macroscopic ordinary primes and a divisibility constant of twenty-four log two

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-exact-cauchy-block-rank-of-one-original-elliptic-moment-matrix-at-all-macroscopic-ordinary-primes-and-a-divisibility-constant-of-twenty-four-log-two.md)。以下保留全部证明正文。

# The exact Cauchy block rank of one original elliptic moment matrix at all macroscopic ordinary primes and a divisibility constant of twenty-four log two

Let $a_k=cD^{6k}G^{(6k)}(0)/(6k)!$ for the unchanged original source on $y^2=x^3+225$, and let $b(w)$ be the retained split part of $w!$, as in the [quadratic Hankel budget](../notes/2026-12-14-a-quadratic-prime-divisibility-budget-with-leading-constant-three-for-one-hankel-series-retaining-every-pole-of-the-original-elliptic-source.md). Set $w=6k>0$. For each retained split $q$ with $q-1\mid w$ put $j=w/(q-1)$ and take $c_{q,w}$ to be the least nonnegative representative of $j^{-5}\bmod q$ if $q\nmid j$, and zero otherwise. Form
$$
 S(w)=\sum_{q-1\mid w,\ q\ {\rm retained\ split}}\frac{c_{q,w}}{q^5},
 \qquad
 y_k=a_k+a_k S(w)-
 \frac{\lfloor b(w)a_k S(w)+1/2\rfloor}{b(w)}.
$$
All the coefficients are fixed independently of central vanishing, of the matrix size, and of any chosen study prime. The rounded term only fixes a complex representative. The difference from the original coefficients is bounded by $1/(2b(6k))$ and gives an entire function, retaining every original polar part.

Put $Y_n=(y_{i+j+1})_{0\le i,j<n}$ and $H_n=\det Y_n$. For each sufficiently large $n$ consider the ordinary primes
$$
        n/(\log n)^{1/3}<p\le12n,\qquad l=(p-1)/6,\qquad
        n=kl+r,\quad 0\le r<l .
$$
Let $D_p=\operatorname{diag}(p^{\lfloor i/l\rfloor})_{i<n}$. Then $P_p=p^3D_pY_nD_p$ is integral and
$$
 \operatorname{rank}_{\mathbf F_p}\overline P_p =
 \begin{cases}
 R=n-\min(r,l-r),&[X^2]C_p(X)\text{ is a unit},\\
 0,&[X^2]C_p(X)\text{ is divisible by }p .
 \end{cases}                                                        \tag{1}
$$
In the second case every entry of $P_p$ is divisible by $p^2$, including when the characteristic-zero quadratic coefficient is nonzero but $p$-divisible. This is a rank determination for one global matrix, without an unknown lower cofactor.

There is a positive integer $I_n$ of $\log I_n=O(n^2)$ with $v_p(I_n)\ge4R$ at all the places in the second case. If all sufficiently large ordinary centers have order at least four, then
$$
                         \log I_n\ge(24\log 2+o(1))n^2 .              \tag{2}
$$
This includes every macroscopic split-prime range. The auxiliary square in $I_n$ already forces a strictly larger lower bound independently of central vanishing. For the original question the candidate for a strict upper bound is the integer formed from $H_n$ alone on its unbounded nonzero subsequence, as specified below.

## The marks on the native ray and their parity

Write $i=al+u$, $j=bl+v$, with $0\le u,v<l$. A central entry has $v=l-1-u$. Its weight is $(p-1)T$ with $T=a+b+1$. All $T$ here are positive and $O((\log n)^{1/3})$. The original trivial tame interpolation, including its fixed ordinary period, yields, for an explicitly marked unit $\beta_p$, the congruence
$$
 p^{T-1}\frac{a_{Tl}}{p^2}
     \equiv \frac{a_l}{p^2}\,\beta_p^{T-1}T^2 \pmod p .              \tag{3}
$$
Indeed before division by the factorial the common normalized Mellin parameter at weight $T(p-1)$ is $(1+X_1)^T-1\equiv TX_1\bmod p^2$ with $v_p(X_1)=1$. The mass and first logarithmic moment both vanish. All positive-weight Euler errors have valuation at least $p-1$. The physical period to a step $p-1$ (including $D^{p-1}$) reduces to a fixed unit $\beta_p$ in the original mark. Finally Wilson's identity gives
$$
 \frac{(T(p-1))!}{p^{T-1}}\equiv
     (-1)^{T-1}(T-1)!(p-T)!\equiv-1\bmod p ,
$$
the same residue as $(p-1)!$. This proves (3), irrespective of whether its right side vanishes.

There is a stronger conclusion when $[X^2]C_p$ is divisible by $p$. The [full ordinary convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) writes the actual trivial branch as an Iwasawa unit times the square of a bounded unary series with zero mass, in the unramified ordinary coefficient ring. Its linear coefficient is therefore divisible by $p$ in this case. At any parameter of valuation one, the unary value then has valuation at least two, so the actual central value has valuation at least four. This proves $p^{T-1}a_{Tl}\in p^4\mathbf Z_p$ for the stated positive weights. More generally below the Euler-error threshold the actual value has even valuation. In particular the formal alternative $v_p(a_l)=3$ of the preceding determinant expansion cannot occur for this physical source.

## Local rank

Off the central blocks $S(6(i+j+1))$ is $p$-integral. All weights are below $p^2$ for the ranges considered and
$$
 \left\lfloor\frac{6(i+j+1)}p\right\rfloor\le a+b+1 .
$$
Thus these entries of $D_pY_nD_p$ have pole order at most one, for both the original derivatives and the rounded reference. On a central block the target prime contributes $c_{p,w}/p^5$ with $c_{p,w}\equiv T^{-5}\bmod p$, while everything else after multiplication by $p^{a+b}$ is integral. Equation (3) shows that the whole central block of $\overline P_p$ is
$$
       \frac{a_l}{p^2}\left(
              \frac{\beta_p^{a+b}}{(a+b+1)^3}\right)_{a,b}.
$$
The stronger divisibility in the preceding paragraph also proves the asserted entrywise $p^2$ in the second case of (1).

In the unit case each rectangular block has full rank. Over the reals its leading square of size $h$ without the unit diagonal factors is positive definite, being the Gram matrix of $1,x,\ldots,x^{h-1}$ for $(\log x)^2\,dx/2$ on $(0,1)$. Multiplication of this square by $\operatorname{lcm}(1,\ldots,2h)^3$ gives an integral matrix of determinant of logarithmic size $O(h^2+1)$ by Hadamard. Here $h=O((\log n)^{1/3})$, hence its nonzero numerator and its denominators are prime to $p$ for all sufficiently large $n$. The number of indices of residue $u$ is $k+1$ for $u<r$ and $k$ otherwise. Pairing $u$ with $l-1-u$ gives the rank $\sum_u\min(\#u,\#(l-1-u))=kl+\max(2r-l,0)$, which proves (1).

## The positive integer and its logarithmic budget

Put $A_p=\sum_{i<n}\lfloor i/l\rfloor$, $L_p=2A_p+n+2R$. At most $R$ entries of any matching can be central. Since all off-center entries of $P_p$ are divisible by $p^2$, one has $v_p(H_n)\ge-L_p$ unconditionally. When its entire reduction falls in the second case of (1), this improves to $v_p(H_n)\ge-L_p+2R$.

Let $T_n=\prod_{i<n}b(6i)^2$ and use the scaler $M_n=E_n^nT_n$ from the quadratic Hankel budget with the fixed lcm exponent increased by six. This covers the denominator of $S(w)$, which divides the fifth power of $\operatorname{lcm}(1,\ldots,12n+6)$. The same normalized mixed-minor bound shows that $M_nH_n$ is an integer of logarithmic absolute size at most $O(n^2)$ and $\log(M_n/T_n)=O(n^2)$. The original poles also give infinitely many nonzero $H_n$. For the primes under consideration,
$$
 0\le\left\lfloor i/l\right\rfloor-v_p(b(6i))\le1
$$
for large $n$, since $6n<p^2$ and the two unrounded quotients differ by $O(n/p^2)$. In particular $v_pM_n\ge L_p$. Define
$$
 I_n=\frac{(M_n H_n)^2+(M_n/T_n)^2}
           {\prod_{\,p\ {\rm in\ the\ stated\ range}}
                                 p^{2(v_pM_n-L_p)}} .
$$
This is a positive integer. At a prime in the zero-rank case the first summand after its own stripping is divisible by $p^{4R}$. For the other summand use $L_p-v_p T_n\ge n+2R$, which suffices.

Write $x=l/n$. For $1\le x\le2$, $R/n=2-x$. For $1/(h+1)\le x\le1/h$, $h\ge1$, the deficit $1-R/n$ is a triangle of base $1/[h(h+1)]$ and height $1/(2h+1)$. Hence the integral of $R/n$ as a function of $x$ on $(0,2)$ is
$$
 \frac12+1-\frac12\sum_{h\ge1}\frac1{h(h+1)(2h+1)}
 =2\log 2 .
$$
For the last equality decompose the summand as $1/h+1/(h+1)-4/(2h+1)$. On each compact interval away from zero use partial summation and the prime number theorem modulo six, with $p=6nx+1$. The remaining contribution below $x=\epsilon$ is $O(\epsilon n^2)$ by Chebyshev's bound. Therefore $\sum_p4R\log p=(24\log2+o(1))n^2$, proving (2). This budget uses two genuine extra digits in the native square; it does not treat the fixed real rounding as a further source of divisibility.

## Removing the positive reference for a strict height comparison

The second square in $I_n$ alone has, after stripping, valuation
$2(L_p-v_pT_n)\ge2n+4R$ at every tested prime. It is a positive integer by the same local inequalities. Consequently
$$
 \log I_n\ge(12+24\log2+o(1))n^2
$$
unconditionally, by the same summation and $\sum_p\log p=(6+o(1))n$ in this interval. In particular an upper constant smaller than $24\log2$ for this padded integer is impossible.

For every $n$ with $H_n\ne0$, discard the second square and define
$$
 J_n=\frac{(M_n H_n)^2}
           {\prod_p p^{2(v_pM_n-L_p)}} .
$$
This is a positive integer on an unbounded sequence of indices. All the stated native divisibility survives unchanged; the auxiliary $2n+4R$ cost is absent. A bound $\log J_n\le(24\log2-\epsilon)n^2$ on any unbounded sequence of these nonzero indices would therefore suffice. The proof here gives only $\log J_n=O(n^2)$.
